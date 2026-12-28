from _style import *
d=read('09a');r=read('09bc');f=fig(3.02)
a=f.add_axes([.08,.188,.245,.617]);b=f.add_axes([.432,.188,.2,.617]);c=f.add_axes([.735,.188,.239,.617])
for x,t,m in zip([.008,.361,.68],['October plan','Exact checks','Serial run time'],'ABC'):title(f,x,t,m)
miss=(d.member>2/3+1e-6)&(d['bound']<=2/3+1e-6);assert miss.sum()==1
a.scatter(d.member,d['bound'],s=14,ec=BL,fc=WH,lw=.85);a.plot([0,10],[0,10],ls='--',color=SL,lw=.82)
a.scatter(d.member[miss],d['bound'][miss],s=32,c=OR,zorder=4)
a.annotate('18 Dec',xy=(d.member[miss].iloc[0],d['bound'][miss].iloc[0]),xytext=(.58,5.6),arrowprops=dict(arrowstyle='->',color=OR,lw=.95),color=OR,weight='bold',fontsize=8)
a.set(xlim=(0,10.2),ylim=(0,10.2),yticks=[0,2,4,6,8,10],xticks=[0,2,4,6,8,10],xlabel='Exact risk (kWh)',ylabel='Lower bound (kWh)');grid(a)
q=r[r.case=='3_complete_358']
for i,k in enumerate(['ccg','ranked_ccg','analytic_ccg']):
 z=q[q.method==k].sort_values('wall_s');u=z.separator_calls.median();col=[SL,BL,TE][i]
 b.barh(2-i,u,color=col,height=.48);b.text(u+40,2-i,f'{u:,.0f}',va='center',fontsize=8,weight='bold')
 c.scatter(z.wall_s,[2-i+.14,2-i,2-i-.14],s=25,color=col,marker=marks[i],zorder=3)
 c.text(z.wall_s.median(),2-i+.27,f'{z.wall_s.median():.2f}',ha='center',va='bottom',color=col,fontsize=8,weight='bold')
for ax in [b,c]:
 ax.set_yticks([2,1,0],['Seq.','Rank','EB']);ax.set_ylim(-.48,2.66);grid(ax,'x');ax.tick_params(axis='y',length=0)
b.set(xlim=(0,1680),xticks=[0,500,1000,1500],xlabel='Dispatch checks')
c.set_xscale('log');c.set_xlim(3.1,164);c.set_xticks([5,10,30,100],['5','10','30','100']);c.minorticks_off();c.set_xlabel('Wall time (s, log scale)')
save(f,'09')
