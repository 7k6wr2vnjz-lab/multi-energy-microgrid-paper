"""Cross-evaluate the annual capacities on all 359 dates."""
from _style import *
d=read('GA').drop_duplicates('rule').set_index('rule').loc[['PC','GC']]
assert d.battery_total.max()-d.battery_total.min()<1e-6
f=fig(2.85)
f.text(.016,.914,'Where storage is installed changes which shortage is critical',fontsize=11.8,weight='bold')
f.text(.016,.813,f"Same annual cost of CNY {d.cost.iloc[0]:,.2f}     /     {d.battery_total.iloc[0]:.3f} kWh of batteries per plan     /     359 planning days",fontsize=8.9,color=SL)
for i,(name,key,lim,top) in enumerate([('Site 2 battery (kWh)','battery2',None,1.96),('Peak zonal ratio','zonal_peak',1.,2.40),('System CVaR (kWh)','system_cvar',2.,2.29)]):
 x=.016+.331*i
 f.text(x,.66,name,fontsize=9.65,weight='bold')
 a=f.add_axes([x,.238,.292,.364])
 a.set(ylim=(0,top),xlim=(-.60,1.60))
 a.bar([0,1],d[key],color=[BL,TE],width=.62)
 a.set_xticks([0,1],['Aggregate','Zonal']);a.tick_params(length=0)
 a.set_yticks([]);a.spines['left'].set_visible(False)
 if lim is not None:
  a.axhline(lim,ls='--',lw=.9,color=OR)
  a.text(.02,lim/top+.032,f'{lim:g}',transform=a.transAxes,ha='left',fontsize=7.8,color=OR,weight='bold')
 for j,w in enumerate(d[key]):
  a.text(j,w*(.36 if i==1 and j==0 else .48),f'{w:.3f}',ha='center',va='center',fontsize=8.55,weight='bold',color=WH)
f.text(.016,.045,'Dashed lines mark service limits. Each plan is redispatched for each risk measure.',fontsize=8.8,color=SL)
save(f,'GA')
