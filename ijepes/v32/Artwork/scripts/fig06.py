"""Event 19: signed changes in input ratings and critical ENS, plus zone 4 dispatch."""
from _style import *
d=read('06')
f=fig(3.32)
for x,lab,letter in [(.002,'CHP input (kW)','A'),(.287,'Critical ENS (kWh)','B'),(.627,'Zone 4 during event 19','C')]:
 title(f,x,lab,letter,.94)
a=f.add_axes([.049,.181,.221,.615])
b=f.add_axes([.317,.181,.236,.615])
t=f.add_axes([.649,.181,.336,.615])
zones=np.arange(1,9)
cap=d.groupby(['zone','policy']).CHP_kW.mean().unstack()
ens=d.groupby(['zone','policy']).ENS_kWh.sum().unstack()
assert abs((ens.GRAD-ens.POOL).sum()+2.51184454)<1e-5
for ax,delta,lims,ts in [(a,cap.GRAD-cap.POOL,(-174,243),[-100,0,100,200]),(b,ens.GRAD-ens.POOL,(-285,451),[-200,0,200,400])]:
 ax.axhspan(3.55,4.45,color=PALE,zorder=0)
 ax.axvline(0,c=SL,lw=.68)
 for i,w in delta.items():
  side=-1 if w<-.005 else 1
  col=(BL if ax==a else TE) if w<-.005 else (BL if ax==a else OR)
  ax.barh(i,w,height=.50,color=col,linewidth=0)
  ax.text(w+side*(lims[1]-lims[0])*.021,i,f'{w:+.1f}'.replace('-','−') if abs(w)>.005 else '0',ha='left' if side==1 else 'right',va='center',fontsize=7.25,color=col,fontweight='bold' if i==4 else 'normal')
 ax.set(xlim=lims,ylim=(8.65,.35),xticks=ts,xlabel='GRAD − POOL')
 ax.set_yticks(zones,[f'Z{i}' for i in zones])
 ax.get_yticklabels()[3].set_weight('bold')
 ax.spines['left'].set_visible(False);ax.tick_params(axis='y',length=0,pad=2,labelsize=7.6);ax.tick_params(axis='x',labelsize=7.3)
 grid(ax,'x')
f.text(.158,.848,'Fuel input rating',ha='center',color=SL,fontsize=7.75)
f.text(.432,.848,'Net change  −2.51 kWh',ha='center',color=SL,fontsize=7.75)
t.axvspan(24,60,color='#E8EFF3')
t.axhline(98.16690179,c=SL,lw=.95,ls=':')
t.text(2.6,110,'98.17 kWh',color=SL,fontsize=7.1)
t.text(42,334,'Islanded',ha='center',color=SL,fontsize=7.4)
for i,k in enumerate(P):
 q=d[(d.zone==4)&(d.policy==k)].sort_values('end_hour');assert len(q)==72
 t.step([0,*q.end_hour],[0,*q.ENS_kWh.cumsum()],where='post',c=cols[i],lw=1.35,ls=['-','--','-.',(0,(4,1,1,1,1,1))][i],label=k)
 t.scatter(72,q.ENS_kWh.sum(),s=13,c=cols[i],marker=marks[i],clip_on=False,zorder=5)
t.set(xlim=(0,72),ylim=(0,360),xticks=range(0,73,12),yticks=range(0,351,70),xlabel='Elapsed time (h)',ylabel='Cumulative critical ENS (kWh)')
t.tick_params(labelsize=7.45);t.yaxis.label.set_fontsize(8);t.yaxis.labelpad=2;grid(t)
t.legend(handles=[item(p,c,m) for p,c,m in zip(P,cols,marks)],loc='center',bbox_to_anchor=(.48,1.104),ncol=4,fontsize=7.1,markerscale=.74,handlelength=.83,columnspacing=.62,handletextpad=.23)
save(f,'06')
