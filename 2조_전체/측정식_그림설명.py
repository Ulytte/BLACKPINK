import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch
plt.rcParams["font.family"]="Noto Sans CJK KR"
OR="#e67e22"; BL="#1f6fb2"; BR="#8a6410"; GR="#555"; RD="#c0392b"; NV="#17324d"; PU="#7b3fa0"
A2F,A3F,A2R=4.584,0.359,0.0; A3R=A2F-(A3F-A2R)
H=44; fig=plt.figure(figsize=(14,H),dpi=110)
cur=[0.995]
def sec(h,title,sub=None):
    cur[0]-=h; ax=fig.add_axes([0.05,cur[0],0.9,h]); ax.axis("off"); ax.set_xlim(0,100); ax.set_ylim(0,100)
    ax.text(0,99,title,fontsize=23,fontweight="bold",va="top",color=NV)
    if sub: ax.text(0,99-55/(h*H),sub,fontsize=15,va="top",color=GR,linespacing=1.7)
    return ax
def box(ax,x,y,w,h,fc,ec): ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.8",fc=fc,ec=ec,lw=2))
def resistor(ax,x0,x1,y,col,label,lab2=None):
    n=8; xs=[x0+(x1-x0)*i/n for i in range(n+1)]; ys=[y+(3 if i%2 else -3) if 0<i<n else y for i in range(n+1)]
    ax.plot(xs,ys,color=col,lw=3); ax.text((x0+x1)/2,y+8,label,ha="center",fontsize=16,color=col,fontweight="bold")
    if lab2: ax.text((x0+x1)/2,y-12,lab2,ha="center",fontsize=13,color=GR)
# ---------- 1. 목표
ax=sec(0.078,"① 목표: 페이스트 저항 Z 구하기")
box(ax,2,8,96,58,"#f3f7fc",NV)
ax.text(50,55,"Z  =  330 Ω  ×  ( 페이스트에서 내려간 전압 )  ÷  ( RQ에서 내려간 전압 )",ha="center",fontsize=19,fontweight="bold",color=NV)
ax.text(50,36,"왜? 한 줄로 연결돼서 같은 전류가 둘 다 지나가.  같은 전류면, 저항이 몇 배 크면 내려가는 전압도 몇 배 커.",ha="center",fontsize=14,color=GR)
ax.text(50,20,"→ 그러니까 '내려간 전압 두 개'만 알면 끝",ha="center",fontsize=16,color=RD,fontweight="bold")
# ---------- 2. 회로와 문제
ax=sec(0.095,"② 회로: Arduino는 A2, A3 두 점의 전압만 잴 수 있어")
y=45
ax.plot([6,18],[y,y],color="k",lw=3); resistor(ax,18,42,y,OR,"RQ 330 Ω","값을 앎"); ax.plot([42,56],[y,y],color="k",lw=3)
resistor(ax,56,80,y,BR,"페이스트 Z","구하려는 값"); ax.plot([80,93],[y,y],color="k",lw=3)
ax.text(5,y,"D9",ha="right",va="center",fontsize=18,fontweight="bold"); ax.text(94,y,"D8",ha="left",va="center",fontsize=18,fontweight="bold")
for x,t in ((12,"A2"),(49,"A3")): ax.plot(x,y,"o",color=BL,ms=13); ax.text(x,y-14,f"{t} (잼)",ha="center",fontsize=16,color=BL,fontweight="bold")
ax.text(93,y-14,"D8 (안 잼)",ha="center",fontsize=16,color=RD,fontweight="bold")
box(ax,2,2,96,13,"#fdecea",RD)
ax.text(50,8.5,"문제: 페이스트에서 내려간 전압 = A3 − (D8 전압)인데, D8 전압을 몰라.  (핀은 정확히 0 V, 5 V가 아니야)",ha="center",va="center",fontsize=14.5,color=RD,fontweight="bold")
# ---------- 3,4 계단
def ladder(ax,fwd):
    xL,x1,x2,x3,x4,xR=5,20,44,55,80,95; yv=lambda v: 12+v*14
    a2=A2F if fwd else A2R; a3=A3F if fwd else A3R; d8=A2R if fwd else A2F
    pts=[(xL,a2),(x1,a2),(x2,a3),(x3,a3),(x4,d8),(xR,d8)]
    ax.add_patch(Rectangle((x1,8),x2-x1,74,fc=OR,alpha=0.08,ec="none")); ax.add_patch(Rectangle((x3,8),x4-x3,74,fc=BR,alpha=0.10,ec="none"))
    ax.text((x1+x2)/2,84,"RQ 구간",ha="center",fontsize=13,color=OR); ax.text((x3+x4)/2,84,"페이스트 구간",ha="center",fontsize=13,color=BR)
    ax.plot([p[0] for p in pts],[yv(p[1]) for p in pts],color="k",lw=3)
    ax.axhline(12,color="#bbb",lw=1); ax.text(0,12,"0 V",ha="right",va="center",fontsize=11,color=GR)
    ax.text(xL-1,yv(a2),"D9",ha="right",va="center",fontsize=14,fontweight="bold")
    ax.plot(12,yv(a2),"o",color=BL,ms=12); ax.text(13,yv(a2)+5,f"A2 = {a2:.2f}",ha="left",fontsize=16,color=BL,fontweight="bold")
    ax.plot(49,yv(a3),"o",color=BL,ms=12); ax.text(49,yv(a3)+5,f"A3 = {a3:.2f}",ha="center",fontsize=16,color=BL,fontweight="bold")
    ax.text(xR,yv(d8)+5,"D8 = ?",ha="right",fontsize=15,color=RD,fontweight="bold")
    ax.annotate("",(x2-1,yv(a3)),(x2-1,yv(a2)),arrowprops=dict(arrowstyle="<->",color=OR,lw=2))
    ax.text(x2-2,(yv(a2)+yv(a3))/2,"RQ에서\n내려간 전압",ha="right",va="center",fontsize=13,color=OR,fontweight="bold")
    ax.text((x3+x4)/2,(yv(a3)+8) if fwd else (yv(a3)-12),"페이스트에서 내려간 전압 (조금)",ha="center",fontsize=13,color=BR,fontweight="bold")
