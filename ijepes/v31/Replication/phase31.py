"""Hourly type-3 phase test. A feasible connected schedule extends each island optimum over 96 hours."""
from pathlib import Path
import json,sys,time,warnings,inspect
from concurrent.futures import ProcessPoolExecutor
import numpy as np,pandas as pd
sys.path.insert(0,str(Path('verification/work/revision_v15').resolve()))
import guard as g
v=g.v;f=g.f
warnings.filterwarnings("ignore",message="Unrecognized options detected")
W=Path('r31/ac');W.mkdir(exist_ok=True,parents=True)
# Allow any horizon. Both storage capacities are identically zero.
src=inspect.getsource(f.build_block).replace('else [71]','else [T-1]')
exec(src,vars(f))
# Reuse the original nonlinear sweep, changing only the input and output interfaces.
code=inspect.getsource(g.audit_pf);code='def runpf(x,L,R,H,grid,fuel,lim):\n'+code[code.index(' lines=[]'):code.index(' a=pd.DataFrame(lines)')].replace('range(72)','range(v.T)')+' return pd.DataFrame(lines),pd.DataFrame(bal)\n'
exec(code,vars(g))
orig=v.block
cut=next(j for j,(u,w) in enumerate(v.edges) if v.zone[v.idx[u]]!=v.zone[v.idx[w]])
assert v.edges[cut]==('7','8')
mats={p:np.array(json.loads((g.V/f'feeder_{p}_plan.json').read_text())['K']) for p in 'PG'}
for k in mats.values():assert abs(k[:,1:]).max()<1e-8
def profile(ev,start,h,island=True):
 d=v.CAND[ev][0];assert (f.dates[d+3]-f.dates[d]).days==3
 f.T=v.T=h
 s=f.shape[d:d+4].ravel()[start:start+h]/f.norm
 w=f.ren[d:d+4].ravel()[start:start+h]/f.rn
 L=v.L0[:,None]*s;R=.4*v.L0[:,None]*w
 H=v.peak[:,None]*(.35+.10*np.cos(2*np.pi*(f.dates[d].dayofyear-15)/365.25))*s
 edge=np.broadcast_to(v.rating[:,None],(v.M,h)).copy()
 if island:
  L*=1.15;R*=.25;H*=1.15;edge[cut,:]=0
 prof=L,R,H,np.full(h,0. if island else 5000.),np.full(h,.60 if island else 1.),edge
 v.profile=f.profile=lambda d,t:prof
 return prof
def solve(lp):
 r,err=g.p.solve(lp)
 if not r.success or err>1e-6:
  try:r=v.solve_ipm(lp)
  except RuntimeError:r=lp.solve()
  err=lp.last_residual
  if err>1e-6:r=lp.solve();err=lp.last_residual
 assert err<1e-6
 return r,float(err)
def lp0(k,ev,margin=None):
 lp=v.em.LP();K=lp.var(k.shape,lo=k,hi=k);ix=orig(lp,K,*v.CAND[ev],service=False,weight=0)
 # Unit voltage references and original internal limits, with the same guard band.
 lp.rows([(ix['V'],1)],1.049**2);lp.rows([(ix['V'],-1)],-.951**2)
 if margin is not None:
  j,t,delta=margin
  lp.rows([(ix['Qh'][j,t],np.where(delta>=0,1,-1))],.175*.60*k[j,0]-np.abs(delta)-.05)
 return lp,ix
def priority(k,ev,margin):
 lp,ix=lp0(k,ev,margin)
 theta=lp.var(1,cost=1)[0]
 for j in range(v.Z):
  U=ix['u'][v.zone==j].ravel()
  lp.rows([(z,1) for z in U]+[(theta,-g.p.B0[j])],0)
 r,e1=solve(lp);m=float(r.x[theta])
 lp.rows([(theta,1)],m+1e-7)
 c=np.zeros(lp.n);c[ix['u'].ravel()]=1;lp.c=[c]
 r,e2=solve(lp);energy=float(r.fun)
 lp.rows([(z,1) for z in ix['u'].ravel()],energy+1e-5)
 c=np.zeros(lp.n);c[ix['q'].ravel()]=1;lp.c=[c]
 r,e3=solve(lp)
 x={key:r.x[z] for key,z in ix.items()}
 assert np.max(np.bincount(v.zone,weights=x['u'].sum(1))/g.p.B0)<=m+1e-6
 return x,m,energy,max(e1,e2,e3)
