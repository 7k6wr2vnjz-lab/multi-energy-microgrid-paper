"""Check whether one reference CHP can supply the recorded AC corrections."""
import sys,numpy as np,pandas as pd,json
from pathlib import Path
sys.path.insert(0,str(Path('verification/work/revision_v15').resolve()))
import guard as g
v=g.v
out=Path('analysis26/acMapped');out.mkdir(exist_ok=True,parents=True);g.W=out
# Retry numerically inaccurate interior solutions by crossover, then simplex.
raw=g.p.solve
def robust(lp):
 r,res=raw(lp)
 if not r.success or res>1e-6:
  try:r=v.solve_ipm(lp)
  except RuntimeError:r=lp.solve()
  res=lp.last_residual
  if res>1e-6:r=lp.solve();res=lp.last_residual
 return r,res
g.p.solve=robust
original=v.block
def buffered(lp,K,d,kind,*args,**kwargs):
 ix=original(lp,K,d,kind,*args,**kwargs)
 _,_,_,grid,fuel,lim=v.profile(d,kind)
 # Additional one-sided headroom based on the signed AC correction in the first replay.
 # Use the original island bus and the original hour. Recheck the new schedule independently.
 a=pd.read_csv(Path('analysis26/ac')/f'guard_slack_{pol}_{ev}_{h}.csv',dtype={'ref':str})
 for r in a.itertuples():
  if r.grid:continue
  j=list(v.hubs).index(r.ref);t=r.hour
  sign=1 if r.delta_kvar>=0 else -1
  lp.rows([(ix['Qh'][j,t],sign),(K[j,0],-.175*fuel[t])],-abs(r.delta_kvar)-.05)
 return ix
v.block=buffered
dispatch=g.dispatch
def capture(k,ev):
 global x
 x,m=dispatch(k,ev)
 (out/f'ratio_{pol}_{ev}_{h}.txt').write_text(str(m))
 return x,m
g.dispatch=capture
events=list(v.CAND);base=v.profile
for ev,h in [(19,0),(19,38),(19,39),(19,52),(19,53)]:
 if h:
  def profile(d,kind):
   L,R,H,grid,fuel,lim=base(d,0);s=slice(3,3+h)
   L[:,s]*=1.15;R[:,s]*=.25;H[:,s]*=1.15;grid[s]=0;fuel[s]=.6
   j=next(j for j,(u,w) in enumerate(v.edges) if v.zone[v.idx[u]]!=v.zone[v.idx[w]])
   lim[j,s]=0
   return L,R,H,grid,fuel,lim
  v.profile=g.f.profile=profile
 for pol in 'PG':
  path=out/f'check_{pol}_{ev}_{h}.csv'
  if path.exists():continue
  k=np.array(json.load(open(g.V/f'feeder_{pol}_plan.json'))['K'])
  assert abs(k[:,1:]).max()<1e-7
  g.audit_pf(pol,ev)
  for pref in ['guard_slack','guard_ac']:
   src=out/f'{pref}_{pol}_{ev}.csv';src.replace(out/f'{pref}_{pol}_{ev}_{h}.csv')
  slack=pd.read_csv(out/f'guard_slack_{pol}_{ev}_{h}.csv',dtype={'ref':str})
  L,R,H,grid,fuel,lim=v.profile(*events[ev]);f=x['f'].copy();q=x['Qh'].copy()
  for r in slack.itertuples():
   if r.grid:continue
   j=list(v.hubs).index(r.ref);t=r.hour
   f[j,t]+=r.delta_kw/.35;q[j,t]+=r.delta_kvar
  df=pd.DataFrame(dict(hour=range(72),grid=grid,cap_excess_kw=np.maximum(0,f-k[:,0,None]*fuel).max(0)*.35,
    heat_gap_kw=np.maximum(0,H-.45*f).max(0),q_excess_kvar=np.maximum(0,abs(q)-.175*k[:,0,None]*fuel).max(0),
    ramp_excess_kw=np.r_[0,np.maximum(0,abs(np.diff(f,axis=1))-.5*k[:,0,None]).max(0)*.35]))
  df.to_csv(path,index=False)
