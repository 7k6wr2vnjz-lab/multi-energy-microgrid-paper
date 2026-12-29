from _style import *
d=read('01').iloc[0];e=read('04');q=read('07');q=q[(q['mode']=='acMapped')&(q.grade>1.000005)]
f=fig(2.85)
f.text(.02,.92,'Local service limits in networked electricity–heat microgrids',fontsize=12,weight='bold',color=NAV)
f.text(.02,.81,'Three microgrids   /   359 days',fontsize=9,weight='bold',color=TE)
f.text(.54,.81,'Eight zones   /   winter outage',fontsize=9,weight='bold',color=TE)
for i,(s,labels,v,units,lim) in enumerate([('Minimum loss allowance',['Flexible daily','Fixed shares¹','Priority shares'],[d.B,d.C,d.D],'kWh',8.8),('First local breach with reserve',['Pooled','Priority-based'],[q[q.plan==k].hours.min() for k in 'PG'],'h',54)]):
 x=[.02,.54][i];f.text(x,.71,s,fontsize=9)
 a=f.add_axes([x+.128,.26,.305,.39])
 a.set(xlim=(0,lim),ylim=(-.5,len(v)-.5));a.invert_yaxis();a.spines[:].set_visible(False);a.set_xticks([]);a.set_yticks(np.arange(len(v)),labels);a.tick_params(length=0)
 for j,z in enumerate(v):
  a.barh(j,z,.61,color=([BL,GD,TE] if i==0 else [BL,TE])[j])
  a.text(z+.02*lim,j,(f'{z:.2f}' if i==0 else str(z))+' '+units,ha='left',va='center',fontsize=8,weight='bold')
f.text(.02,.145,'¹ Best fixed allocation at pooled capacity.',fontsize=8.2,color=SL)
f.text(.54,.145,'Type 3 outage starting at hour 3.',fontsize=8.2,color=SL)
f.text(.02,.042,'At equal cost, aggregate planning missed local limits on three days. Zonal planning covered all 359.',fontsize=8.2,weight='bold')
save(f,'GA')
