from _style import *
r=read('S10').iloc[0];f=fig(3.49);a=f.add_axes([.11,.16,.641,.799])
x=np.geomspace(.1,4,121);y=np.geomspace(1,100,121);v=r.difference*x*y[:,None]-r.premium
cmap=LinearSegmentedColormap.from_list('balance',['#B03B22','#FAE7D7','#F7FAF9','#A2D8CC','#25778E','#12304A'])
from matplotlib.colors import TwoSlopeNorm
cm=a.contourf(x,y,v,levels=np.r_[np.linspace(-186,0,34),np.linspace(10,1500,70)],cmap=cmap,norm=TwoSlopeNorm(0,-186,1500))
for p in [cm]:p.set_edgecolor('face');p.set_linewidth(.12)
a.contour(x,y,v,levels=[0],colors='#182B36',linewidths=1.3)
a.set(xscale='log',yscale='log',xlabel='Event frequency (per year)',ylabel='Local loss value (USD/kWh)')
a.set_xticks([.1,.25,.5,1,2,4],['0.1','0.25','0.5','1','2','4']);a.set_yticks([1,2,5,10,20,50,100],[1,2,5,10,20,50,100])
a.minorticks_off()
a.annotate('Break-even at USD 9.87/kWh\nfor one event per year',xy=(1,r.premium/r.difference),xytext=(.29,2.6),arrowprops=dict(arrowstyle='->',lw=.85,color=NAV),weight='bold',fontsize=8.2)
cb=f.colorbar(cm,cax=f.add_axes([.798,.16,.028,.799]),ticks=[-185,-100,0,300,600,900,1200,1500]);cb.set_label('Net annual value (USD/year)');cb.outline.set_visible(False)
cb.solids.set_rasterized(False)
save(f,'S10')
