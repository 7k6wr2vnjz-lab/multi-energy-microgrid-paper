"""Fixed-capacity paired validation and integer-duration enumeration."""
import os,sys,time,csv,json,hashlib,traceback,scipy,warnings
from pathlib import Path
import numpy as np
from concurrent.futures import ProcessPoolExecutor
import feeder_matrix as fm
import multi_event25 as me
fp,fv,f=fm.fp,fm.fv,fm.f
A=Path('analysis26');A.mkdir(exist_ok=True)
TRAIN=np.linspace(0,999,100,dtype=int).tolist()
OLD={i for g in json.load(open('verification/work/revision_v11/event_sampling_indices.json')) for i in g['event_ids']}
assert len(OLD)==90 and not OLD.intersection(TRAIN)
tol=1.000005
warnings.filterwarnings('ignore',message='Unrecognized options detected')
def classify(agg,loc,heat=0):
 if heat>1e-6:return 'heat'
 if agg is None or loc is None or not np.isfinite([agg,loc]).all() or agg>loc+5e-6:return 'unknown'
 return 'aggregate' if agg>tol else 'masked' if loc>tol else 'pass'
def solve(k,d,t,b):
 lp=fv.em.LP();K=lp.var(k.shape,lo=k,hi=k);ix=fv.block(lp,K,d,t,service=False,weight=0)
 z=lp.var(1,cost=1)[0];u=ix['u']
 if b=='P': lp.rows([(u.flat[j],1) for j in range(u.size)]+[(z,-fp.TOTAL)],0)
 else:
  for j in range(fv.Z):
   lp.rows([(a,1) for a in u[fv.zone==j].ravel()]+[(z,-float(fp.B0[j]))],0)
 rr,res=fp.solve(lp)
 method='ipm'
 if not rr.success or res>1e-6:
  method='simplex after '+rr.message;rr=lp.solve();res=lp.last_residual
 assert rr.success and res<=1e-6
 ens=np.bincount(fv.zone,weights=rr.x[u].sum(1),minlength=fv.Z)
 r=ens.sum()/fp.TOTAL if b=='P' else max(ens/fp.B0)
 assert abs(r-rr.x[z])<5e-6
 return float(r),res,method,rr.message
def job(arg):
 scope,i,o,h,p=arg;start=time.perf_counter()
 d,t=fv.POOL[i] if scope=='held' else (fv.POOL[TRAIN[i]][0],3)
 f.profile=fv.profile=fm.le.base if scope=='held' else me.make_profile(o,h)
 k=fm.le.K[p];assert abs(k[:,1:]).max()<1e-8
 row=dict(scope=scope,event=i,onset=o,hours=h,plan=p,date=str(fv.em.DATES[d]),kind=t,group=('S18' if i in OLD else 'new') if scope=='held' else 'sweep',status='unknown',agg=None,local=None)
 try:
  _,_,H,_,fuel,_=f.profile(d,t)
  gap=H-.45*k[:,0,None]*fuel
  j,a=np.unravel_index(gap.argmax(),gap.shape)
  row.update(heatgap=float(gap.max()),zone=int(j)+1,hour=int(a))
  if gap.max()<=1e-6:
   for b,x in [('G','local'),('P','agg')]:
    r,res,m,msg=solve(k,d,t,b)
    row.update({x:r,x+'_res':res,x+'_solver':m,x+'_message':msg})
    if r<1e-9 and b=='G':
     row['agg']=0.;row['agg_solver']='nonnegative lower bound; local ratio below 1e-9';break
  row['status']=classify(row['agg'],row['local'],row['heatgap'])
 except Exception:row['error']=traceback.format_exc()
 row['secs']=time.perf_counter()-start
 return row
def jobs(mode):
 if mode.startswith('held'):
  ids=[i for i in range(1000) if i not in TRAIN]
  rng=np.random.default_rng(26);rng.shuffle(ids)
  for i in sorted(ids,key=lambda x:x not in OLD):
   t=fv.POOL[i][1]
   for p in ('PG' if mode=='held' else 'EL'):yield ('held',i,[0,18,12,24][t],[0,30,48,36][t],p)
 else:
  for h in [12,66,39,40,52,53,38]+[i for i in range(1,67) if i not in [12,66,39,40,52,53,38]]:
   for i,o in [(i,3) for i in me.STRESS_DAYS]+[(19,o) for o in [0,6,12,18]]:
    if h+o<=72:
     for p in 'PG':yield ('sweep',i,o,h,p)
if __name__=='__main__':
 mode=sys.argv[1];out=A/(mode+'.jsonl');alljobs=list(jobs(mode))
 sig=hashlib.sha256(Path(__file__).read_bytes()+Path('SHA256SUMS_v25.txt').read_bytes()+scipy.__version__.encode()).hexdigest()
 done=set()
 if out.exists():
  for l in out.read_text().splitlines():
   r=json.loads(l);assert r['sig']==sig
   if r['status']!='unknown':done.add(tuple(r['key']))
 todo=[x for x in alljobs if x not in done]
 print(len(todo),'jobs',scipy.__version__,sig,flush=True)
 start=time.time()
 with ProcessPoolExecutor(int(sys.argv[2])) as pool,out.open('a') as stream:
  for n,(arg,r) in enumerate(zip(todo,pool.map(job,todo)),1):
   print(json.dumps(dict(r,key=arg,sig=sig)),file=stream,flush=True)
   if n%20==0 or n==1 or r['status']=='unknown':print(n,round(time.time()-start,2),r,flush=True)
