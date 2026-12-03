# 사각파 전용 회로도 (Rev 7). 배선 데이터(wiring-SQ.json)와 같은 연결을 기호로 그림
import pathlib, html
F="'Noto Sans CJK KR',sans-serif"
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 860" width="1500" height="860" font-family="{F}">',
   '<rect width="100%" height="100%" fill="#fff"/>']
def t(x,y,s,fs=20,c='#17324d',a='middle',b=False): o.append(f'<text x="{x}" y="{y}" font-size="{fs}" fill="{c}" text-anchor="{a}" font-weight="{700 if b else 400}">{html.escape(s)}</text>')
def L(*pts,c='#222',w=3,d=''): o.append(f'<polyline points="{" ".join(f"{x},{y}" for x,y in pts)}" fill="none" stroke="{c}" stroke-width="{w}" {d}/>')
def dot(x,y,c='#222'): o.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{c}"/>')
def res(x1,y,x2,lab,sub,c='#222'):   # 가로 저항 (지그재그)
    n=6; w=(x2-x1); seg=w/(n*2); pts=[(x1,y)]
    for i in range(n*2): pts.append((x1+seg*(i+0.5), y+(-14 if i%2==0 else 14)))
    pts.append((x2,y)); L(*pts,c=c); t((x1+x2)/2,y-26,lab,20,c,b=True); t((x1+x2)/2,y+44,sub,16,'#555')
OR='#e67e22'; BL='#1f6fb2'
# Arduino
o.append('<rect x="60" y="120" width="250" height="560" rx="14" fill="#eaf2fb" stroke="#1f6fb2" stroke-width="3"/>')
t(185,160,'Arduino Uno',26,'#17324d','middle',True)
pins=[('D9','출력 +/−',230),('A2','입력',300),('A3','입력',370),('D8','출력 −/+',440),('D7','버튼 입력',520),('A4 · A5','I2C (LCD)',600)]
for p,r,y in pins:
    L((310,y),(340,y)); t(296,y+7,p,20,'#17324d','end',True); t(80,y+7,r,15,'#666','start')
# D9 → RQ → 노드 → E1
yT=230
L((340,230),(420,230),c=OR); dot(420,230,OR)
L((340,300),(420,300),(420,230),c=BL)          # A2 탭
res(420,230,620,'RQ 330 Ω (1%)','기준 저항',OR)
L((620,230),(720,230),c=OR); dot(720,230,BL)
L((340,370),(720,370),(720,230),c=BL)          # A3 탭
L((720,230),(880,230),c=OR)                     # → E1 집게 Q1
t(800,215,'집게 Q1',16,'#555')
# 용기
o.append('<rect x="880" y="150" width="300" height="380" rx="10" fill="#f3efe4" stroke="#8a7f62" stroke-width="3"/>')
o.append('<rect x="882" y="270" width="296" height="258" fill="#cfc6b0" opacity=".7"/>')
t(1030,180,'PET 용기 67 × 67 × 100 mm',17,'#5a4d2c','middle',True)
t(1030,515,'시멘트 페이스트 (충전 약 50 mm)',16,'#5a4d2c')
o.append('<rect x="900" y="300" width="14" height="120" fill="#7d8a96"/><rect x="1146" y="300" width="14" height="120" fill="#7d8a96"/>')
t(907,445,'E1',18,'#222','middle',True); t(1153,445,'E4',18,'#222','middle',True)
t(907,470,'SUS 와셔',14,'#555'); t(1153,470,'SUS 와셔',14,'#555')
L((880,230),(907,230),(907,300),c=OR)
res(930,360,1130,'페이스트 Z','측정 대상 (약 27~30 Ω)','#7a5c12')
L((914,360),(930,360),c='#7a5c12'); L((1130,360),(1146,360),c='#7a5c12')
L((1153,300),(1153,230),(1260,230),(1260,600),(1260,600),c=OR)
L((1260,600),(1260,640),(400,640),(400,440),(340,440),c=OR)
t(1290,420,'집게 Q4',16,'#555','start')
# 버튼
L((340,520),(470,520),c=BL); o.append('<circle cx="470" cy="520" r="5" fill="#fff" stroke="#222" stroke-width="2"/><circle cx="530" cy="520" r="5" fill="#fff" stroke="#222" stroke-width="2"/>')
L((470,505),(530,495)); L((500,500),(500,482)); L((488,482),(512,482)); t(500,470,'버튼',16,'#222')
L((535,520),(580,520),(580,560)); L((560,560),(600,560)); L((566,568),(594,568)); L((573,576),(587,576)); t(620,566,'GND',16,'#222','start')
t(600,505,'짧게: 측정 · 1.5초: 기준 저장',14,'#555','start')
# LCD
o.append('<rect x="440" y="700" width="330" height="110" rx="10" fill="#e8f5e9" stroke="#2e8b57" stroke-width="3"/>')
t(605,740,'I2C LCD 16 × 2',20,'#1b5e20','middle',True); t(605,772,'Z 28.55 R 28.03',18,'#1b5e20'); t(605,798,'NORMAL  WC+0.03',18,'#1b5e20')
L((340,600),(380,600),(380,755),(440,755),c=BL); t(392,690,'SDA·SCL, 5V·GND',14,'#555','start')
# 주석
t(60,60,'W/C 판별기 회로도 — 사각파 전용 (Rev 7)',30,'#17324d','start',True)
t(60,95,'칩 없음 · 부품: Arduino, 저항 1개, 와셔 전극 2개, 버튼, LCD',18,'#555','start')
box=[('D9·D8','500 µs마다 극성을 바꿔 1 kHz 사각파 전류를 흘림 (평균 전류 0)'),
     ('A2·A3','극성 전환 150 µs 뒤 두 점 전압을 읽고 200주기 평균'),
     ('계산','Z = RQ · (S9 + S1) / (S9 − S1),  3회 중앙값'),
     ('판정','|Z − 기준| ≤ 0.93 Ω → NORMAL, 크면 HIGH W! (물 많음)')]
for i,(k,v) in enumerate(box):
    t(820,700+i*34,k,17,OR if i==0 else BL if i==1 else '#17324d','start',True); t(900,700+i*34,v,17,'#333','start')
o.append('</svg>')
pathlib.Path(__file__).with_name('schematic-SQ.svg').write_text('\n'.join(o),encoding='utf8'); print('ok')