ax=sec(0.155,"③ 정방향: D9를 HIGH, D8을 LOW로","그래프 높이 = 전압.  전류는 높은 데서 낮은 데로 흐르고, 저항을 지나면 전압이 내려가.\nA2는 D9에 바로 붙어 있어서, 지금 A2 = 핀의 HIGH 전압이야.")
a=fig.add_axes([0.08,cur[0]+0.005,0.86,0.105]); a.axis("off"); a.set_xlim(0,100); a.set_ylim(0,92); ladder(a,True)
ax=sec(0.155,"④ 역방향: 0.5 ms 뒤 D9를 LOW, D8을 HIGH로 바꿈","이번엔 D9가 LOW라서, 지금 A2 = 핀의 LOW 전압이야.\n→ A2 하나로 HIGH와 LOW를 둘 다 알게 됐어!")
a=fig.add_axes([0.08,cur[0]+0.005,0.86,0.105]); a.axis("off"); a.set_xlim(0,100); a.set_ylim(0,92); ladder(a,False)
# ---------- 5. 핵심 아이디어
ax=sec(0.09,"⑤ 핵심: D8 대신 A2를 쓴다")
box(ax,2,6,96,72,"#f6f0fb",PU)
ax.text(50,66,"D9와 D8은 같은 종류의 핀이라, LOW일 때 같은 전압, HIGH일 때 같은 전압을 내.",ha="center",fontsize=16,color=PU,fontweight="bold")
ax.text(50,46,"정방향의 D8(LOW)  =  역방향의 A2  =  0.00 V",ha="center",fontsize=17)
ax.text(50,28,"역방향의 D8(HIGH)  =  정방향의 A2  =  4.58 V",ha="center",fontsize=17)
ax.text(50,11,"→ 이제 D8을 안 재도 '?'를 채울 수 있어",ha="center",fontsize=15,color=RD,fontweight="bold")
# ---------- 6. 표
ax=sec(0.135,"⑥ 방향마다 '내려간 전압' 계산")
cols=[2,30,66]; ax.text(cols[1],82,"정방향",fontsize=18,fontweight="bold",ha="left"); ax.text(cols[2],82,"역방향",fontsize=18,fontweight="bold",ha="left")
rows=[("페이스트에서\n내려간 전압",BR,f"A3정 − A2역\n= {A3F:.3f} − {A2R:.3f} = {A3F-A2R:.3f}",f"A2정 − A3역\n= {A2F:.3f} − {A3R:.3f} = {A2F-A3R:.3f}"),
      ("RQ에서\n내려간 전압",OR,f"A2정 − A3정\n= {A2F:.3f} − {A3F:.3f} = {A2F-A3F:.3f}",f"A3역 − A2역\n= {A3R:.3f} − {A2R:.3f} = {A3R-A2R:.3f}")]
