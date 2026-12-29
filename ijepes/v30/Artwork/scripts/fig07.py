from _style import *
d=read('07')
f=fig(3.12)
for j,(k,policy,c) in enumerate([('P','Pooled investment',BL),('G','Priority-based investment',TE)]):
 title(f,.008+.5*j,policy,'AB'[j])
 a=f.add_axes([.092+.503*j,.19,.386,.585])
 a.axhspan(1,2.6,fc='#F9EEE6');a.axhline(1,c=OR,lw=.8)
 for mode,ls,cl in [('ac','--',SL),('acMapped','-',c)]:
  q=d[(d.plan==k)&(d['mode']==mode)].sort_values('hours')
  a.plot(q.hours,q.grade,ls=ls,color=cl,lw=1.65 if ls=='-' else 1.3)
  if mode=='acMapped':
   r=q[q.grade>1.000005].iloc[0]
   a.scatter(r.hours,r.grade,s=26,c=c,ec=WH,lw=.7,zorder=5)
   a.annotate(f'{r.hours} h',(r.hours,r.grade),xytext=(r.hours-14,1.57),c=c,weight='bold',arrowprops=dict(arrowstyle='-',color=c,lw=.8))
 a.set(xticks=[1,10,20,30,40,50,60,66],xlim=(1,66),yticks=[0,.5,1,1.5,2,2.5],ylim=(-.025,2.6),xlabel='Outage duration (h)',ylabel='Peak zonal ratio')
 a.set_yticklabels(['0','0.5','1.0','1.5','2.0','2.5']);grid(a)
 a.legend(handles=[Line2D([],[],label='Initial dispatch',color=SL,ls='--'),Line2D([],[],color=c,label='With reserve')],loc='center',bbox_to_anchor=(.5,1.127),ncol=2,fontsize=7.9,handlelength=1.8)
save(f,'07')
