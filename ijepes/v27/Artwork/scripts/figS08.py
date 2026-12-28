from _style import *
d=read('S08a');r=read('S08b');f=fig(4.18);title(f,.012,'Electric profiles on 1 October 2019','A');title(f,.51,'Risk calibration','B')
for i,lab in enumerate(['MG 1 · DE-LU','MG 2 · ES','MG 3 · FR']):
 a=f.add_axes([.077,.65-.248*i,.377,.192])
 for k,c,l in [('load',BL,'-'),('pv',OR,'--'),('wind',TE,'-.')]:a.plot(range(24),d[f'{i+1}_{k}'],color=c,ls=l,lw=1.18)
 a.axvspan(16,22,fc='#E1EAEE',zorder=-3);a.set(xlim=(0,23),ylim=(0,13),yticks=[0,5,10],xticks=[0,6,12,18,23]);a.text(.015,.806,lab,fontsize=7.6,transform=a.transAxes,weight='bold')
 if i==1:a.set_ylabel('Power (kW)')
 if i==2:a.set_xlabel('Hour (UTC)')
 else:a.set_xticklabels([])
legend(f,[item('Demand',BL,''),item('PV',OR,'','--'),item('Wind',TE,'','-.')],.885,.246)
b=f.add_axes([.584,.154,.392,.688])
for k,col,m,ls,lab in [('all',OR,'s','--','Unconditional 90%'),('cond',TE,'o','-','Conditional 90%'),('matched',NAV,'x',':','Calibrated')]:
 q=r[r.kind==k];b.plot(100*q.p,q.risk,marker=m,c=col,ls=ls,label=lab,ms=4.8,markerfacecolor=WH)
b.set(xlabel='Outage probability (%)',ylabel='Risk on conditional scale (kWh)',ylim=(0,57));grid(b);b.legend(loc='upper right')
save(f,'S08')
