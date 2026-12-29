from _style import *
d=read('01');f=fig(2.98)
title(f,.008,'Minimum budget by allocation rule','A',.937)
title(f,.545,'Allocation across microgrids','B',.937)
a=f.add_axes([.123,.195,.376,.55]);b=f.add_axes([.567,.195,.4,.55])
for ax,top in [(a,9.9),(b,5)]:
 ax.set(xlim=(0,top),ylim=(2.5,-.5),xlabel='Critical energy allowance (kWh)');ax.set_yticks([]);ax.tick_params(axis='y',length=0);ax.spines['left'].set_visible(False);grid(ax,'x')
 for j in [.5,1.5]:ax.axhline(j,color=LT,lw=.55)
a.set_yticks(range(3),['Planning\n359 days','Replay\n302 days','2015\n68 days'])
a.axvline(2,c=SL,lw=.9,ls=(0,(3,2)))
for i,(k,col,marker) in enumerate([('A',BL,'o'),('C',TE,'s'),('D',OR,'D')]):
 y=np.arange(3)+.258*(i-1);a.hlines(y,0,d[k],lw=1.25,color=col);a.scatter(d[k],y,s=19,marker=marker,color=col,zorder=4)
 for x,v in zip(d[k],y):a.text(x+.23,v,f'{x:.3f}',c=col,va='center',fontsize=7.7)
legend(f,[item('Pooled = daily',BL,'o',''),item('Common',TE,'s',''),item('Prescribed',OR,'D','')],.81,.26)
bot=np.zeros(3);cs=[NAV,TE,'#E6AE55']
for j,c in enumerate(cs):
 x=d['MG'+str(j+1)].values;b.barh(range(3),x,left=bot,color=c,height=.49,edgecolor=WH,lw=.6)
 for i,u in enumerate(x):
  if u>.4:b.text(bot[i]+u/2,i,f'{u:.2f}',ha='center',va='center',weight='bold',color=WH if j<2 else NAV)
  elif u>.001:b.annotate('0.30',(u/2,i-.13),(.66,i-.32),ha='center',va='center',fontsize=7.8,arrowprops=dict(arrowstyle='-',color=NAV,lw=.7))
 bot+=x
legend(f,[pat.Patch(fc=c,label='MG '+str(i+1)) for i,c in enumerate(cs)],.81,.765)
save(f,'01')
