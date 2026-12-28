from _style import *
d=read('S13')
f=fig(3.1)
for i,cap in enumerate([2,4]):
 a=f.add_axes([.081+.29*i,.184,.25,.594]);title(f,.01+.306*i,f'{cap} kWh/kW','AB'[i])
 a.axvspan(24,60,color='#E7EEF3');a.axvline(48,ls=':',color=SL,lw=.85)
 for k,col,ls in [(True,OR,'--'),(False,TE,'-')]:
  q=d[(d.battery_kWh_per_kW==cap)&(d.midnight_fixed==k)]
  a.plot(q.elapsed_h,q.SOC_kWh/1000,c=col,ls=ls,lw=1.45)
 a.set(xlim=(0,72),ylim=(0,15.4),xticks=[0,24,48,72],yticks=range(0,16,3),xlabel='Elapsed time (h)');grid(a)
 if i==0:a.set_ylabel('Stored energy (MWh)')
legend(f,[item('Midnight fixed',OR,'s','--'),item('Linked',TE,'o','-')],.852,.345)
a=f.add_axes([.713,.184,.263,.594]);title(f,.666,'Critical energy loss','C')
v=d.groupby(['battery_kWh_per_kW','midnight_fixed']).event_ENS_kWh.first().unstack()/1000
for i,(cap,r) in enumerate(v.iterrows()):
 a.plot([i,i],[r[True],r[False]],lw=1.4,color=SL)
 for shift,m,k,c in [(-.045,'s',True,OR),(.045,'o',False,TE)]:a.scatter(i+shift,r[k],s=22,c=c,marker=m,zorder=4)
 if cap>0:a.text(i,r[True]/1000+0.6 if r[True]>100 else r[True]+.65,f"−{(1-r[False]/r[True])*100:.1f}%",ha="center",color=TE,fontsize=7.5)
a.set(xlim=(-.45,3.45),ylim=(0,17),xticks=range(4),xticklabels=['0','1','2','4'],yticks=[0,4,8,12,16],xlabel='Battery (kWh/kW)',ylabel='Critical ENS (MWh)');grid(a)
save(f,'S13')
