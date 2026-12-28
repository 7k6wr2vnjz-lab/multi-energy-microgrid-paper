from _style import *
d=read('S07ab');s=read('S07c');r=read('S07d');f,a,b,c,e=four(['Priority and allocation','Compound-outage probability','Replay after reoptimization','Three-hour feeder investment'],5.35)
a.plot(d.g,d.allowance,'o-',c=BL);a.set(xticks=d.g,ylim=(0,.54),xlabel='Priority multiplier',ylabel='Allowance (kWh)');grid(a)
for x,y,j in zip(d.g,d.allowance,1000*(d.cost-d.cost.iloc[1])):a.text(x,y+.044,f'{j:+.2f}',ha='center',fontsize=7.8,color=OR)
a.set_xlim(.18,.82)
b.plot(d.mass,d.mass_cost,'o-',c=TE);b.set(xticks=d.mass,xlim=(.25,2.22),ylim=(295,307),xlabel='Probability multiplier',ylabel='Anchor cost (CU)');grid(b)
for x,y in zip(d.mass,d.mass_cost):b.text(x,y+.6,f'{y:.2f}',ha='center',fontsize=7.8)
pairbar(c,s.fixed,s.new,['Strict','Half','Mild','Double'],'Peak ratio',False);c.legend(['Fixed','Reoptimized'],loc='upper right',fontsize=7.6,handlelength=1)
e.axis('off');e.set(xlim=(0,1),ylim=(0,1))
for i,txt in enumerate([['Charge','Battery','CHP input'],['factor','(kWh)','(kW)']]+[[f'{z.rate:.1f}',f'{z.storage:,.1f}',f'{z.chp:,.1f}'] for z in r.itertuples()]):
 yy=[.86,.745,.493,.214][i]
 if i==2:e.axhspan(.35,.63,fc=PALE)
 for j,v in enumerate(txt):e.text([.15,.49,.84][j],yy,v,ha='center',va='center',weight='bold' if i==0 else 'normal',fontsize=8.5)
for h in [.97,.63,.07]:e.axhline(h,c=SL,lw=.7)
save(f,'S07')
