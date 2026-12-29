"""Additional full-interval AC witness for every flagged dispatch, without overwriting the first replay."""
import phase31 as m
from phase31 import *
import math
loc=Path('r31/alternate');loc.mkdir(exist_ok=True,parents=True)
original=m.lp0
def assess(row):
 ev,o,h,p=[row[k] for k in ['event','start','hours','plan']]
 filename=loc/f'alt_{ev}_{o}_{h}_{p}.json'
 if filename.exists():return
 base=connected(ev,p);k=mats[p];prof=profile(ev,o,h)
 # Same two components and fixed reference ordering as in the nonlinear check.
 import networkx as nx
 network=v.G.copy();network.remove_edge(*v.edges[cut])
 refs=[next(u for u in v.HUB if v.nodes[u] in comp) for comp in nx.connected_components(network)]
 hubs=[v.hubs.index(v.nodes[u]) for u in refs]
 reserve=math.ceil(max(row['dq'],row['maxdq']))+2
 def symmetric(K,event,margin):
  lp,ix=original(K,event,None)
  for j in hubs:
   for sign in [1,-1]:lp.rows([(ix['Qh'][j],sign)],.175*.60*K[j,0]-reserve)
  return lp,ix
 m.lp0=symmetric
 try:x,t,ens,res=m.priority(k,ev,None)
 finally:m.lp0=original
 _,b=check(x,k,base,o,h,prof)
 assert max(b[k] for k in ['mismatch','volt','pviol','heatviol','ramp'])<1.e-6 and b['loading']<=1.000001
 a=dict(event=ev,start=o,hours=h,plan=p,original_grade=row['grade'],original_Q_excess=row['qviol'],reserve_kvar=reserve,grade=t,lp_error=res,ac_ok=b['qviol']<=1e-6,**b)
 print(a,flush=True)
 filename.write_text(json.dumps(a))
if __name__=='__main__':
 for fpath in sorted(W.glob('phase*.json')):
  row=json.loads(fpath.read_text())
  if row.get('ac_ok')==False:assess(row)
