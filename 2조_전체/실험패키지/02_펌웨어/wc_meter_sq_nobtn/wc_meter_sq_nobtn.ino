// =====================================================================
//  wc_meter_sq_nobtn.ino — 2조 W/C 판별기 (Rev 7b: 사각파 전용, 버튼 없음, 시리얼 q로 측정)
//  Arduino Uno. 추가 라이브러리 필요 없음 (Wire, EEPROM은 기본 포함)
//
//  핀
//   D9  사각: 구동 (+) → RQ 330 Ω 위쪽       D8  사각: 귀환 (−) → 와셔 E4(Q4)
//   A2  RQ 위쪽(D9 쪽) 전압                    A3  RQ와 와셔 E1(Q1) 사이 전압
//   A4/A5  I2C LCD 16x2 (SDA/SCL)              버튼 없음: 기준 저장은 PC 시리얼 'ref'
//
//  판정 (실험으로 정한 방법 그대로)
//   기준값 REF   = 기준 배합(W/C 0.50)의 Z                 (시리얼 ref 또는 refset)
//   판정폭 BAND  = 기울기 × 판정선 W/C (기본 16.35 × 0.057 ≈ 0.93 Ω)
//   |Z − REF| ≤ BAND → NORMAL,  Z − REF > BAND → 물 많음,  < −BAND → 물 적음
//
//  시리얼 115200, 줄 끝 "새 줄(LF)". 'h' 입력하면 명령 목록.
// =====================================================================
#include <Wire.h>
#include <EEPROM.h>
#include <math.h>

const uint16_t SQ_WARM   = 20;      // 예열 주기 (평균에서 제외)
const uint16_t SQ_CYCLES = 200;     // 평균에 쓰는 주기 (1 ms × 200)
const uint16_t SQ_T_READ = 150;     // 극성 전환 후 읽기까지 [µs]
const uint16_t SQ_HALF   = 500;     // 반주기 [µs] → 1 kHz
const uint8_t  REPS      = 3;       // 1회 측정 = 3번 반복의 중앙값
const uint8_t  REF_N     = 5;       // 기준 저장 시 측정 세트 수
const uint8_t  PIN_DRV = 9, PIN_RET = 8;
const unsigned long AUTO_MS = 2000;  // 자동 측정 간격 [ms]
bool autoOn = false;                 // 기본은 q 입력할 때만 측정. 'a'로 2초 자동 측정 켜고 끔

// ---------------- 설정 (EEPROM 저장) ----------------
struct Settings {
  uint16_t magic;
  float rq;      // 기준저항 [Ω]
  float ref;     // 기준 배합 Z [Ω] (NAN = 없음)
  float refSD;   // 기준 저장 때 5세트의 표준편차 [Ω]
  float slope;   // W/C 1당 Z 변화 [Ω] (0.40·0.60 실측으로 구함)
  float dwc;     // 판정선 [W/C] (단위수량 ±20 kg/m³ ÷ 시멘트 350 kg/m³)
};
const uint16_t MAGIC = 0x2C70;
struct Rep { float z, s9v, s1v; const __FlashStringHelper *warn; };
Settings S;

char label[17] = "-";
long waterMs = -1;                  // 물 넣은 시각 (w 명령), 측정 결과에 경과 시간(분)을 남김
bool lcdOK = false, lcdBad = false; uint8_t lcdAddr = 0;

float band() { return S.slope * S.dwc; }

