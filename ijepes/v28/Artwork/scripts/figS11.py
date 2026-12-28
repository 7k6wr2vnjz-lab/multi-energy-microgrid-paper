from _style import *
d=read('S11');f,a,b=two(['Risk under graded limits','Joint feasibility'],3.36)
for i,k in enumerate('PELG'):
 q=d[d.policy==k];a.plot(q.duration_h,q.minimax_ratio,c=cols[i],marker=marks[i],mfc=WH,label=P[i]);assert len(q)==4
 for j,s in enumerate(q.itertuples()):
  idx=0 if s.common_graded_feasible else (1 if s.pooled_feasible else 2)
  b.add_patch(pat.Rectangle((j-.5,i-.5),1,1,fc=[TE,'#F5C879',NAV][idx],ec=WH,lw=1.4))
  b.text(j,i,['Pass','Local','Total'][idx],ha='center',va='center',color=NAV if idx==1 else WH,fontsize=8.2)
a.set(ylim=(0,6.6),xticks=[36,48,60,66],xlabel='Interruption duration (h)',ylabel='Worst-zone ratio');a.axhline(1,c=SL,ls=':',lw=1);grid(a)
legend(f,[item(p,col,m,'-',WH)for p,col,m in zip(P,cols,marks)],.851,.269)
b.set(xlim=(-.5,3.5),ylim=(3.5,-.5),xticks=range(4),xticklabels=[36,48,60,66],yticks=range(4),yticklabels=P,xlabel='Interruption duration (h)');b.spines[:].set_visible(False);b.tick_params(length=0)
save(f,'S11')
