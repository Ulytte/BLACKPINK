import csv, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, FixedFormatter, NullLocator
plt.rcParams['font.family']='Noto Sans CJK JP'
INK='#191919'; INK2='#666666'; GRID='#e6e6e6'; S1='#257de0'; SURF='#ffffff'
rows={r['시료']:r for r in csv.DictReader(open('측정값.csv',encoding='utf-8'))}
Z=lambda k: float(rows[k]['Z_측정_Ohm'])
fig,(a1,a2)=plt.subplots(1,2,figsize=(11,4.6),dpi=200,gridspec_kw={'width_ratios':[1,1.35]})
fig.patch.set_facecolor(SURF)
for ax in (a1,a2):
    ax.set_facecolor(SURF); ax.grid(True,which='major',color=GRID,lw=0.8); ax.set_axisbelow(True)
    for sp in ('top','right'): ax.spines[sp].set_visible(False)
    for sp in ('left','bottom'): ax.spines[sp].set_color('#bdbdbd')
    ax.tick_params(colors=INK2,labelsize=9)
nom=[100,1000]; meas=[Z('CAL-100'),Z('CAL-1000')]
a1.plot([60,1600],[60,1600],ls='--',lw=1.2,color='#9e9e9e',zorder=1); a1.text(260,330,'측정 = 표시값',color=INK2,fontsize=8.5,rotation=38)
a1.scatter(nom,meas,s=70,color=S1,edgecolor=SURF,linewidth=2,zorder=3)
for n,m in zip(nom,meas): a1.annotate(f'{m:.1f} Ω ({100*(m/n-1):+.1f}%)',(n,m),xytext=(10,-14),textcoords='offset points',fontsize=9,color=INK)
a1.set_xscale('log'); a1.set_yscale('log'); a1.set_xlim(60,1700); a1.set_ylim(60,1700)
a1.set_xlabel('저항 표시값 [Ω]',color=INK2,fontsize=9.5); a1.set_ylabel('측정 Z [Ω]',color=INK2,fontsize=9.5)
a1.set_title('① 보정 저항: 회로가 맞게 재는가',loc='left',fontsize=11,color=INK,fontweight='bold')
for axis in (a1.xaxis,a1.yaxis): axis.set_major_locator(FixedLocator([100,300,1000])); axis.set_major_formatter(FixedFormatter(['100','300','1000'])); axis.set_minor_locator(NullLocator())
c=[2.5,5,10]; zs=[Z('SALT-2.5'),Z('SALT-5'),Z('SALT-10')]; w=Z('WATER-200')
a2.axhline(w,color='#9e9e9e',lw=1.2,ls='--'); a2.text(2.1,w*0.82,f'정수만 {w:.0f} Ω',fontsize=9,color=INK2)
a2.plot(c,zs,lw=2,color=S1,zorder=2); a2.scatter(c,zs,s=70,color=S1,edgecolor=SURF,linewidth=2,zorder=3)
for x,z in zip(c,zs): a2.annotate(f'{z:.1f} Ω',(x,z),xytext=(8,8),textcoords='offset points',fontsize=9.5,color=INK)
a2.set_xscale('log'); a2.set_yscale('log'); a2.set_xlim(2,13); a2.set_ylim(12,2500)
a2.xaxis.set_major_locator(FixedLocator(c)); a2.xaxis.set_major_formatter(FixedFormatter(['2.5','5','10'])); a2.xaxis.set_minor_locator(NullLocator())
a2.yaxis.set_major_locator(FixedLocator([20,50,100,300,1000])); a2.yaxis.set_major_formatter(FixedFormatter(['20','50','100','300','1000'])); a2.yaxis.set_minor_locator(NullLocator())
a2.set_xlabel('소금 농도 [g/L] (로그 눈금)',color=INK2,fontsize=9.5); a2.set_ylabel('측정 Z [Ω] (로그 눈금)',color=INK2,fontsize=9.5)
a2.set_title('② 소금물: 진할수록 Z가 내려가는가',loc='left',fontsize=11,color=INK,fontweight='bold')
fig.text(0.01,0.01,'사각파(q) 측정. ① 2026-12-01 ② 2026-12-03, 정수 200 g에 소금 2 g → 반씩 묽힘. 각 3회, 흔들림 ±0.03 Ω 이하(소금물).',fontsize=8,color=INK2)
fig.tight_layout(rect=(0,0.04,1,1)); fig.savefig('측정그래프_2차.png',facecolor=SURF); print('ok')
