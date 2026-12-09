# 08 측정 방법 그림 (단일 회로, 양방향 화살표): RQ 전압·페이스트 전압 표시
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
plt.rcParams["font.family"]="Noto Sans CJK KR"
INK="#1A1F2B"; MUTE="#8A93A3"; BLUE="#1D4E89"; OR="#D9622B"; BR="#8A6410"; BG="#FAFAF8"
fig=plt.figure(figsize=(9.6,4.8),dpi=200,facecolor=BG); ax=fig.add_axes([0,0,1,1]); ax.axis("off"); ax.set_xlim(0,96); ax.set_ylim(0,48)
def res(x0,x1,y,c):
    n=8; xs=[x0+(x1-x0)*i/n for i in range(n+1)]; ys=[y+(2.6 if i%2 else -2.6) if 0<i<n else y for i in range(n+1)]
    ax.plot(xs,ys,color=c,lw=7,solid_joinstyle="miter")
y=32; xD9,x1,x2,xA3,x3,x4,xD8=8,13,40,46,52,82,89
ax.plot([xD9,x1],[y,y],color=INK,lw=5); res(x1,x2,y,OR); ax.plot([x2,x3],[y,y],color=INK,lw=5); res(x3,x4,y,BR); ax.plot([x4,xD8],[y,y],color=INK,lw=5)
ax.text(xD9-1,y,"D9",ha="right",va="center",fontsize=30,fontweight="bold",color=INK); ax.text(xD8+1,y,"D8",ha="left",va="center",fontsize=30,fontweight="bold",color=INK)
for x,t in ((10.5,"A2"),(xA3,"A3")): ax.plot(x,y,"o",color=BLUE,ms=18); ax.text(x,y+5,t,ha="center",fontsize=26,fontweight="bold",color=BLUE)
ax.text((x1+x2)/2,y+5,"RQ 330 Ω",ha="center",fontsize=26,fontweight="bold",color=OR); ax.text((x3+x4)/2,y+5,"페이스트 Z",ha="center",fontsize=26,fontweight="bold",color=BR)
ax.add_patch(FancyArrowPatch((x1+2,y-6),(x4-2,y-6),arrowstyle="<|-|>",mutation_scale=34,color=MUTE,lw=3.5))
ax.text((x1+x4)/2,y-10.5,"전류 방향을 0.5 ms마다 바꿈 (정방향 ⇄ 역방향)",ha="center",va="center",fontsize=21,color=MUTE)
for (xa,xb,c,n1,v) in ((x1,x2,OR,"RQ 전압","4.225 V"),(x3,x4,BR,"페이스트 전압","0.359 V")):
    yb=y-15.5; ax.plot([xa,xa,xb,xb],[yb+1.5,yb,yb,yb+1.5],color=c,lw=3.5)
    ax.text((xa+xb)/2,yb-4.6,f"{n1}  {v}",ha="center",va="center",fontsize=28,fontweight="bold",color=c)
ax.text(48,3,"정방향·역방향 값이 같음",ha="center",va="center",fontsize=20,color=MUTE)
fig.savefig("/tmp/claude-0/-home-user-BLACKPINK/928963c5-1dd3-543a-8e3b-f8431b520805/scratchpad/fig/method3.png",facecolor=BG)
