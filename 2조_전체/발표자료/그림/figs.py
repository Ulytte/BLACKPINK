import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import Rectangle, FancyBboxPatch, Circle
plt.rcParams['font.family']='Noto Sans CJK JP'
NAVY='#14213D'; BLUE='#1D4E89'; OR='#D9622B'; INK='#1A1F2B'; MUTE='#7A808C'; RULE='#D5D8DE'; BG='#FAFAF8'; LB='#DCE7F5'
def base(w,h):
    f,a=plt.subplots(figsize=(w,h),dpi=150); f.patch.set_facecolor(BG); a.set_facecolor(BG)
    for s in ('top','right'): a.spines[s].set_visible(False)
    for s in ('left','bottom'): a.spines[s].set_color('#9AA0AA')
    a.tick_params(colors=INK,labelsize=22,length=0,pad=10); return f,a
# 1) W/C 그래프
f,a=base(10.6,5.4)
xs=[0.4,0.5,0.5,0.6]; ys=[26.99,28.03,28.55,30.26]
a.plot([0.4,0.6],[26.99+(-0.0)*0,30.26],ls='--',lw=2,color='#AEB4BE',zorder=1)
a.scatter(xs,ys,s=320,color=BLUE,edgecolor=BG,linewidth=3,zorder=3)
a.annotate('26.99',(0.4,26.99),xytext=(22,-8),textcoords='offset points',fontsize=24,color=INK,fontweight='bold')
a.annotate('30.26',(0.6,30.26),xytext=(-110,6),textcoords='offset points',fontsize=24,color=INK,fontweight='bold')
a.annotate('28.03 / 28.55',(0.5,28.29),xytext=(24,-10),textcoords='offset points',fontsize=24,color=INK,fontweight='bold')
a.set_xlim(0.36,0.64); a.set_ylim(26.3,30.9); a.set_xticks([0.4,0.5,0.6]); a.set_yticks([27,28,29,30])
a.set_xlabel('W/C  (물 ÷ 시멘트)',fontsize=24,color=MUTE,labelpad=12); a.set_ylabel('Z [Ω]',fontsize=24,color=MUTE,labelpad=12)
a.grid(axis='y',color='#E4E6EA',lw=1); a.set_axisbelow(True)
f.tight_layout(); f.savefig('wc.png',facecolor=BG)
# 2) 판정 수직선
f,a=plt.subplots(figsize=(15,3.6),dpi=150); f.patch.set_facecolor(BG); a.set_facecolor(BG)
a.axis('off'); a.set_xlim(26.3,30.8); a.set_ylim(-1.6,1.9)
a.add_patch(Rectangle((27.10,-0.45),1.86,0.9,color=LB,lw=0))
a.plot([26.4,30.7],[0,0],color='#9AA0AA',lw=2)
a.text(28.03,1.45,'정상 범위  27.10 ~ 28.96 Ω',ha='center',fontsize=26,color=BLUE,fontweight='bold')
for x,lab,c in [(26.99,'0.40',OR),(28.03,'0.50 ①\n기준',NAVY),(28.55,'0.50 ②',BLUE),(30.26,'0.60',OR)]:
    a.scatter([x],[0],s=520,color=c,edgecolor=BG,linewidth=3,zorder=3)
    a.text(x,-0.85,lab,ha='center',va='top',fontsize=24,color=c,fontweight='bold')
    a.text(x,0.55,f'{x:.2f}',ha='center',va='bottom',fontsize=22,color=INK)
f.tight_layout(pad=0.2); f.savefig('judge.png',facecolor=BG)
# 3) 소금물 막대
f,a=base(8.4,5.4)
lab=['진함\n(1)','½','¼']; v=[19.87,31.33,50.66]
b=a.bar(lab,v,width=0.55,color=[BLUE,BLUE,BLUE])
for i,x in enumerate(v): a.text(i,x+1.5,f'{x:.1f} Ω',ha='center',fontsize=26,color=INK,fontweight='bold')
a.set_ylim(0,60); a.set_yticks([]); a.spines['left'].set_visible(False)
a.set_xlabel('소금물 농도',fontsize=24,color=MUTE,labelpad=12)
f.tight_layout(); f.savefig('salt.png',facecolor=BG)
# 4) 극성 반전 파형
f,a=plt.subplots(figsize=(13,5.2),dpi=150); f.patch.set_facecolor(BG); a.set_facecolor(BG); a.axis('off')
t=np.array([0,0,1,1,2,2,3,3,4]); 
def sq(y0,inv,c,name):
    xs=[0];ys=[]
    lv=[1,0,1,0] if not inv else [0,1,0,1]
    X=[];Y=[]
    for i,l in enumerate(lv): X+= [i,i+1]; Y+=[y0+l*1.2,y0+l*1.2]
    a.plot(X,Y,color=c,lw=5,drawstyle='default'); 
    for i in range(1,4): a.plot([i,i],[y0,y0+1.2],color=c,lw=5)
    a.text(-0.12,y0+0.6,name,ha='right',va='center',fontsize=28,color=c,fontweight='bold')
sq(2.2,False,BLUE,'D9'); sq(0.2,True,OR,'D8')
for i in range(4):
    a.plot([i+0.3,i+0.3],[-0.4,3.7],color=NAVY,lw=2,ls=(0,(4,4)))
    a.scatter([i+0.3],[3.75],s=260,color=NAVY,marker='v',zorder=3)
a.text(0.3,4.25,'150 µs 뒤 읽기',ha='left',fontsize=24,color=NAVY,fontweight='bold')
a.annotate('',xy=(1,-0.75),xytext=(0,-0.75),arrowprops=dict(arrowstyle='<->',color=MUTE,lw=2))
a.text(0.5,-1.25,'0.5 ms',ha='center',fontsize=22,color=MUTE)
a.set_xlim(-0.9,4.1); a.set_ylim(-1.6,4.7)
f.tight_layout(pad=0.2); f.savefig('wave.png',facecolor=BG)
# 5) 원리: 이온 희석
rng=np.random.default_rng(3)
f,axs=plt.subplots(1,2,figsize=(12,5.6),dpi=150); f.patch.set_facecolor(BG)
for ax,(n,h,title,z) in zip(axs,[(46,0.62,'물 적음  W/C 0.40','26.99 Ω'),(46,0.95,'물 많음  W/C 0.60','30.26 Ω')]):
    ax.set_facecolor(BG); ax.axis('off'); ax.set_xlim(0,1); ax.set_ylim(-0.32,1.15)
    ax.add_patch(Rectangle((0.08,0),0.84,h,color='#E3EAF3',lw=0))
    ax.plot([0.08,0.08,0.92,0.92],[1.0,0,0,1.0],color='#9AA0AA',lw=3)
    pts=rng.random((n,2)); 
    ax.scatter(0.12+pts[:,0]*0.76,0.03+pts[:,1]*(h-0.06),s=90,color=OR,zorder=3)
    ax.text(0.5,1.06,title,ha='center',fontsize=26,color=INK,fontweight='bold')
    ax.text(0.5,-0.2,f'Z = {z}',ha='center',fontsize=30,color=BLUE,fontweight='bold')
f.tight_layout(pad=0.4); f.savefig('ions.png',facecolor=BG)
print('ok')
