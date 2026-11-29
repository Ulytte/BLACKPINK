# 구리테이프(비접촉) RC 대조 실험 예상값 (추정 모델)
#  - 74HC14 RC 발진: RF 1 MΩ, 벽 C 16 pF × 2, 잡종 용량 8.5 pF (rc_osc.py와 같은 가정)
#  - 경우 1: 와셔 집게를 뺀 상태 (페이스트 떠 있음)
#  - 경우 2: 와셔 집게가 E1·E4(사인 회로)에 꽂힌 상태 → 페이스트가 와셔→330 Ω→버퍼로 교류 접지
import json
from sim import run
import numpy as np
SCH=("Bth th 0 V = 1.6 + 1.1*V(sq)/5\nBst st 0 V = 2.5*(1 - tanh((V(in)-V(th))/0.005))\n"
     "Rd st sq 1k\nCd sq 0 1p\nBo o 0 V = V(sq)\nRo o out 50\nRF out in 1meg\n")
def f_of(t,v):
    m=t>t[-1]*0.4; tt=t[m]; x=v[m]-2.5; up=tt[1:][(x[:-1]<0)&(x[1:]>=0)]
    return (len(up)-1)/(up[-1]-up[0])
def cu(R,grounded,Cw=16e-12,Cs=8.5e-12,tag=''):
    net=SCH+f"Cwa in pa {Cw}\nRp1 pa pc {R/2}\nRp2 pc pb {R/2}\nCwb pb 0 {Cw}\nCab in 0 0.5p\nCst in 0 {Cs}\n"
    if grounded: net+="Rw pc 0 530\n"     # 페이스트 가운데 → 와셔 → R1 330 + 페이스트 쪽 약 200 Ω → 교류 접지
    net+=".ic v(sq)=5 v(in)=0\n"
    t,c=run(net,1.5e-3,0.01e-6,['out'],f'cu_{tag}'); return f_of(t,c['out'])
res={}
for g in (0,1):
    rows=[]
    for name,R in (('소금물 2 g/L (약 620 Ω)',620),('소금물 4 g/L (약 330 Ω)',330),('페이스트 (약 200 Ω)',200),('소금물 8 g/L (약 175 Ω)',175),('빈 용기',1e9)):
        f=cu(R,g,tag=f'{g}_{int(min(R,1e6))}'); rows.append((name,R,f)); print(g,name,round(f))
    res['grounded' if g else 'floating']=rows
f0=cu(200,1,Cs=9.5e-12,tag='cs'); print('stray +1pF',round(f0))
res['stray_plus_1pF_grounded']=f0
json.dump(res,open('results_cu.json','w'),ensure_ascii=False,indent=1)
