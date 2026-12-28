from _style import *
t=read('06a');t=t[t.additional_input_kw>1e-6].sort_values('date');s=read('06b');g=read('06c')
f=fig(3.18);a=f.add_axes([.090,.18,.195,.66]);b=f.add_axes([.377,.18,.269,.66]);u=f.add_axes([.74,.18,.244,.66])
for x,l,h in zip([.008,.302,.67],'ABC',['Local requirement','Effect of location','Fuel availability']):title(f,x,h,l)
y=np.arange(len(t));a.hlines(y,0,t.additional_input_kw,color=BL,lw=1.2);a.scatter(t.additional_input_kw,y,s=17,c=[OR if x>.48 else BL for x in t.additional_input_kw],zorder=3)
a.set_yticks(y,pd.to_datetime(t.date).dt.strftime('%d %b'));a.set(xlim=(0,.53),xticks=[0,.25,.50],ylim=(9.6,-.6),xlabel='CHP input added (kW)');grid(a,'x');a.tick_params(axis='y',length=0)
for site,c,m,lab in [(1,BL,'s','MG 1 or 3'),(2,TE,'o','MG 2')]:
 v=s[s.site.isin([0,site])].groupby('increment_kw').M_kwh.max()
 if site==1:assert np.allclose(v.values,s[s.site.isin([0,3])].groupby('increment_kw').M_kwh.max().values)
 else:v.loc[t.additional_input_kw.max()]=t.risk_at_common_size_kwh.max();v=v.sort_index()
 b.plot(v.index,v.values,color=c,marker=m,ms=4,clip_on=False,zorder=3,mec=WH,mew=.55)
b.axhline(2/3,color=OR,ls='--',lw=1);b.set(ylim=(0,1.63),xlim=(0,1.65),xticks=[0,.5,1,1.5],yticks=[0,.5,1,1.5],xlabel='CHP input added (kW)',ylabel='Peak CVaR (kWh)')
for x,y,s0,c in [(.8,1.41,'MG 1 or 3',BL),(1.11,.73,'Limit',OR),(1.10,.32,'MG 2',TE)]:b.text(x,y,s0,color=c,fontsize=8,weight='bold')
grid(b)
for off,c,k in [(-.185,BL,'rated'),(.185,OR,'derated')]:
 v=[sum(g[j+'_'+k]>2/3+1.e-6)for j in ['Net2','Y','G']];r=u.bar(np.arange(3)+off,v,width=.345,color=c);u.bar_label(r,padding=2,fontsize=8,color=c)
u.set_xticks(range(3),['Net\npeak','Full\nyear','Gas\n80%']);u.set(ylabel='Failure days',ylim=(0,221),yticks=[0,50,100,150,200]);grid(u)
legend(f,[pat.Patch(fc=BL,label='100%'),pat.Patch(fc=OR,label='80%')],.866,.86)
save(f,'06')
