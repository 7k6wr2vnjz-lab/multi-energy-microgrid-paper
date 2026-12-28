from _style import *
d=read('S05ab');r=read('S05c');f,a,b,c=three(['Annual cost','CHP reallocation','Highest loss ratios'])
a.bar([0,1],d.cost/1e6,fc=BL,width=.63);a.patches[1].set_color(cols[2])
a.set(ylim=(0,3.8),xticks=[0,1],xticklabels=['POOL','PROP'],ylabel='Million USD/year');grid(a)
a.text(.5,3.34,f'Δ = USD {d.cost.diff().iloc[-1]:.2f}',ha='center',fontsize=8.1,weight='bold')
for i,x in enumerate(d.cost/1e6):a.text(i,x+.065,f'{x:.6f}',ha='center',fontsize=7.45)
x=d.iloc[1,2:].values-d.iloc[0,2:].values
b.bar(range(1,9),x,color=[TE if v>0 else OR for v in x]);b.axhline(0,c=SL,lw=.7);grid(b);b.set(xticks=range(1,9),xlabel='Zone',ylabel='Input change (kW)')
for p,col,name,m in [('pooled_only',BL,'POOL','o'),('member_level',cols[2],'PROP','s')]:
 z=np.sort(r.loc[r.portfolio==p,'rho']);assert len(z)==100
 c.step(range(90,101),z[-11:],where='post',c=col,lw=1.4,marker=m,ms=3.4,mfc=WH,label=name)
c.set(xlim=(89.5,100.5),ylim=(0,1.35),xticks=[90,95,100],xlabel='Ranked event',ylabel='Worst-zone ratio');grid(c);c.axhline(1,c=SL,ls=':',lw=.9);c.legend(loc='upper left',fontsize=7.7)
save(f,'S05')
