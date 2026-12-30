from _style import *
from collections import defaultdict
d=pd.read_csv(base/'source_data/fig03.csv',dtype={'parent':str,'bus':str});d=d.set_index('bus')
assert len(d)==123 and d.hub.sum()==8
ch=defaultdict(list);edges=[]
for v,row in d.dropna(subset=['parent']).iterrows():ch[row.parent].append(v);edges.append((row.parent,v))
assert len(edges)==122 and ('7','8') in edges
def size(v):return 1+sum(size(u)for u in ch[v])
pos={};leaves=[]
def build(v,x=0):
 if not ch[v]:
  pos[v]=(x,len(leaves));leaves.append(v);return
 k=sorted(ch[v],key=size);vs=k[::2]+k[1::2][::-1]
 for u in vs:build(u,x+1)
 pos[v]=(x,(pos[vs[0]][1]+pos[vs[-1]][1])/2)
build('150')
cs=['#13689A','#007D71','#B44A24','#715798','#AC7111','#396681','#388549','#A43C65']
f=fig(4.63);a=f.add_axes([.013,.133,.54,.745]);b=f.add_axes([.66,.154,.315,.697])
title(f,.01,'IEEE 123-node feeder model','A');title(f,.586,'Zonal loss allowances','B')
a.axis('off')
for v,u in edges:
 x,y=pos[v];X,Y=pos[u];col=cs[d.loc[u,'zone']-1] if d.loc[u,'zone']==d.loc[v,'zone'] else SL
 a.plot([x,x+.38,X-.32,X],[y,y,Y,Y],lw=.98,color=col,zorder=1)
 if (v,u) in [('7','8'),('18','21')]:
  a.scatter(x+.53,(y+Y)/2,s=54,c=OR if v=='7' else NAV,marker='X' if v=='7' else 'D',edgecolor='white',lw=.65,zorder=6)
for v,row in d.iterrows():
 x,y=pos[v];c=cs[row.zone-1]
 if row.hub:a.text(x,y,str(row.zone),ha='center',va='center',color=WH,weight='bold',fontsize=7.15,zorder=5,bbox=dict(boxstyle='circle,pad=.11',fc=c,ec=WH,lw=.62))
 else:a.scatter(x,y,s=13 if row.rated_kW else 9,fc=c if row.rated_kW else WH,ec=c,lw=.7,zorder=3)
a.margins(x=.033,y=.059)
legend(f,[item('Loaded',NAV,'o',''),item('Transit',NAV,'o','',WH),item('7–8',OR,'X',''),item('18–21',NAV,'D','')],.067,.293)
v=d.groupby('zone').zone_allowance_kWh.first().values;assert abs(v.sum()-2512.8)<1.e-6
b.barh(range(8),v,color=cs,height=.56);b.set(ylim=(7.55,-.55),xlim=(0,800),xticks=[0,200,400,600,800],xlabel='Graded allowance (kWh)');grid(b,'x')
b.set_yticks(range(8),[f'Zone {i+1}' for i in range(8)]);b.spines['left'].set_visible(False);b.tick_params(axis='y',length=0)
for i,x in enumerate(v):b.text(x+13,i,f'{x:.1f}',va='center',fontsize=8.2,color=NAV)
save(f,'03')
