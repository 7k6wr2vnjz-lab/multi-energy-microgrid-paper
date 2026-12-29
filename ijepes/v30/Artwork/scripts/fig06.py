from _style import *
d=read('06');f=fig(3.16);a=f.add_axes([.09,.18,.325,.66]);b=f.add_axes([.539,.18,.438,.66])
title(f,.008,'CHP reallocation by zone','A');title(f,.458,'Critical load lost in zone 4','B')
r=d.pivot_table(index='zone',columns='policy',values='CHP_kW');v=r.GRAD-r.POOL
y=np.arange(8);a.axvline(0,c=SL,lw=.75)
for i,x in enumerate(v):
 c=TE if x>=0 else OR
 a.barh(i,x,height=.57,color=c)
 a.text(x+(1 if abs(x)<.005 else np.sign(x))*3.5,i,f'{x:+.2f}' if abs(x)>.0049 else '0',ha='left' if x>=0 else 'right',va='center',fontsize=7.5,color=c)
a.set(xlim=(-131,202),ylim=(7.6,-.6),xticks=[-100,-50,0,50,100,150],xlabel='GRAD − POOL (kW of fuel input)')
a.set_yticks(y,[f'Z{i+1}'for i in y]);a.spines['left'].set_visible(False);a.tick_params(axis='y',length=0);grid(a,'x')
b.axvspan(24,60,color='#E8EFF3');b.axhline(98.16690179,c=SL,lw=.95,ls=':')
b.text(12,110,'98.17 kWh',color=SL,fontsize=7.8);b.text(42,331,'Islanded operation',ha='center',color=SL,fontsize=8)
for i,k in enumerate(P):
 q=d[(d.zone==4)&(d.policy==k)].sort_values('end_hour');assert len(q)==72
 b.step([0,*q.end_hour],[0,*q.ENS_kWh.cumsum()],where='post',c=cols[i],lw=1.5,ls=['-','--','-.',(0,(4,1,1,1,1,1))][i],label=k)
 b.scatter(72,q.ENS_kWh.sum(),s=17,c=cols[i],marker=marks[i],clip_on=False,zorder=5)
b.set(xlim=(0,72),ylim=(0,360),xticks=range(0,73,12),yticks=range(0,351,70),xlabel='Elapsed time (h)',ylabel='Cumulative critical ENS (kWh)');grid(b)
legend(f,[item(p,c,m) for p,c,m in zip(P,cols,marks)],.872,.737)
save(f,'06')
