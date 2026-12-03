import csv, math, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams['font.family']='Noto Sans CJK JP'
INK='#191919'; INK2='#666666'; GRID='#e6e6e6'; S1='#257de0'; SURF='#ffffff'; ACC='#d9541e'
rows={r['시료']:float(r['Z_측정_Ohm']) for r in csv.DictReader(open('측정값.csv',encoding='utf-8')) if r['시료'].startswith('WC')}
pts=[(0.40,rows['WC40-1']),(0.50,rows['WC50-1']),(0.50,rows['WC50-2']),(0.60,rows['WC60-1'])]
m50=(rows['WC50-1']+rows['WC50-2'])/2
sig=abs(rows['WC50-1']-rows['WC50-2'])/math.sqrt(2)
xs=[0.4,0.5,0.6]; ys=[rows['WC40-1'],m50,rows['WC60-1']]
xm=sum(xs)/3; ym=sum(ys)/3
slope=sum((x-xm)*(y-ym) for x,y in zip(xs,ys))/sum((x-xm)**2 for x in xs)
slope_hi=(rows['WC60-1']-m50)/0.1
print(f'mean50={m50:.3f} sigma={sig:.3f} 3sigma={3*sig:.3f} slope={slope:.2f} slope_hi={slope_hi:.2f} mdc={3*sig/slope:.3f} mdc_hi={3*sig/slope_hi:.3f} pct_per0.1={slope*0.1/m50*100:.1f}')
fig,ax=plt.subplots(figsize=(9,4.6),dpi=200); fig.patch.set_facecolor(SURF); ax.set_facecolor(SURF)
ax.grid(True,color=GRID,lw=0.8); ax.set_axisbelow(True)
for sp in ('top','right'): ax.spines[sp].set_visible(False)
for sp in ('left','bottom'): ax.spines[sp].set_color('#bdbdbd')
ax.tick_params(colors=INK2,labelsize=9.5)
ax.axvspan(0.5-0.057,0.5+0.057,color=S1,alpha=0.07,lw=0); ax.text(0.5,31.05,'정상 범위 0.44 ~ 0.56',ha='center',fontsize=9,color=INK2)
ax.plot(xs,[ym+slope*(x-xm) for x in xs],ls='--',lw=1.2,color='#9e9e9e')
ax.errorbar([0.5],[m50],yerr=[3*sig],fmt='none',ecolor=ACC,elinewidth=2,capsize=6,zorder=2)
ax.scatter([p[0] for p in pts],[p[1] for p in pts],s=70,color=S1,edgecolor=SURF,linewidth=2,zorder=3)
for x,y in [(0.40,rows['WC40-1']),(0.60,rows['WC60-1'])]: ax.annotate(f'{y:.2f} Ω',(x,y),xytext=(10,-4),textcoords='offset points',fontsize=9.5,color=INK)
ax.annotate(f'{rows["WC50-1"]:.2f} / {rows["WC50-2"]:.2f} Ω\n(독립 배합 2회)',(0.5,m50),xytext=(14,-30),textcoords='offset points',fontsize=9,color=INK)
ax.annotate(f'±3σ = ±{3*sig:.2f} Ω',(0.5,m50+3*sig),xytext=(-86,2),textcoords='offset points',fontsize=9,color=ACC)
ax.set_xlim(0.36,0.64); ax.set_ylim(25.5,31.5); ax.set_xticks([0.4,0.5,0.6])
ax.set_xlabel('W/C (물 ÷ 시멘트)',color=INK2,fontsize=10); ax.set_ylabel('측정 Z [Ω]',color=INK2,fontsize=10)
ax.set_title('시멘트 페이스트: 물이 많을수록 Z가 올라간다',loc='left',fontsize=12,color=INK,fontweight='bold')
fig.text(0.01,0.01,'사각파(q), 2026-12-03, 정수 120 g 고정, 만든 페이스트 전량을 붓고 섞은 직후 1회 측정. σ는 W/C 0.50 독립 배합 2회 차이로 추정. 같은 날 같은 정수기 물.',fontsize=8,color=INK2)
fig.tight_layout(rect=(0,0.04,1,1)); fig.savefig('측정그래프_WC.png',facecolor=SURF)