// =====================================================================
//  사각파 측정 (D9·D8 극성 반전). 3장 3.7절의 식 Z = RQ·(S9+S1)/(S9−S1)
// =====================================================================
Rep measureSquare() {
  Rep R = {NAN, NAN, NAN, NULL};
  digitalWrite(PIN_DRV, LOW); digitalWrite(PIN_RET, LOW);
  pinMode(PIN_DRV, OUTPUT); pinMode(PIN_RET, OUTPUT);
  unsigned long a9p = 0, a1p = 0, a9n = 0, a1n = 0;
  for (uint16_t c = 0; c < SQ_WARM + SQ_CYCLES; c++) {
    for (uint8_t half = 0; half < 2; half++) {
      uint8_t pat = half ? _BV(0) : _BV(1);              // half 0: D9=5V·D8=0V, half 1: 반대
      PORTB = (PORTB & ~(_BV(0) | _BV(1))) | pat;         // 두 핀을 같은 순간에 바꿈
      unsigned long t0 = micros();
      while (micros() - t0 < SQ_T_READ) {}
      int v9 = analogRead(A2);
      int v1 = analogRead(A3);
      if (c >= SQ_WARM) { if (half) { a9n += v9; a1n += v1; } else { a9p += v9; a1p += v1; } }
      while (micros() - t0 < SQ_HALF) {}
    }
  }
  pinMode(PIN_DRV, INPUT); pinMode(PIN_RET, INPUT);        // 끝나면 전극을 띄움 (전류 0)
  digitalWrite(PIN_DRV, LOW); digitalWrite(PIN_RET, LOW);
  float s9 = ((float)a9p - (float)a9n) / SQ_CYCLES;
  float s1 = ((float)a1p - (float)a1n) / SQ_CYCLES;
  R.s9v = s9 * 5.0 / 1023.0; R.s1v = s1 * 5.0 / 1023.0;
  if (s9 < 300)            { R.warn = F("사각파 없음: D9·D8·A2 선 확인"); return R; }
  if (s9 - s1 < 0.02 * s9) { R.warn = F("전극 열림: 시료가 없거나 Q1·Q4 집게가 빠짐"); return R; }
  if (s1 + s9 < 0.01 * s9) { R.warn = F("전극 합선 또는 Q1 집게 빠짐"); return R; }
  R.z = S.rq * (s1 + s9) / (s9 - s1);
  return R;
}

// =====================================================================
//  I2C LCD (PCF8574 백팩, P0=RS P1=RW P2=EN P3=백라이트 P4..7=D4..7)
// =====================================================================
void lcdRaw(uint8_t v) { Wire.beginTransmission(lcdAddr); Wire.write(v | 0x08); Wire.endTransmission(); }
void lcdNib(uint8_t v) { lcdRaw(v | 0x04); delayMicroseconds(1); lcdRaw(v & ~0x04); delayMicroseconds(50); }
void lcdByte(uint8_t v, uint8_t rs) { lcdNib((v & 0xF0) | rs); lcdNib(((v << 4) & 0xF0) | rs); }
void lcdCmd(uint8_t c) { if (!lcdOK) return; lcdByte(c, 0); if (c < 4) delay(2); }
void lcdInit() {
  const uint8_t cand[] = {0x27, 0x3F, 0x20, 0x21, 0x22, 0x23, 0x24, 0x25, 0x26, 0x38, 0x39, 0x3A, 0x3B, 0x3C, 0x3D, 0x3E};
  for (uint8_t i = 0; i < sizeof(cand); i++) {
    Wire.beginTransmission(cand[i]);
    if (Wire.endTransmission() == 0) { lcdAddr = cand[i]; lcdOK = true; break; }
  }
  if (!lcdOK) return;
  delay(50);
  lcdNib(0x30); delay(5); lcdNib(0x30); delayMicroseconds(150); lcdNib(0x30); lcdNib(0x20);
  lcdCmd(0x28); lcdCmd(0x0C); lcdCmd(0x06); lcdCmd(0x01);
}
void lcdLine(uint8_t row, const char *s) {
  if (!lcdOK) return;
  lcdCmd(0x80 | (row ? 0x40 : 0));
  for (uint8_t i = 0; i < 16; i++) lcdByte(*s ? *s++ : ' ', 1);
}

// =====================================================================
//  설정 저장
// =====================================================================
void defaults() {
  S.magic = MAGIC; S.rq = 330.0; S.ref = NAN; S.refSD = NAN;
  S.slope = 16.35;    // 2026-12-03 실측: (30.26 − 26.99) / (0.60 − 0.40)
  S.dwc = 0.057;      // 20 kg/m³ ÷ 350 kg/m³ (추정)
}
void save() { EEPROM.put(0, S); }
void load() { EEPROM.get(0, S); if (S.magic != MAGIC) { defaults(); save(); } }

