# 08 측정 방법 그림: 정방향/역방향 회로에 RQ 전압·페이스트 전압 표시 (슬라이드용 큰 글씨)
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
plt.rcParams["font.family"]="Noto Sans CJK KR"
INK="#1A1F2B"; MUTE="#9AA3B2"; BLUE="#1D4E89"; OR="#D9622B"; BR="#8A6410"; BG="#FAFAF8"
fig=plt.figure(figsize=(9.6,6.4),dpi=200,facecolor=BG); ax=fig.add_axes([0,0,1,1]); ax.axis("off"); ax.set_xlim(0,96); ax.set_ylim(0,64)
def res(x0,x1,y,c):
    n=8; xs=[x0+(x1-x0)*i/n for i in range(n+1)]; ys=[y+(1.7 if i%2 else -1.7) if 0<i<n else y for i in range(n+1)]
    ax.plot(xs,ys,color=c,lw=5,solid_joinstyle="miter")
def row(y,fwd):
    ax.text(0.5,y+9,"정방향" if fwd else "역방향",fontsize=26,fontweight="bold",color=INK,va="center")
    ax.text(14,y+9,"D9 → D8" if fwd else "D8 → D9",fontsize=22,color=INK,va="center")
    xD9,x1,x2,xA3,x3,x4,xD8=7,12,38,44.5,51,80,90
    ax.plot([xD9,x1],[y,y],color=INK,lw=3.5); res(x1,x2,y,OR); ax.plot([x2,x3],[y,y],color=INK,lw=3.5); res(x3,x4,y,BR); ax.plot([x4,xD8],[y,y],color=INK,lw=3.5)
    ax.text(xD9-0.8,y,"D9",ha="right",va="center",fontsize=22,fontweight="bold",color=INK); ax.text(xD8+0.8,y,"D8",ha="left",va="center",fontsize=22,fontweight="bold",color=INK)
    for x,t in ((9.5,"A2"),(xA3,"A3")): ax.plot(x,y,"o",color=BLUE,ms=13); ax.text(x,y+3,t,ha="center",fontsize=19,fontweight="bold",color=BLUE)
    ax.text((x1+x2)/2,y+3.4,"RQ 330 Ω",ha="center",fontsize=19,fontweight="bold",color=OR); ax.text((x3+x4)/2,y+3.4,"페이스트 Z",ha="center",fontsize=19,fontweight="bold",color=BR)
    a,b=(x1+3,x4-3) if fwd else (x4-3,x1+3)
    ax.add_patch(FancyArrowPatch((a,y-3.6),(b,y-3.6),arrowstyle="-|>",mutation_scale=26,color=MUTE,lw=2.6))
    for (xa,xb,c,n1,v) in ((x1,x2,OR,"RQ 전압","4.225 V"),(x3,x4,BR,"페이스트 전압","0.359 V")):
        yb=y-6.8; ax.plot([xa,xa,xb,xb],[yb+1,yb,yb,yb+1],color=c,lw=2.6)
        ax.text((xa+xb)/2,yb-3.2,f"{n1}  {v}",ha="center",va="center",fontsize=21,fontweight="bold",color=c)
row(48,True); row(16.5,False)
ax.plot([1,95],[32.5,32.5],color="#D5D8DE",lw=1.8)
fig.savefig("/tmp/claude-0/-home-user-BLACKPINK/928963c5-1dd3-543a-8e3b-f8431b520805/scratchpad/fig/method2.png",facecolor=BG)
