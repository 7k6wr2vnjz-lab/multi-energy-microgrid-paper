from _style import *
d=read('GA')
f=fig(2.86)
f.text(.02,.91,'Battery allocation under aggregate and zonal service limits',color=NAV,fontsize=11.3,weight='bold')
f.text(.02,.797,'Battery at microgrid 2',fontsize=9.55,color=TE,weight='bold')
f.text(.52,.797,'Largest fraction of a local limit used',fontsize=9.55,color=TE,weight='bold')
a=f.add_axes([.16,.325,.245,.371]);b=f.add_axes([.573,.317,.393,.39])
a.set(xlim=(0,1.7),ylim=(1.5,-.5));a.spines[:].set_visible(False);a.set_xticks([]);a.set_yticks([0,1],['Aggregate','Zonal']);a.tick_params(length=0)
b.set(xlim=(-.48,2.48),ylim=(0,2.15),yticks=[0,1,2],xticks=[0,1,2],xticklabels=['15 Jan','16 Jan','17 Jan']);b.axhline(1,c=OR,ls='--',lw=.95)
for j,(key,c) in enumerate([('PC',BL),('GC',TE)]):
 r=d[d.rule==key].sort_values('date');v=r.battery2.iloc[0]
 a.barh(j,v,.56,color=c)
 a.text(v+.046,j,f'{v:.3f} kWh',ha='left',va='center',color=c,fontsize=8.25,weight='bold')
 xs=np.arange(3)+(.17 if j else -.17);b.bar(xs,r.ratio,.308,color=c)
 for x,w in zip(xs,r.ratio):b.text(x,w+.047,f'{w:.2f}',fontsize=7.5,color=c,weight='bold',ha='center')
f.text(.02,.199,'Same cost ceiling of 300.42 CU',color=SL,fontsize=8.35)
f.text(.97,.142,'Service limit = 1',ha='right',fontsize=7.75,color=OR)
f.text(.02,.052,'Three planning days separate the designs. Both cover all 302 subsequent days.',fontsize=9.05,weight='bold')
save(f,'GA')
