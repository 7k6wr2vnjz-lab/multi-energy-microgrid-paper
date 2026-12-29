from _style import *
d=read('05');e=read('05b').groupby('tie').sum(numeric_only=True)
f=fig(2.99);title(f,.008,'Three winter days, varying severity','A',.93);title(f,.519,'All 1,024 days, six-hour outage','B',.93)
a=f.add_axes([.09,.193,.375,.535]);b=f.add_axes([.592,.193,.389,.535])
c=[BL,OR,TE,VI];m=['o','s','D','^'];labels=['POOL','Matched','GRAD','Uniform expansion']
ties=sorted(set(d.tie));x=np.arange(len(ties));assert (d.groupby('tie').size()==540).all()
for i,k in enumerate('PMG'):
 r=d[(d.plan==k)&(d.status=='pass')].groupby('tie').size().reindex(ties)
 a.plot(x,r,ls=['-','--','-'][i],marker=m[i],ms=[4.7,6.2,3.85][i],color=c[i],mfc=WH if i==1 else c[i],mew=1.12,lw=1.45)
a.set_xticks(x,[f'{u:g}' for u in ties]);a.set(xlim=(-.23,5.25),ylim=(36,85),yticks=[40,50,60,70,80],ylabel='Cases meeting all limits (of 180)')
for i,k in enumerate('PMGU'):
 y=e[k].to_numpy()
 b.bar(np.arange(4)+(i-1.5)*.206,y,.186,color=c[i])
 for j,v in enumerate(y):b.text(j+(i-1.5)*.206,v+1.05,str(v),fontsize=7.7,ha='center',va='bottom',color=c[i],weight='bold' if v>=10 else 'normal')
b.set_xticks(np.arange(4),[f'{v:g}' for v in e.index]);b.set(ylim=(0,50),yticks=[0,10,20,30,40,50],ylabel='Days above a local limit',xlim=(-.51,3.51))
for ax in [a,b]:grid(ax);ax.set_xlabel('Surviving capacity per tie (kW)')
legend(f,[item(t,u,v,['-','--','-',''][i],WH if i==1 else u) if i<3 else pat.Patch(fc=u,label=t) for i,(t,u,v) in enumerate(zip(labels,c,m))],.813)
save(f,'05')
