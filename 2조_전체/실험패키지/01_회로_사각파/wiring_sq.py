# 사각파 전용 보드 Rev 7 — 칩·레일 없음. Rev 6.1의 사각파 구멍(30·34·38행) 그대로 + 버튼(40·42행)
# 구멍 번호 = 보드에 인쇄된 번호 (팀 보드 방향: a줄이 위일 때 1행이 오른쪽)
import json, pathlib
P=[]; H={}; N={}; J=[]; X=[]
def part(name,val,kind,*legs):
    P.append([name,val,kind])
    for i,h in enumerate(legs,1): H[f'{name}.{i}']=h
def net(n,color,*ends): N.setdefault(n,{'color':color,'ends':[]})['ends']+=list(ends)
def ext(k,h): H[k]=h; X.append([k,h])
part('RQ','330 Ω 1%','resistor','c30','c34')
# 택트 스위치: 가운데 홈을 건너 꽂음. 대각선(1번·4번)에 선을 물리면 다리 방향과 상관없이 동작
part('SW','버튼','button','e40','e42','f40','f42')
ext('UNO.D9','a30'); ext('UNO.A2','b30')
ext('Q1','a34'); ext('UNO.A3','b34')
ext('UNO.D8','a38'); ext('Q4','b38')
ext('UNO.D7','a40'); ext('UNO.GND','j42')
net('QDRV','I','UNO.D9','RQ.1','UNO.A2')
net('QNODE','V','RQ.2','Q1','UNO.A3')
net('QRET','I','UNO.D8','Q4')
net('BTN','V','UNO.D7','SW.1')
net('GND','G','UNO.GND','SW.4')
d={'configuration':'SQ-Rev7','nets':N,'parts':P,'holes':H,'board_jumpers':J,'external_leads':X,
   'not_on_board':'LCD: VCC → Arduino 5V, GND → Arduino GND, SDA → A4, SCL → A5 (모두 Arduino에 직접). 집게: Q1 → 와셔 E1 볼트, Q4 → 와셔 E4 볼트'}
pathlib.Path(__file__).with_name('wiring-SQ.json').write_text(json.dumps(d,ensure_ascii=False,indent=1),encoding='utf8')
print('ok',len(P),'parts',len(X),'leads')
