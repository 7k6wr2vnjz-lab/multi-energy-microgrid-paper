"""Exact omission of zero-loss hours in the two January windows without heat shortages.
All feasible island fuel inputs are in [0.1K,0.6K]. Storage is absent.
A separate feasible zero-shedding solution is supplied for every omitted hour
both before and after setting reactive headroom. The full AC replay still uses every hour.
"""
from phase31 import *
def select(prof,ids):
 f.T=v.T=len(ids)
 cut=tuple(np.take(a,ids,axis=a.ndim-1) for a in prof)
 v.profile=f.profile=lambda d,t:cut
 return cut
def prelim(k,ev,margin=None,zero=False):
 lp,ix=lp0(k,ev,margin)
 if zero:lp.rows([(ix['u'],1)],0)
 c=np.zeros(lp.n);c[ix['q' if zero else 'u'].ravel()]=1;lp.c=[c]
 r,e=solve(lp);x={key:r.x[z] for key,z in ix.items()}
 return x,e
def getq(x,prof):
 a,s=g.runpf(x,*prof)
 return np.array([v.hubs.index(r) for r in s.ref],int),s.hour.to_numpy(int),s.delta_kvar.to_numpy()
def prep(ev,p):
 k=mats[p];full=profile(ev,0,90)
 assert np.min(full[2]/.45/k[:,0,None])>.1 and np.max(full[2]/.45/k[:,0,None])<=.6
 x,e=prelim(k,ev)
 omitted=np.flatnonzero(x['u'].sum(axis=0)<1e-7)
 for it in range(15):
  sub=select(full,omitted)
  y,r=prelim(k,ev,zero=True);mm=getq(y,sub)
  z,b=prelim(k,ev,mm)
  good=z['u'].sum(axis=0)<1e-7
  if good.all():
   z,b2=prelim(k,ev,mm,zero=True)
   print('omitted',ev,p,len(omitted),flush=True)
   return full,omitted,y,z,max(e,r,b,b2)
  omitted=omitted[good]
 raise RuntimeError
def stitch(selected,fixed,ix,ii,kk,h):
 out={}
 for key,x in fixed.items():
  dim=0 if key=='p' else 1
  mix=np.take(x,ii,axis=dim)
  if selected is not None:mix=np.concatenate([mix,selected[key]],axis=dim)
  out[key]=np.take(mix,np.argsort(np.r_[ix,kk]),axis=dim)
 return out
def run(ev,p,pairs=None):
 base=connected(ev,p);k=mats[p]
 full,skip,init,final,err=prep(ev,p)
 for h in [36,48,24,60,42,30,54,66,12]:
  for o in range(0,25,3):
   path=W/f'phase_{ev}_{o}_{h}_{p}.json'
   if path.exists() or (pairs is not None and (o,h) not in pairs):continue
   tick=time.monotonic()
   period=np.arange(o,o+h);idx,ii,kk=np.intersect1d(skip,period,return_indices=True)
   act=np.setdiff1d(period,idx)
   if len(act):
    sub=select(full,act)
    d1,m,en,e1=priority(k,ev,None)
    margin=getq(d1,sub)
    d2,t,ens,e2=priority(k,ev,margin)
   else:d1=d2=None;m=en=e1=t=ens=e2=0.
   pool=None
   if t>1.000005:
    lp,ix=lp0(k,ev,margin);c=np.zeros(lp.n);c[ix['u'].ravel()]=1;lp.c=[c];r,e=solve(lp)
    pool=float(r.fun/g.p.TOTAL);assert pool<=t+1e-6;e2=max(e2,e)
   x=stitch(d1,init,idx,ii,act,h)
   y=stitch(d2,final,idx,ii,act,h)
   prof=select(full,period)
   margin,first=check(x,k,base,o,h,prof)
   _,b=check(y,k,base,o,h,prof)
   j,u,q=margin
   assert np.max(np.sign(q)*y['Qh'][j,u]+np.abs(q)+.05-.175*.6*k[j,0])<1e-6
   assert abs(y['u'].sum()-ens)<1.1e-5
   assert abs(np.max(np.bincount(v.zone,weights=y['u'].sum(1))/g.p.B0)-t)<1e-6
   gap=float((prof[2]-.45*.6*k[:,0,None]).max())
   a=dict(event=ev,date=str(f.dates[v.CAND[ev][0]].date()),start=o,hours=h,plan=p,heatgap=gap,initial=m,dq=first['maxdq'],excess=first['qviol'],grade=t,ens=ens,pool_if_failed=pool,lp_error=max(e1,e2,err),status='pass' if t<=1.000005 else 'total' if pool>1.000005 else 'local',**b)
   a['ac_ok']=bool(max(b[k] for k in ['mismatch','volt','pviol','qviol','heatviol','ramp'])<=1e-6 and b['loading']<=1.000001)
   a['zero_hours']=len(idx)
   if not path.exists():path.write_text(json.dumps(a))
   print((ev,o,h,p),a['status'],t,a['ac_ok'],round(time.monotonic()-tick,2),flush=True)
if __name__=='__main__':
 for ev in sys.argv[2:]:run(int(ev),sys.argv[1])