// =====================================================================
//  출력 도우미
// =====================================================================
void pf(float v, uint8_t d) { if (isnan(v)) Serial.print(F("nan")); else Serial.print(v, d); }
void head(const __FlashStringHelper *tag) { Serial.print(tag); Serial.print(','); Serial.print(millis()); Serial.print(','); Serial.print(label); Serial.print(','); }
float tMin() { return waterMs < 0 ? NAN : (millis() - (unsigned long)waterMs) / 60000.0; }
float median3(float a, float b, float c) {
  if (a > b) { float t = a; a = b; b = t; }
  if (b > c) { float t = b; b = c; c = t; }
  if (a > b) { float t = a; a = b; b = t; }
  return b;
}

// 측정 세트 1회 = 3번 반복 → 중앙값 (실패 시 NAN)
float measureSet(bool quiet) {
  float z[REPS];
  for (uint8_t r = 0; r < REPS; r++) {
    Rep R = measureSquare();
    if (!quiet) {
      head(F("REP")); Serial.print(F("SQ,")); Serial.print(r + 1); Serial.print(',');
      pf(R.z, 2); Serial.print(','); pf(R.s9v, 3); Serial.print(','); pf(R.s1v, 3); Serial.println();
    }
    if (R.warn) { head(F("WARN")); Serial.println(R.warn); return NAN; }
    z[r] = R.z;
    delay(100);
  }
  return median3(z[0], z[1], z[2]);
}

// 판정: 0 = 정상, +1 = 물 많음, −1 = 물 적음, 2 = 기준 없음, 3 = 페이스트로 보기 어려운 값
int8_t judge(float z) {
  if (isnan(S.ref)) return 2;
  float d = z - S.ref, b = band();
  if (fabs(d) > 20 * b) return 3;                 // W/C로 약 ±1 이상 차이: 물만 있거나 다른 시료
  if (d > b) return 1;
  if (d < -b) return -1;
  return 0;
}

// LCD 1줄: "Z 28.55 R 28.03"   2줄: "NORMAL  WC+0.03" / "HIGH W! WC+0.14" / "LOW W!  WC-0.06"
void showResult(float z, int8_t j) {
  char l1[17], l2[17], a[9], b[9];
  dtostrf(z, 5, 2, a);
  if (j == 2) { snprintf(l1, 17, "Z %s ohm", a); snprintf(l2, 17, "no REF: PC ref"); }
  else if (j == 3) { snprintf(l1, 17, "Z %s ohm", a); snprintf(l2, 17, "CHECK SAMPLE"); }
  else {
    dtostrf(S.ref, 5, 2, b); snprintf(l1, 17, "Z %s R %s", a, b);
    float dw = (z - S.ref) / S.slope;               // 추정 W/C 차이
    dtostrf(fabs(dw), 4, 2, b);
    const char *word = j == 0 ? "NORMAL " : j > 0 ? "HIGH W!" : "LOW W! ";
    snprintf(l2, 17, "%s WC%c%s", word, dw >= 0 ? '+' : '-', b);
  }
  lcdLine(0, l1); lcdLine(1, l2);
}

void doMeasure() {
  lcdLine(0, "Measuring..."); lcdLine(1, "");
  float z = measureSet(false);
  if (isnan(z)) { lcdLine(0, "ERROR - see PC"); lcdLine(1, "check Q1/Q4/fill"); return; }
  int8_t j = judge(z);
  head(F("MEAS")); Serial.print(F("SQ,"));
  pf(tMin(), 2); Serial.print(','); pf(z, 2); Serial.print(','); pf(S.ref, 2); Serial.print(',');
  pf(isnan(S.ref) ? NAN : z - S.ref, 2); Serial.print(','); pf(band(), 2); Serial.print(',');
  pf(isnan(S.ref) ? NAN : (z - S.ref) / S.slope, 3); Serial.print(',');
  Serial.println(j == 2 ? F("NOREF") : j == 3 ? F("CHECK_SAMPLE") : j == 0 ? F("NORMAL") : j > 0 ? F("ABNORMAL_HIGH_WATER") : F("ABNORMAL_LOW_WATER"));
  showResult(z, j);
}

