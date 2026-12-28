from _style import *
d=read('S09');f,a,b,c,e=four(['Allocation of the 2 kWh budget','Microgrid 1 equipment','Common graded limits','Nine investment designs'],5.4)
a.stackplot(d.g,d.budget1,d.budget2,d.budget3,colors=[NAV,TE,GD]);a.set(ylim=(0,2),xlim=(.1,1),ylabel='Allowance (kWh)')
for x,y,t,col in [(.69,.16,'MG 1',WH),(.52,.66,'MG 2',WH),(.5,1.53,'MG 3',NAV)]:a.text(x,y,t,ha='center',va='center',color=col,weight='bold',fontsize=8)
b.plot(d.g,d.battery_member1,'o-',c=BL);b.set(ylim=(.8,1.62),ylabel='Battery (kWh)');grid(b)
b.set_position([.592,.606,.339,.275]);bb=b.twinx();bb.plot(d.g,d.chp_member1,'s--',c=OR);bb.spines.right.set_visible(True);bb.tick_params(axis='y',colors=OR,labelsize=7.5);bb.set_yticks([d.chp_member1.min(),d.chp_member1.max()]);bb.set_yticklabels(['%.2f'%v for v in bb.get_yticks()]);bb.text(.51,.97,'CHP input (kW)',transform=b.transAxes,color=OR,ha='center',va='top',fontsize=7.6);bb.margins(y=.33)
c.plot(d.g,d.common_max_ratio,'D-',c=TE,clip_on=False);c.set(ylabel='Peak loss ratio',ylim=(0,.108));grid(c)
for ax in [a,b,c]:ax.set(xticks=[.1,.25,.5,.75,1],xlabel='Priority multiplier $g$')
r=d.nondominated
for mask,col,m in [(~r,SL,'o'),(r,TE,'D')]:e.scatter(d.cost_above_best_mCU[mask],d.common_max_ratio[mask],s=23,marker=m,c=col,clip_on=False,zorder=4)
e.set(xlim=(0,13),xticks=range(0,13,2),ylim=(0,.108),ylabel='Peak loss ratio',xlabel='Extra cost (mCU)');grid(e)
e.text(.94,.15,'◆  Nondominated',fontfamily='DejaVu Sans',transform=e.transAxes,ha='right',fontsize=7.3,color=TE)
save(f,'S09')
