from _style import *
r=read('S03a');q=read('S03b');f,a,b,c,e=four(['Representative days','Annual cost','Conversion capacity','Energy storage'],4.85)
a.bar(range(12),r.weight_days,color=BL,width=.71);a.set(ylim=(0,35),ylabel='Days represented',xticks=range(12),xticklabels=list('JFMAMJJASOND'));grid(a)
b.bar([0,1],q.capital/1000,color=NAV,width=.59);b.bar([0,1],q.operation/1000,bottom=q.capital/1000,color=TE,width=.59)
for j,x in enumerate((q.capital+q.operation)/1000):b.text(j,x+3,f'{x:.1f}',ha='center',fontsize=8)
b.set(ylabel='Cost (kCNY/year)',xticks=[0,1],xticklabels=['Base','Extended'],ylim=(0,176));b.legend(['Capital + FOM','Operation'],ncol=2,loc='upper center',fontsize=7.45,handlelength=1);grid(b)
pairbar(c,q.iloc[0,3:6].values,q.iloc[1,3:6].values,['CHP','Boiler','Heat pump'],'Input rating (kW)')
pairbar(e,q.iloc[0,6:].values,q.iloc[1,6:].values,['Battery','Thermal store'],'Capacity (kWh)')
save(f,'S03')