// 기준 저장: 기준 배합을 5세트 측정한 평균
void doReference() {
  lcdLine(0, "Saving REF..."); lcdLine(1, "5 sets, wait");
  float v[REF_N], sum = 0;
  for (uint8_t i = 0; i < REF_N; i++) {
    float z = measureSet(true);
    if (isnan(z)) { lcdLine(0, "REF failed"); lcdLine(1, "check Q1/Q4/fill"); return; }
    v[i] = z; sum += z;
    head(F("REFREP")); Serial.print(F("SQ,")); Serial.print(i + 1); Serial.print(','); pf(z, 2); Serial.println();
  }
  float mean = sum / REF_N, ss = 0;
  for (uint8_t i = 0; i < REF_N; i++) ss += (v[i] - mean) * (v[i] - mean);
  S.ref = mean; S.refSD = sqrt(ss / (REF_N - 1)); save();
  head(F("REF")); Serial.print(F("SQ,")); pf(S.ref, 2); Serial.print(','); pf(S.refSD, 3); Serial.println();
  char l[17], a[9], b[9];
  dtostrf(S.ref, 5, 2, a); snprintf(l, 17, "REF %s saved", a); lcdLine(0, l);
  dtostrf(band(), 4, 2, b); snprintf(l, 17, "band +-%s ohm", b); lcdLine(1, l);
}

void info() {
  Serial.print(F("# rq=")); pf(S.rq, 2);
  Serial.print(F(" ref=")); pf(S.ref, 2); Serial.print(F(" (sd ")); pf(S.refSD, 3); Serial.print(F(")"));
  Serial.print(F(" slope=")); pf(S.slope, 2); Serial.print(F(" dwc=")); pf(S.dwc, 3);
  Serial.print(F(" band=±")); pf(band(), 2);
  if (!isnan(S.ref)) { Serial.print(F(" → 정상 ")); pf(S.ref - band(), 2); Serial.print('~'); pf(S.ref + band(), 2); Serial.print(F(" Ω")); }
  Serial.print(F(" label=")); Serial.println(label);
  Serial.print(F("# LCD ")); if (lcdOK) { Serial.print(F("0x")); Serial.println(lcdAddr, HEX); } else Serial.println(F("없음"));
}

void help() {
  Serial.println(F("# ---- 명령 (입력 후 Enter) ----"));
  Serial.println(F("# q              측정 + 판정 (m도 같음)"));
  Serial.println(F("# a              자동 측정(2초마다) 켜기/끄기"));
  Serial.println(F("# ref            지금 용기의 시료를 기준으로 저장 (5세트 평균)"));
  Serial.println(F("# refset 28.03   기준값 직접 입력 [Ω]"));
  Serial.println(F("# cal 26.99 30.26        W/C 0.40·0.60의 Z로 기울기 계산"));
  Serial.println(F("# cal 26.99 30.26 0.4 0.6  (W/C를 직접 지정할 때)"));
  Serial.println(F("# slope 16.35 / dwc 0.057  기울기 [Ω/WC] / 판정선 [W/C] 직접 입력"));
  Serial.println(F("# w              물 넣은 순간 표시 (경과 시간 기록 시작)"));
  Serial.println(F("# l 이름         시료 이름 (예: l WC50-2)"));
  Serial.println(F("# rq 330         기준저항 [Ω]   info 설정 보기   reset 초기화"));
  Serial.println(F("#COLS MEAS,ms,label,SQ,t_min,Z,REF,dZ,BAND,dWC_est,judge"));
  Serial.println(F("#COLS REP,ms,label,SQ,rep,Z,S9_V,S1_V"));
}

