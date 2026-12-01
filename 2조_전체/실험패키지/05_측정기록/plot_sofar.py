import csv, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
plt.rcParams['font.family']='Noto Sans CJK JP'
INK='#191919'; INK2='#666666'; GRID='#e6e6e6'; S1='#257de0'; SURF='#ffffff'
rows={r['시료']:r for r in csv.DictReader(open('측정값.csv',encoding='utf-8'))}
fig,(a1,a2)=plt.subplots(1,2,figsize=(11,4.6),dpi=200,gridspec_kw={'width_ratios':[1,1.35]})
fig.patch.set_facecolor(SURF)
for ax in (a1,a2):
    ax.set_facecolor(SURF); ax.grid(True,which='major',color=GRID,lw=0.8); ax.set_axisbelow(True)
    for sp in ('top','right'): ax.spines[sp].set_visible(False)
    for sp in ('left','bottom'): ax.spines[sp].set_color('#bdbdbd')
    ax.tick_params(colors=INK2,labelsize=9)
# 왼쪽: 보정 저항 (표시값 대 측정값)
nom=[100,1000]; meas=[float(rows['CAL-100']['Z_측정_Ohm']),float(rows['CAL-1000']['Z_측정_Ohm'])]
a1.plot([60,1600],[60,1600],ls='--',lw=1.2,color='#9e9e9e',zorder=1); a1.text(260,330,'측정 = 표시값',color=INK2,fontsize=8.5,rotation=38)
a1.scatter(nom,meas,s=70,color=S1,edgecolor=SURF,linewidth=2,zorder=3)
for n,m in zip(nom,meas): a1.annotate(f'{m:.1f} Ω ({100*(m/n-1):+.1f}%)',(n,m),xytext=(10,-14),textcoords='offset points',fontsize=9,color=INK)
a1.set_xscale('log'); a1.set_yscale('log'); a1.set_xlim(60,1700); a1.set_ylim(60,1700)
a1.set_xlabel('저항 표시값 [Ω]',color=INK2,fontsize=9.5); a1.set_ylabel('측정 Z [Ω]',color=INK2,fontsize=9.5)
a1.set_title('① 보정 저항: 회로가 맞게 재는가',loc='left',fontsize=11,color=INK,fontweight='bold')
# 오른쪽: 용액
xs=[0,2]; zs=[float(rows['WATER']['Z_측정_Ohm']),float(rows['SALT-2']['Z_측정_Ohm'])]
a2.axhspan(60,120,color=S1,alpha=0.07,lw=0); a2.text(-0.4,68,'시멘트 페이스트 예상 범위 60~120 Ω (추정)',fontsize=8.5,color=INK2,ha='left',va='center')
a2.plot([2,4,8],[zs[1],160,80],ls=':',lw=1.5,color=S1,alpha=0.6,zorder=2)
a2.plot(xs,zs,lw=2,color=S1,zorder=2)
a2.scatter(xs,zs,s=70,color=S1,edgecolor=SURF,linewidth=2,zorder=3,label='측정')
a2.scatter([4,8],[160,80],s=70,facecolor=SURF,edgecolor=S1,linewidth=2,zorder=3,label='예상 (추정, 아직 안 잼)')
a2.annotate(f'물 {zs[0]:.0f} Ω',(0,zs[0]),xytext=(10,0),textcoords='offset points',va='center',fontsize=9,color=INK)
a2.annotate(f'2 g/L {zs[1]:.1f} Ω',(2,zs[1]),xytext=(10,6),textcoords='offset points',fontsize=9,color=INK)
a2.set_yscale('log'); a2.set_ylim(50,4000); a2.set_xlim(-0.6,8.8); a2.set_xticks([0,2,4,8]); a2.set_xticklabels(['물','2','4','8'])
a2.set_xlabel('소금 농도 [g/L]',color=INK2,fontsize=9.5); a2.set_ylabel('측정 Z [Ω] (로그 눈금)',color=INK2,fontsize=9.5)
a2.set_title('② 와셔 용기: 진할수록 Z가 내려가는가',loc='left',fontsize=11,color=INK,fontweight='bold')
leg=a2.legend(frameon=False,fontsize=8.5,loc='upper right'); [t.set_color(INK) for t in leg.get_texts()]
from matplotlib.ticker import FixedLocator, FixedFormatter, NullLocator
for ax,t in ((a1,[100,300,1000]),):
    for axis in (ax.xaxis,ax.yaxis): axis.set_major_locator(FixedLocator(t)); axis.set_major_formatter(FixedFormatter([str(v) for v in t])); axis.set_minor_locator(NullLocator())
a2.yaxis.set_major_locator(FixedLocator([100,300,1000,3000])); a2.yaxis.set_major_formatter(FixedFormatter(['100','300','1000','3000'])); a2.yaxis.set_minor_locator(NullLocator())
fig.text(0.01,0.01,'사각파(q) 측정, 2026-12-01. 빈 용기 = "전극 열림"(정상, 값 없음). 반복 3회 흔들림: 저항 ±0.03 Ω, 물 ±0.2 Ω, 소금물 2 g/L는 315.0→312.8로 조금씩 감소.',fontsize=8,color=INK2)
fig.tight_layout(rect=(0,0.04,1,1)); fig.savefig('측정그래프_1차.png',facecolor=SURF); print('ok')
