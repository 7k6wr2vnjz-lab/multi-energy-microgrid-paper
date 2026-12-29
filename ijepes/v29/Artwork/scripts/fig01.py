from _style import *
d=read('01');assert np.allclose(d.A,d.B) and np.allclose(d.C,d[['MG1','MG2','MG3']].sum(axis=1))
f=fig(3.18)
a=f.add_axes([.121,.175,.382,.676]);b=f.add_axes([.575,.175,.401,.676])
title(f,.013,'Minimum budget under each rule','A');title(f,.535,'One allocation for all dates','B')
names=['Planning\n359 days','Replay\n302 days','2015\n68 days']
for ax,lim in [(a,10),(b,5)]:
 ax.set_xlim(0,lim);ax.set_ylim(2.53,-.53);grid(ax,'x');ax.spines['left'].set_visible(False);ax.tick_params(axis='y',length=0,pad=6)
 ax.set_xlabel('Critical loss budget (kWh)' if ax==a else 'Common budget (kWh)')
 for i in [.5,1.5]:ax.axhline(i,color=LT,lw=.6)
a.set_yticks(range(3),names);b.set_yticks([])
a.axvline(2,ls=(0,(3,2)),lw=.9,c=SL)
for i,(lab,k,c,m) in enumerate([('A = B','A',BL,'o'),('C','C',TE,'s'),('D','D',OR,'D')]):
 y=np.arange(3)+(i-1)*.267
 a.hlines(y,0,d[k],lw=1.25,color=c);a.scatter(d[k],y,s=22,color=c,marker=m,zorder=4)
 for x,v in zip(d[k],y):a.text(x+.25,v,f'{x:.3f}',color=c,va='center',fontsize=7.6,bbox=dict(fc='white',ec='none',pad=.3))
legend(f,[item(n,c,m,'') for n,c,m in [('$\\Phi_{\\mathrm{P}}=\\Phi_{\\mathrm{D}}$',BL,'o'),('$\\Phi_{\\mathrm{C}}$',TE,'s'),('$\\Phi_{\\mathrm{S}}$',OR,'D')]],.87,.289)
cs=[NAV,'#257F86','#EDB55F'];offset=np.zeros(3)
for i,k in enumerate(['MG1','MG2','MG3']):
 vv=d[k].values;b.barh(range(3),vv,left=offset,color=cs[i],height=.515,ec=WH,lw=.6)
 for j,(x,w) in enumerate(zip(offset,vv)):
  if w>.45:b.text(x+w/2,j,f'{w:.2f}',color=WH if i!=2 else NAV,fontsize=8.1,weight='bold',ha='center',va='center')
  elif w>.001:b.annotate(f'{w:.2f}',(x+w/2,j-.19),(x+.4,j-.38),ha='center',va='center',arrowprops=dict(arrowstyle='-',color=NAV,lw=.65),fontsize=7.6)
 offset+=vv
legend(f,[pat.Patch(fc=c,label='MG '+str(i+1)) for i,c in enumerate(cs)],.87,.78)
save(f,'01')