void handle(char *s) {
  while (*s == ' ') s++;
  char *arg = strchr(s, ' '); if (arg) { *arg++ = 0; while (*arg == ' ') arg++; }
  if (!strcmp(s, "m") || !strcmp(s, "q")) doMeasure();
  else if (!strcmp(s, "ref")) doReference();
  else if (!strcmp(s, "refset") && arg) { S.ref = atof(arg); S.refSD = NAN; save(); info(); }
  else if (!strcmp(s, "cal") && arg) {
    float zl = NAN, zh = NAN, wl = 0.40, wh = 0.60; char *p = arg;
    zl = strtod(p, &p); zh = strtod(p, &p);
    float t = strtod(p, &p); if (t > 0) { wl = t; t = strtod(p, &p); if (t > 0) wh = t; }
    if (wh > wl && zh != zl) { S.slope = (zh - zl) / (wh - wl); save(); }
    else Serial.println(F("# cal 값 확인: cal Z_low Z_high [WC_low WC_high]"));
    info();
  }
  else if (!strcmp(s, "slope") && arg) { S.slope = atof(arg); save(); info(); }
  else if (!strcmp(s, "dwc") && arg) { S.dwc = atof(arg); save(); info(); }
  else if (!strcmp(s, "rq") && arg) { S.rq = atof(arg); save(); info(); }
  else if (!strcmp(s, "w")) { waterMs = millis(); head(F("WATER")); Serial.println(F("0")); lcdLine(0, "Water t=0 set"); lcdLine(1, "timer started"); }
  else if (!strcmp(s, "l") && arg) { strncpy(label, arg, 16); label[16] = 0; for (char *p = label; *p; p++) if (*p == ',') *p = '_'; Serial.print(F("# label=")); Serial.println(label); lcdLine(1, label); }
  else if (!strcmp(s, "a")) { autoOn = !autoOn; Serial.print(F("# auto=")); Serial.println(autoOn ? F("on") : F("off")); lcdLine(0, autoOn ? "AUTO on" : "AUTO off"); lcdLine(1, autoOn ? "every 2 s" : "PC: q = measure"); }
  else if (!strcmp(s, "info")) info();
  else if (!strcmp(s, "reset")) { defaults(); save(); info(); }
  else if (!strcmp(s, "h") || !strcmp(s, "help")) help();
  else if (*s) { Serial.print(F("# 모르는 명령: ")); Serial.println(s); }
}

// =====================================================================
void setup() {
  Serial.begin(115200);
  Serial.println(F("# boot ok (LCD 찾는 중...)"));   // LCD 배선이 틀려도 이 줄은 먼저 뜸
  pinMode(PIN_DRV, INPUT); pinMode(PIN_RET, INPUT);     // 측정할 때만 출력
  load();
  // I2C 선 검사: SDA(A4)·SCL(A5)이 LOW로 붙어 있으면 Wire가 멈추므로 LCD를 건너뜀
  pinMode(A4, INPUT_PULLUP); pinMode(A5, INPUT_PULLUP); delay(5);
  bool sdaHi = digitalRead(A4), sclHi = digitalRead(A5);
  if (!sdaHi || !sclHi) {
    Serial.print(F("# I2C 선 이상: "));
    if (!sdaHi) Serial.print(F("SDA(A4) LOW "));
    if (!sclHi) Serial.print(F("SCL(A5) LOW "));
    Serial.println(F("→ LCD 건너뜀. LCD 선(SDA→A4, SCL→A5, VCC→5V, GND→GND) 확인"));
    lcdBad = true;
  }
  if (!lcdBad) Wire.begin();
#if defined(WIRE_HAS_TIMEOUT)
  Wire.setWireTimeout(25000, true);                    // LCD 선이 잘못돼도 멈추지 않게
#endif
  if (!lcdBad) lcdInit();
  Serial.println(lcdOK ? F("# LCD ok") : F("# LCD 없음 (SDA→A4, SCL→A5, 5V, GND 확인) - 측정은 시리얼로 계속 가능"));
  lcdLine(0, "2jo W/C meter SQ");
  if (isnan(S.ref)) lcdLine(1, "q=meas ref=REF");
  else { char l[17], a[9]; dtostrf(S.ref, 5, 2, a); snprintf(l, 17, "REF %s ready", a); lcdLine(1, l); }
  Serial.println(F("# 2조 W/C 판별기 Rev7b (사각파 전용, 버튼 없음) 시작"));
  help(); info();
}

char buf[40]; uint8_t blen = 0;
unsigned long lastAuto = 0;

void loop() {
  while (Serial.available()) {
    char c = Serial.read();
    if (c == '\n' || c == '\r') { if (blen) { buf[blen] = 0; handle(buf); blen = 0; lastAuto = millis(); } }
    else if (blen < sizeof(buf) - 1) buf[blen++] = c;
  }
  if (autoOn && millis() - lastAuto >= AUTO_MS) { doMeasure(); lastAuto = millis(); }
}
