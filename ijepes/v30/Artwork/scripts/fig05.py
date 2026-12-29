from _style import *
d=read('05');f=fig(3.14)
title(f,.006,'Effect of surviving ties','A');title(f,.544,'Fuel and critical demand','B')
a=f.add_axes([.09,.207,.39,.57]);b=f.add_axes([.654,.22,.319,.55])
x=np.arange(6);ds=d.assign(ok=d.status=='pass')
for k,c,m,ls in [('P',BL,'o','--'),('M',OR,'^',':'),('G',TE,'s','-')]:
 q=ds[ds.plan==k].groupby('tie').ok.sum()
 a.plot(x,q,lw=1.55,c=c,marker=m,ms=5 if k!='G' else 6,mfc='none' if k=='G' else c,ls=ls)
a.set_xticks(x,['0','0.25','0.5','1','2','4']);a.set(xlabel='Tie rating during outage (kW)',ylabel='Cases meeting all limits',ylim=(0,90),yticks=range(0,91,15));grid(a)
legend(f,[item('POOL',BL,'o','--'),item('Matched',OR,'^',':'),item('GRAD',TE,'s','-',WH)],.848,.267)
q=ds.pivot(index=['critical','fuel','date','tie','hours'],columns='plan',values='ok')
m=(q.G.astype(int)-q.M.astype(int)).groupby(['fuel','critical']).sum().unstack()
b.imshow(m.values,aspect='auto',cmap=LinearSegmentedColormap.from_list('g',['#F0F5F6','#00766D']),vmin=0,vmax=max(m.max()))
for i in range(4):
 for j in range(3):
  val=m.iloc[i,j];b.text(j,i,str(val) if not val else f'+{val}',va='center',ha='center',c=WH if val>m.values.max()*.54 else NAV,weight='bold',fontsize=9.2)
b.set_xticks(range(3),['50%','60%','70%']);b.set_yticks(range(4),['80%','90%','95%','100%']);b.set(xlabel='Critical share of demand',ylabel='Fuel available')
b.set_xticks(np.arange(2)+.5,minor=True);b.set_yticks(np.arange(3)+.5,minor=True);b.grid(which='minor',color='white',lw=1.5);b.tick_params(which='both',length=0);b.spines[:].set_visible(False)
b.text(.5,1.145,'Additional passes with GRAD vs matched',fontsize=8,ha='center',va='center',c=SL,transform=b.transAxes)
save(f,'05')
