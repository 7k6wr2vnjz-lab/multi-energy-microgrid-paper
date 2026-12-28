from _style import *
data=read('01').iloc[0];d=read('08');r=read('GA');r=r[r.set=='All']
assert len(r)==900 and (r.P==r.G).all()
f=fig(3.2);a=f.add_axes([.24,.253,.23,.482]);b=f.add_axes([.604,.253,.366,.482])
f.text(.018,.935,'Zonal risk limits for critical loads in networked microgrids',weight='bold',color=NAV,fontsize=13)
title(f,.018,'Fixed assets across 359 days','A',.827);title(f,.539,'9 January outage at 03:00','B',.827)
for i,(k,c) in enumerate([('A',BL),('B',BL),('C',TE),('D',OR)]):
 a.barh(i,data[k],height=.59,color=c);a.text(data[k]+.14,i,f'{data[k]:.3f}',va='center',weight='bold',fontsize=8)
a.set(xlim=(0,8.4),ylim=(3.6,-.6),xticks=[0,2,4,6,8],xlabel='Required budget (kWh)');a.set_yticks(range(4),['Pooled','Daily allocation','Common allocation','Prescribed shares'],fontsize=8.5);a.spines['left'].set_visible(False);a.tick_params(axis='y',length=0);grid(a,'x')
b.axvspan(38.5,52.5,color='#FBE8D9');b.axhline(1,c=SL,ls=':',lw=1)
for i,(k,c,ls) in enumerate([('GRAD',OR,'-'),('POOL',BL,'--')]):
 q=d[(d.investment=='POOL')&(d.rule==k)&(d.hours<=56)]
 b.plot(q.hours,q.ratio,c=c,lw=1.6,ls=ls)
 x=[39,53][i];v=q.loc[q.hours==x,'ratio'].item();b.scatter(x,v,s=19,c=c,zorder=5)
 b.text([39,54.7][i],[1.48,.5][i],['Local: 39 h','Total: 53 h'][i],c=c,weight='bold',ha='left' if i==0 else 'right')
b.set(xlim=(36,56),ylim=(0,1.7),yticks=[0,.5,1,1.5],xticks=[36,39,44,48,53,56],xlabel='Interruption duration (h)',ylabel='Minimum loss ratio')
f.text(.5,.044,f'Both investments met the graded limits in the same {(r.P=="pass").sum()} of {len(r)} additional feeder tests.',fontsize=9.3,ha='center',weight='bold',color=TE)
save(f,'GA')
