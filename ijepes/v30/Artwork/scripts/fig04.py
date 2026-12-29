from _style import *
d=read('04')
f=fig(3.12);title(f,.006,'Local violations under a common test','A');title(f,.52,'Battery siting at the same cost','B')
a=f.add_axes([.103,.25,.342,.51]);b=f.add_axes([.595,.25,.365,.51])
styles=[('POOL',BL,'o'),('Matched',OR,'^'),('GRAD',TE,'s')]
for i,(k,c,m) in enumerate(styles):
 q=d[d.plan==k];x=np.arange(3)+.226*(i-1)
 v=q[['Planning','Replay','2017']].values[0];a.bar(x,v,width=.217,color=c)
 for xx,u in zip(x,v):a.text(xx,u+.42,str(int(u)),ha='center',color=c,weight='bold',fontsize=8)
 if i==0:continue
 y=np.arange(3)+.16*(2*i-3);v=q[['MG1','MG2','MG3']].values[0]
 b.bar(y,v,.3,color=c)
 for xx,u in zip(y,v):b.text(xx,u+.055,f'{u:.2f}',ha='center',c=c,weight='bold',fontsize=8)
a.set(ylim=(0,20),yticks=[0,5,10,15,20],ylabel='Days above the limit');a.set_xticks(range(3),['Planning\n359 days','Replay\n302 days','2017\n363 days'])
b.set(ylim=(0,2.2),yticks=np.arange(0,2.1,.5),ylabel='Battery capacity (kWh)');b.set_xticks(range(3),['MG 1','MG 2','MG 3'])
grid(a);grid(b)
legend(f,[pat.Patch(fc=c,label=k) for k,c,m in styles],.836,.265)
b.text(.5,1.15,'Objective per plan   300.4209 CU',ha='center',va='center',transform=b.transAxes,color=SL)
save(f,'04')
