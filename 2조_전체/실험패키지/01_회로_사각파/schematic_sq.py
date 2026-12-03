# 사각파 전용 회로도 (Rev 7). 배선 데이터(wiring-SQ.json)와 같은 연결을 기호로 그림
import pathlib, html
F="'Noto Sans CJK KR',sans-serif"
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 860" width="1500" height="860" font-family="{F}">',
   ]  # 배경 투명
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
L((720,230),(800,230),(800,360),(816,360),c=OR)   # → E1 볼트 끝 집게 Q1
t(822,340,'집게 Q1',16,'#555','end')
# 용기
o.append('<rect x="880" y="150" width="300" height="380" rx="10" fill="#f3efe4" stroke="#8a7f62" stroke-width="3"/>')
o.append('<rect x="882" y="270" width="296" height="258" fill="#cfc6b0" opacity=".7"/>')
t(1030,180,'PET 용기 67 × 67 × 100 mm',17,'#5a4d2c','middle',True)
t(1030,515,'시멘트 페이스트 (충전 약 50 mm)',16,'#5a4d2c')
# 와셔 전극 조립 (안 → 밖: 볼트 머리 · M4 · M8 · M12(전극) | 벽 | M12 · M4 · 너트), 집게는 볼트 끝
o.append('<rect x="876" y="150" width="8" height="380" fill="#8a7f62"/><rect x="1176" y="150" width="8" height="380" fill="#8a7f62"/>')
def R(x,w,h,c,yc=360): o.append(f'<rect x="{x}" y="{yc-h/2}" width="{w}" height="{h}" fill="{c}" stroke="#4b5560" stroke-width="1"/>')
SS='#9aa6b2'; DK='#6b7682'
def stack(sign,wall):  # sign=+1: 왼쪽 벽(안쪽이 오른쪽), -1: 오른쪽 벽
    xin=wall+4 if sign>0 else wall-4; xout=wall-4 if sign>0 else wall+4
    tip=xout-sign*42
    # 볼트 몸통
    a,b=sorted([tip, xin+sign*27]); R(a,b-a,10,'#b8c1ca')
    x=xin
    for w,h,c in [(6,120,SS),(6,80,SS),(5,44,SS),(10,28,DK)]:   # M12 · M8 · M4 · 볼트 머리
        R(x if sign>0 else x-w,w,h,c); x+=sign*w
    head_end=x
    x=xout
    for w,h,c in [(6,120,SS),(5,44,SS),(14,30,DK)]:              # M12 · M4 · 너트
        R(x-w if sign>0 else x,w,h,c); x-=sign*w
    # 집게
    a=tip+sign*6; e=tip-sign*18   # 집게 턱이 볼트 끝을 물고, 바깥쪽에서 선과 이어짐
    o.append(f'<path d="M{a} 355 L{e} 347 L{e} 373 L{a} 365" stroke="{OR}" stroke-width="4" fill="none" stroke-linejoin="round"/>')
    return head_end,tip
hL,tL=stack(+1,880); hR,tR=stack(-1,1180)
t(892,445,'E1',18,'#222','start',True); t(1168,445,'E4',18,'#222','end',True)
t(892,470,'SUS 와셔 M12',14,'#555','start'); t(1168,470,'SUS 와셔 M12',14,'#555','end')
res(925,360,1135,'페이스트 Z','측정 대상 (약 27~30 Ω)','#7a5c12')
L((hL,360),(925,360),c='#7a5c12'); L((1135,360),(hR,360),c='#7a5c12')
L((tR+18,360),(1260,360),(1260,600),c=OR)
L((1260,600),(1260,640),(400,640),(400,440),(340,440),c=OR)
t(1268,345,'집게 Q4',16,'#555','start')
t(1030,560,'볼트 M4 · 집게는 용기 밖 볼트 끝에 연결',14,'#555')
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
     ('판정','|ΔZ| ≤ 0.93 Ω → NORMAL, 위 HIGH W! (물 많음), 아래 LOW W!')]
for i,(k,v) in enumerate(box):
    t(820,700+i*34,k,17,OR if i==0 else BL if i==1 else '#17324d','start',True); t(900,700+i*34,v,17,'#333','start')
o.append('</svg>')
pathlib.Path(__file__).with_name('schematic-SQ.svg').write_text('\n'.join(o),encoding='utf8'); print('ok')
