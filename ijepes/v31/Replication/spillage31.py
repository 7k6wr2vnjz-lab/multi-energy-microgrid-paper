"""Reprice the intact operating block at each hourly solution and check heat rejection directly."""
from pathlib import Path
import numpy as np,json,csv,sys,warnings
warnings.filterwarnings('ignore',message='Unrecognized options detected')
sys.path.insert(0,str(Path('verification/work/revision_v10').resolve()))
import feeder_priority as fp
v=fp.fv;base=v.profile
def shifted(d,kind):
 assert kind==0
 L,R,H,grid,fuel,edge=base(d,kind)
 H=np.roll(H.reshape(v.Z,3,24),6,axis=2).reshape(v.Z,72)
 return L,R,H*scale,grid,fuel,edge
rows=[]
for p in 'PG':
 for case,scale in [('lag_b',1.),('warm',1.25)]:
  v.profile=v.f.profile=shifted
  file=max(Path('r31/mix',case).glob(p+'[0-9]*.json'),key=lambda x:int(x.stem[1:]))
  a=json.loads(file.read_text());ann=v.ann.copy();ann[3]*=.5
  k=np.array(a['K']);lp=v.em.LP()
  K=lp.var(k.shape,cost=ann,lo=k,hi=k)
  ix=fp.block(lp,K,v.MID,0,fp.B[p],weight=365/3)
  r=v.solve_ipm(lp);x=r.x[ix['v']];w=365/3
  assert lp.last_residual<1e-6 and abs(a['objective']-r.fun)<.01
  record=dict(plan=p,case=case,cost=r.fun,heat=w*shifted(v.MID,0)[2].sum(),fuel=w*x[:,:,0].sum(),rejection=w*x[:,:,9].sum(),imports=w*r.x[ix['p']].sum(),residual=lp.last_residual)
  assert abs(.45*record['fuel']-record['rejection']-record['heat'])<1e-4
  rows.append(record);print(record,flush=True)
with open('r31/spillage.csv','w') as ff:
 w=csv.DictWriter(ff,rows[0].keys());w.writeheader();w.writerows(rows)
