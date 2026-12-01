# 실험 보드 Rev 6 — 830홀 보드의 1~25행만 사용 (레일 끊김 구간 밖), 사인파 + 온도 전용
# 팀 보유품: CS = 104 × 3 병렬, CV = 104, CD = 104. LCD는 Arduino에 직접 연결.
# 레일 구멍 번호 n은 830홀 보드의 실제 레일 구멍 번호 (행 r 옆 = 3 + ((n−1)//5)·6 + (n−1)%5 = r)
import json, pathlib
def rail(side,row):
    best=min(range(1,26),key=lambda n: abs(3+((n-1)//5)*6+(n-1)%5-row)); return f'{side}{best}'
P=[]; H={}; N={}; J=[]; X=[]
def part(name,val,kind,a,b): P.append([name,val,kind]); H[name+'.1']=a; H[name+'.2']=b
def net(n,color,*ends): N.setdefault(n,{'color':color,'ends':[]})['ends']+=list(ends)
def jump(n,a,b,c): J.append([n,a,b,c])
def ext(k,h): H[k]=h; X.append([k,h])
used=set()
def R(side,row):
    h=rail(side,row)
    while h in used:  # 같은 레일 구멍을 두 번 쓰지 않게 옆 구멍으로
        n=int(h[2:])+1; h=f'{side}{n}'
    used.add(h); return h
for k,h in {1:'e8',2:'e9',3:'e10',4:'e11',8:'f8',7:'f9',6:'f10',5:'f11'}.items(): H[f'U1.{k}']=h
part('RA','10 kΩ','resistor','b2','b5')
part('RB','10 kΩ','resistor','c5','c10')
part('C1','10 nF (103)','capacitor','d5','d8')
part('C2','4.7 nF (472)','capacitor','a10',R('T-',7))
part('RPA1','1 kΩ','resistor','b9',R('T-',9)); part('RPA2','1 kΩ','resistor','c9',R('T-',10)); part('RPA3','1 kΩ','resistor','d9',R('T-',12))
part('CS1','0.1 µF (104)','capacitor','a14','a16'); part('CS2','0.1 µF (104)','capacitor','b14','b16'); part('CS3','0.1 µF (104)','capacitor','d14','d16')
part('R1','330 Ω 1%','resistor','c16','c19')
part('CD','0.1 µF (104)','capacitor','i8',R('B-',8))
part('RPB1','1 kΩ','resistor','h9',R('B-',9)); part('RPB2','1 kΩ','resistor','i9',R('B-',10))
part('CV','0.1 µF (104)','capacitor','g11',R('B-',11))
part('RV1','10 kΩ','resistor',R('B+',12),'h11')
part('RV2a','4.7 kΩ','resistor','i11','i13')
part('RV2b','1 kΩ','resistor','h13',R('B-',13))
part('RT','4.7 kΩ','resistor',R('B+',22),'g22')
jump('SINE','a8','a9','I'); jump('SINE','c8','c14','I')
jump('GND','a11',R('T-',11),'G'); jump('5V','j8',R('B+',8),'P'); jump('VG','g9','g10','V')
jump('5V',R('T+',4),R('B+',4),'P'); jump('GND',R('T-',4),R('B-',4),'G')       # 위·아래 레일 연결
ext('UNO.5V',R('T+',2)); ext('UNO.GND',R('T-',2))
ext('UNO.D3','a2'); ext('UNO.A1','e16'); ext('UNO.A0','b19'); ext('E1','a19'); ext('E4','j9')
ext('UNO.D2','i22'); ext('DS.yellow','h22'); ext('DS.red',R('B+',20)); ext('DS.black',R('B-',20))
ext('LCD.VCC',R('B+',24)); ext('LCD.GND',R('B-',24))
net('5V','P','UNO.5V','DS.red','LCD.VCC','RT.1','U1.8','RV1.1','CD.1')
net('GND','G','UNO.GND','DS.black','LCD.GND','U1.4','C2.2','RV2b.2','CV.2','CD.2','RPA1.2','RPA2.2','RPA3.2','RPB1.2','RPB2.2')
net('DATA','T','UNO.D2','DS.yellow','RT.2')
net('PWM','I','UNO.D3','RA.1'); net('FX','I','RA.2','RB.1','C1.1'); net('FY','I','RB.2','C2.1','U1.3')
net('SINE','I','U1.1','U1.2','C1.2','CS1.1','CS2.1','CS3.1','RPA1.1','RPA2.1','RPA3.1')
net('VD','V','CS1.2','CS2.2','CS3.2','R1.1','UNO.A1'); net('NODE','V','R1.2','E1','UNO.A0')
net('VG','V','U1.7','U1.6','RPB1.1','RPB2.1','E4')
net('VREF','V','RV1.2','RV2a.1','CV.1','U1.5'); net('VR2','V','RV2a.2','RV2b.1')
# --- Rev 6.1: 사각파 회로 (칩·레일 필요 없음). 30·34·38행 a~e
part('RQ','330 Ω','resistor','c30','c34')
ext('UNO.D9','a30'); ext('UNO.A2','b30'); ext('Q1','a34'); ext('UNO.A3','b34'); ext('UNO.D8','a38'); ext('Q4','b38')
net('QDRV','I','UNO.D9','RQ.1','UNO.A2'); net('QNODE','V','RQ.2','Q1','UNO.A3'); net('QRET','I','UNO.D8','Q4')
d={'configuration':'EXP-Rev6.1','nets':N,'parts':P,'holes':H,'board_jumpers':J,'external_leads':X,
   'not_on_board':'LCD SDA → Arduino A4, LCD SCL → Arduino A5 (직접). 탐침: Arduino A2에 선 하나 (고장 찾을 때만)'}
pathlib.Path(__file__).with_name('wiring-Rev6.json').write_text(json.dumps(d,ensure_ascii=False,indent=1),encoding='utf8'); print('ok',len(P),'parts',len(J),'jumpers',len(X),'leads')