for i,(lab,c,f,r) in enumerate(rows):
    y=58-i*30; ax.text(cols[0],y,lab,fontsize=16,color=c,fontweight="bold",va="center",linespacing=1.3)
    ax.text(cols[1],y,f,fontsize=15,va="center",linespacing=1.5); ax.text(cols[2],y,r,fontsize=15,va="center",linespacing=1.5)
ax.text(50,4,"두 방향 값이 같아. 한 방향만 써도  Z = 330 × 0.359 ÷ 4.225 = 28.04 Ω",ha="center",fontsize=15,color=RD,fontweight="bold")
# ---------- 7. S9 S1 로 묶기
ax=sec(0.20,"⑦ 펌웨어는 양방향을 더해서 써: 이게 S9, S1","같은 숫자를 'A2끼리, A3끼리' 모아 다시 쓴 것뿐이야.  새 계산이 아니야.")
ax.text(2,74,"먼저 이름 붙이기",fontsize=17,fontweight="bold")
ax.text(4,64,f"S9  =  A2정 − A2역  =  {A2F:.3f} − {A2R:.3f}  =  {A2F-A2R:.3f}",fontsize=16,color=BL)
ax.text(62,64,"← 핀이 거는 전체 전압",fontsize=14,color=GR)
ax.text(4,56,f"S1  =  A3정 − A3역  =  {A3F:.3f} − {A3R:.3f}  =  {A3F-A3R:.3f}",fontsize=16,color=BL)
ax.text(62,56,"← A3가 오르내린 폭",fontsize=14,color=GR)
box(ax,1,26,47,22,"#fbf5e8",BR)
ax.text(24.5,43,"페이스트 (정 + 역)",ha="center",fontsize=16,fontweight="bold",color=BR)
ax.text(24.5,36,"(A3정 − A2역) + (A2정 − A3역)",ha="center",fontsize=14)
ax.text(24.5,29.5,f"= S9 + S1 = {A2F-A2R+A3F-A3R:.3f}",ha="center",fontsize=16,fontweight="bold",color=BR)
box(ax,52,26,47,22,"#fdf1e6",OR)
ax.text(75.5,43,"RQ (정 + 역)",ha="center",fontsize=16,fontweight="bold",color=OR)
ax.text(75.5,36,"(A2정 − A3정) + (A3역 − A2역)",ha="center",fontsize=14)
ax.text(75.5,29.5,f"= S9 − S1 = {A2F-A2R-(A3F-A3R):.3f}",ha="center",fontsize=16,fontweight="bold",color=OR)
ax.text(50,14,"괄호를 풀고 A2끼리, A3끼리 모으면 S9, S1이 나와.",ha="center",fontsize=15,color=GR)
ax.text(50,5,"그래서 '더하기 = 페이스트 쪽', '빼기 = RQ 쪽'이야.",ha="center",fontsize=16,color=RD,fontweight="bold")
# ---------- 8. 결과
ax=sec(0.085,"⑧ 나누면 끝")
box(ax,2,8,96,64,"#eef7f0","#2e8b57")
ax.text(50,58,"Z  =  330  ×  (S9 + S1)  ÷  (S9 − S1)",ha="center",fontsize=22,fontweight="bold",color=NV)
ax.text(50,38,f"=  330  ×  {A2F-A2R+A3F-A3R:.3f}  ÷  {A2F-A2R-(A3F-A3R):.3f}  =  {330*(A2F-A2R+A3F-A3R)/(A2F-A2R-(A3F-A3R)):.2f} Ω",ha="center",fontsize=21,fontweight="bold",color=RD)
ax.text(50,18,"양쪽 다 '두 방향 합'이라 2배씩 들어 있어서, 나누면 ⑥의 한 방향 값과 똑같아.",ha="center",fontsize=14.5,color=GR)
fig.savefig("/home/user/BLACKPINK/2조_전체/측정식_그림설명.png",dpi=110)
print(cur[0])