def connected(ev,p):
 path=W/f'normal_{ev}_{p}.json'
 if path.exists():return np.array(json.loads(path.read_text())['schedule'])
 k=mats[p];prof=profile(ev,0,96,False)
 lp,ix=lp0(k,ev);fu=ix['f']
 lp.rows([(ix['u'],1)],0)
 lp.rows([(fu,-1)],-.10*k[:,0,None])
 # Restrict f0 so the prefix and suffix can border any heat-feasible outage input.
 a=prof[2]*1.15/.45
 bound=.5*k[:,0,None]+np.minimum(a[:,np.maximum(np.arange(96)-1,0)],a[:,np.minimum(np.arange(96)+1,95)])
 lp.rows([(fu,1)],bound)
 c=np.zeros(lp.n);c[ix['q'].ravel()]=1;lp.c=[c];r,e=solve(lp)
 x={key:r.x[z] for key,z in ix.items()}
 pf,s=g.runpf(x,*prof)
 assert pf.outside.max()==0 and pf.max_loading.max()<1.000001 and x['u'].sum()<1e-5
 a=x['p']+s.delta_kw.to_numpy()
 meta=dict(schedule=x['f'].tolist(),residual=e,critical=float(x['u'].sum()),grid_min=float(a.min()),grid_max=float(a.max()),loading=float(pf.max_loading.max()),vmin=float(pf.ac_min.min()),vmax=float(pf.ac_max.max()),mismatch=float(pf.residual.max()))
 path.write_text(json.dumps(meta));return x['f']
def check(x,k,base,o,h,prof):
 a,s=g.runpf(x,*prof)
 j=np.array([v.hubs.index(r) for r in s.ref],int);t=s.hour.to_numpy(int);q=s.delta_kvar.to_numpy()
 fu=x['f'].copy();fu[j,t]+=s.delta_kw.to_numpy()/.35
 Q=x['Qh'].copy();Q[j,t]+=q
 b=k[:,0,None]
 z=base.copy();z[:,o:o+h]=fu
 r=dict(mismatch=float(a.residual.max()),volt=int(a.outside.sum()),loading=float(a.max_loading.max()),pviol=float(np.maximum(0,np.maximum(-fu,fu-.6*b)).max()*.35),qviol=float(np.maximum(0,abs(Q)-.175*.6*b).max()),heatviol=float(np.maximum(0,prof[2]-.45*fu).max()),ramp=float(np.maximum(0,abs(np.diff(z,axis=1))-.50*b).max()*.35),maxdq=float(abs(q).max()),vmin=float(a.ac_min.min()),vmax=float(a.ac_max.max()))
 return (j,t,q),r
def test(job):
 ev,o,h,p=job
 path=W/f'phase_{ev}_{o}_{h}_{p}.json'
 if path.exists():return
 start=time.monotonic();base=connected(ev,p)
 k=mats[p];prof=profile(ev,o,h)
 gap=float((prof[2]-.45*.6*k[:,0,None]).max())
 a=dict(event=ev,date=str(f.dates[v.CAND[ev][0]].date()),start=o,hours=h,plan=p,heatgap=gap)
 if gap>1e-6:a.update(status='heat')
 else:
  x,m,ens,res=priority(k,ev,None);margin,b=check(x,k,base,o,h,prof)
  a.update(initial=m,dq=b['maxdq'],excess=b['qviol'])
  x,t,ens2,res2=priority(k,ev,margin);_,b=check(x,k,base,o,h,prof)
  # Test the pooled limit under exactly the same mapped headroom as the zonal LP.
  pool=None
  if t>1.000005:
   lp,ix=lp0(k,ev,margin);c=np.zeros(lp.n);c[ix['u'].ravel()]=1;lp.c=[c];r,e=solve(lp)
   pool=float(r.fun/g.p.TOTAL);assert pool<=t+1e-6;res2=max(res2,e)
  a.update(grade=t,ens=ens2,pool_if_failed=pool,lp_error=max(res,res2),status='pass' if t<=1.000005 else 'total' if pool>1.000005 else 'local',**b)
  a['ac_ok']=bool(max(b[k] for k in ['mismatch','volt','pviol','qviol','heatviol','ramp'])<=1e-6 and b['loading']<=1.000001)
 path.write_text(json.dumps(a))
 print(job,a['status'],a.get('grade'),a.get('ac_ok'),round(time.monotonic()-start,2),flush=True)
if __name__=='__main__':
 if sys.argv[1]=='normal':
  for ev in [19,25,23,21]:
   for p in 'PG':connected(ev,p);print('normal',ev,p,flush=True)
 elif sys.argv[1]=='one':test((int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]))
 else:
  jobs=[(e,o,h,p) for e in list(map(int,sys.argv[2:])) for h in [36,48,24,60,42,30,54,66,12] for o in range(0,25,3) for p in 'PG']
  with ProcessPoolExecutor(int(sys.argv[1])) as pool:list(pool.map(test,jobs))
