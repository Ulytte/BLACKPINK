# 하프 브레드보드(400홀: 행 1~30, a~e / f~j, 양쪽 레일 끊김 없음)용 실험 보드 Rev 6
# 사인파 + 온도 + (선택) 구리 74HC14. 사각파·버튼 없음. LCD는 Arduino에 직접(A4/A5).
# 커패시터: 팀 보유품 기준 CS = 104 × 3 병렬, CV = 104, CD = 104, CD2 = MKT 0.1 µF
# 레일 표기: T+/T- = a 쪽 레일, B+/B- = j 쪽 레일. 뒤 숫자는 "그 행 옆" (레일은 어디 꽂아도 같음)
import json, pathlib
P=[]; H={}; N={}; J=[]; X=[]
def part(name,val,kind,a,b): P.append([name,val,kind]); H[name+'.1']=a; H[name+'.2']=b
def net(n,color,*ends): N.setdefault(n,{'color':color,'ends':[]})['ends']+=list(ends)
def jump(n,a,b,c): J.append([n,a,b,c])
def ext(k,h): H[k]=h; X.append([k,h])
# LM358 (행 8~11)
for k,h in {1:'e8',2:'e9',3:'e10',4:'e11',8:'f8',7:'f9',6:'f10',5:'f11'}.items(): H[f'U1.{k}']=h
# 필터
part('RA','10 kΩ','resistor','b2','b5')
part('RB','10 kΩ','resistor','c5','c10')
part('C1','10 nF (103)','capacitor','d5','d8')
part('C2','4.7 nF (472)','capacitor','a10','T-10')
# 버퍼 출력 풀다운 1k ×3
part('RPA1','1 kΩ','resistor','b8','T-8'); part('RPA2','1 kΩ','resistor','c8','T-7'); part('RPA3','1 kΩ','resistor','b9','T-9')
# 결합 커패시터 CS = 104 × 3 병렬 (14행 ↔ 16행)
part('CS1','0.1 µF (104)','capacitor','a14','a16'); part('CS2','0.1 µF (104)','capacitor','b14','b16'); part('CS3','0.1 µF (104)','capacitor','d14','d16')
part('R1','330 Ω 1%','resistor','c16','c19')
# 가상 접지
part('CD','0.1 µF (104)','capacitor','i8','B-8')
part('RPB1','1 kΩ','resistor','h9','B-9'); part('RPB2','1 kΩ','resistor','i9','B-10')
part('CV','0.1 µF (104)','capacitor','g11','B-11')
part('RV1','10 kΩ','resistor','B+12','h11')
part('RV2a','4.7 kΩ','resistor','i11','i13')
part('RV2b','1 kΩ','resistor','h13','B-13')
# 온도센서
part('RT','4.7 kΩ','resistor','B+22','g22')
# 구리 (선택): 74HC14 행 24~30
for k in range(1,8): H[f'U2.{k}']=f'e{23+k}'
for k in range(8,15): H[f'U2.{k}']=f'f{38-k}'
part('RF','1 MΩ','resistor','a24','a25')
part('CD2','0.1 µF (MKT)','capacitor','i24','B-24')
# 점퍼
jump('SINE','a8','a9','I'); jump('SINE','c9','c14','I')
jump('GND','a11','T-11','G')
jump('5V','j8','B+8','P')
jump('VG','g9','g10','V')
jump('CUOUT','b25','b26','F'); jump('GND','a28','T-28','G'); jump('GND','a30','T-30','G')
jump('GND','h25','B-25','G'); jump('GND','h27','B-27','G'); jump('GND','h29','B-29','G')
# 레일 좌우 연결 (사진처럼 보드 끝에서 + 끼리, − 끼리)
jump('5V','T+1','B+1','P'); jump('GND','T-1','B-1','G')
# 바깥 선
ext('UNO.5V','T+3'); ext('UNO.GND','T-3')
ext('UNO.D3','a2'); ext('UNO.A1','e16'); ext('UNO.A0','b19'); ext('E1','a19'); ext('E4','j9')
ext('UNO.D2','i22'); ext('DS.yellow','h22'); ext('DS.red','B+20'); ext('DS.black','B-20')
ext('UNO.D5','a27'); ext('UNO.D6','j24'); ext('CuA','b24'); ext('CuB','b30')
net('5V','P','UNO.5V','DS.red','RT.1','U1.8','RV1.1','CD.1')
net('GND','G','UNO.GND','DS.black','U1.4','C2.2','RV2b.2','CV.2','CD.2','RPA1.2','RPA2.2','RPA3.2','RPB1.2','RPB2.2',
    'U2.7','U2.5','U2.9','U2.11','U2.13','CD2.2','CuB')
net('DATA','T','UNO.D2','DS.yellow','RT.2')
net('PWM','I','UNO.D3','RA.1'); net('FX','I','RA.2','RB.1','C1.1'); net('FY','I','RB.2','C2.1','U1.3')
net('SINE','I','U1.1','U1.2','C1.2','CS1.1','CS2.1','CS3.1','RPA1.1','RPA2.1','RPA3.1')
net('VD','V','CS1.2','CS2.2','CS3.2','R1.1','UNO.A1')
net('NODE','V','R1.2','E1','UNO.A0')
net('VG','V','U1.7','U1.6','RPB1.1','RPB2.1','E4')
net('VREF','V','RV1.2','RV2a.1','CV.1','U1.5'); net('VR2','V','RV2a.2','RV2b.1')
net('VCU','P','UNO.D6','U2.14','CD2.1'); net('CUIN','F','U2.1','RF.1','CuA'); net('CUOUT','F','U2.2','RF.2','U2.3'); net('FREQ','F','U2.4','UNO.D5')
d={'configuration':'HALF-Rev6','board':'400홀 하프 (행 1~30, 레일 연속)','nets':N,'parts':P,'holes':H,'board_jumpers':J,'external_leads':X,
   'not_on_board':['LCD VCC→5V 레일, GND→GND 레일, SDA→Arduino A4, SCL→Arduino A5 (직접)']}
pathlib.Path(__file__).with_name('wiring-HALF.json').write_text(json.dumps(d,ensure_ascii=False,indent=1),encoding='utf8'); print('ok',len(P),'parts')
