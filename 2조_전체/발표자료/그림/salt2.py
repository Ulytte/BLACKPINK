exec(open('figs.py').read().split('# 1) W/C')[0])
plt.rcParams['font.family']='Noto Sans CJK KR'
f,a=base(16,6.6)
lab=['진함','½ 농도','¼ 농도']; v=[19.87,31.33,50.66]
a.bar(lab,v,width=0.5,color=BLUE)
for i,x in enumerate(v): a.text(i,x+1.6,f'{x:.1f} Ω',ha='center',fontsize=30,color=INK,fontweight='bold')
a.set_ylim(0,60); a.set_yticks([]); a.spines['left'].set_visible(False)
a.tick_params(labelsize=24)
a.set_xlabel('소금물 농도  (묽어질수록 →)',fontsize=26,color=MUTE,labelpad=12)
f.tight_layout(); f.savefig('salt2.png',facecolor=BG)
