"""Two training blocks only. All perturbations are stress scenarios, not cost forecasts."""
from pathlib import Path
import sys,json,numpy as np
sys.path.insert(0,str(Path('verification/work/revision_v6').resolve()))
import feeder_3h as c
v=c.fv;gas0=c.gas
out=Path('analysis26/mix');out.mkdir(exist_ok=True)
base=c.profile3
for name,gasm,batm,fm in [('base',1.,1.,1.),('fuel80',1.,1.,.8),('gas150',1.5,1.,1.),('bat50',1.,.5,1.)]:
 def scale(d,kind):
  L,R,H,grid,fuel,lim=base(d,kind)
  if kind: fuel[grid==0]*=fm
  return L,R,H,grid,fuel,lim
 c.profile3=v.profile=scale
 for pol in 'PG':
  path=out/f'{name}_{pol}.json'
  if path.exists():continue
  c.gas=gas0*gasm;ann=v.ann.copy();ann[3]*=batm
  b=np.resize([.5,.75,1.],8)*v.peak;b*=.72*v.peak.sum()/sum(b)
  lp=v.em.LP();K=lp.var((v.Z,5),hi=v.CAP,cost=ann)
  for d,kind,w in [(v.MID,0,365/3),(*v.CAND[19],0),(*v.CAND[23],0)]:
   ix=v.block(lp,K,d,kind,service=False,weight=w)
   if pol=='P':lp.rows([(a,3) for a in ix['u'].flat],float(sum(b)))
   else:
    for j in range(8):lp.rows([(a,3) for a in ix['u'][v.zone==j].flat],b[j])
  r=v.solve_ipm(lp);assert lp.last_residual<1e-6
  data=dict(case=name,plan=pol,objective=r.fun,capacity=r.x[K].tolist(),total=r.x[K].sum(0).tolist(),residual=lp.last_residual)
  path.write_text(json.dumps(data,indent=2));print(name,pol,r.fun,data['total'],flush=True)
