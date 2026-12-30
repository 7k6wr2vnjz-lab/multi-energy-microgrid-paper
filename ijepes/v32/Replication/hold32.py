"""Reapply the type-3 stress to four consecutive calendar Wednesdays in January 2017.
Keep V31 capacities, profiles, network limits, dispatch objectives and OPF guard band fixed.
No outcome-based date selection. Two failure locations: first and next interzone edge in file order.
"""
import phase31 as core
from phase31 import *
from itertools import product
O=Path('r32');O.mkdir(exist_ok=True)
df=pd.read_csv('r30/year.csv',index_col=0)
dates=pd.to_datetime(df.index,utc=True)[::24]
x=df.values.reshape(-1,24,3,3).transpose(0,2,1,3)
n=len(f.dates);assert np.isfinite(x).all()
f.shape=np.vstack([f.shape,x[:,:,:,0].mean(1)])
f.ren=np.vstack([f.ren,x[:,:,:,1:].sum(-1).mean(1)])
f.dates=f.dates.append(dates)
idx=[n+i for i,d in enumerate(dates) if d.month==1 and d.weekday()==2]
assert len(idx)==4 and all((f.dates[d+3]-f.dates[d]).days==3 for d in idx)
events=list(range(len(v.CAND),len(v.CAND)+4))
v.CAND.extend((i,3) for i in idx)
edges=[j for j,(a,b) in enumerate(v.edges) if v.zone[v.idx[a]]!=v.zone[v.idx[b]]][:2]
assert [v.edges[j] for j in edges]==[('7','8'),('18','21')]
def where(j):
 core.cut=j
 core.W=O/('branch_%s'%j)
 core.W.mkdir(exist_ok=True)
if __name__=='__main__' and sys.argv[1]=='stats':
 for j in edges:
  where(j)
  for ev in events:
   a=profile(ev,0,90)
   z=np.vstack([(a[2]/.45/k[:,0,None]).min(axis=0) for k in mats.values()])
   print(v.edges[j],ev, f.dates[v.CAND[ev][0]],z.min(),[(a[2]>.45*.60*k[:,0,None]).any(axis=0).sum() for k in mats.values()])
from short31 import select,stitch,getq,prelim
def normal(ev,p):
 k=mats[p];prof=profile(ev,0,96,False)
 lp,ix=lp0(k,ev);fu=ix['f']
 lp.rows([(ix['u'],1)],0);lp.rows([(fu,-1)],-.10*k[:,0,None])
 a=prof[2]*1.15/.45
 bound=.5*k[:,0,None]+np.minimum(a[:,np.maximum(np.arange(96)-1,0)],a[:,np.minimum(np.arange(96)+1,95)])
 lp.rows([(fu,1)],bound)
 c=np.zeros(lp.n);c[ix['q'].ravel()]=1;lp.c=[c];r,e=solve(lp)
 x={key:r.x[z] for key,z in ix.items()}
 pf,s=g.runpf(x,*prof)
 P=x['p']+s.delta_kw.to_numpy()
 Q=((prof[0]-x['u']-x['o'])*v.qratio[:,None]).sum(0)-x['Qh'].sum(0)-x['Qc'].sum(0)+s.delta_kvar.to_numpy()
 assert P.min()>=-1.e-6 and P.max()<=5000.000001 and np.max(abs(Q))<=3000.000001
 assert pf.outside.max()==0 and pf.max_loading.max()<1.000001 and x['u'].sum()<1e-5
 return dict(event=ev,plan=p,pmin=P.min(),pmax=P.max(),qabs=abs(Q).max(),vmin=pf.ac_min.min(),vmax=pf.ac_max.max(),loading=pf.max_loading.max(),residual=pf.residual.max(),schedule=x['f'].tolist())
def prep32(ev,p,full):
 k=mats[p];assert np.min(full[2]/.45/k[:,0,None])>.1
 good=np.flatnonzero(np.max(full[2]/.45/k[:,0,None],axis=0)<=.60+1.e-10)
 sub=select(full,good);x,e=prelim(k,ev)
 skip=good[x['u'].sum(0)<1e-7]
 for it in range(100):
  if not len(skip):return skip,None,None,e
  sub=select(full,skip)
  a,r=prelim(k,ev,zero=True);mm=getq(a,sub)
  z,b=prelim(k,ev,mm)
  ok=z['u'].sum(axis=0)<1e-7
  if ok.all():
   z,b2=prelim(k,ev,mm,zero=True)
   return skip,a,z,max(e,r,b,b2)
  skip=skip[ok]
 raise RuntimeError
def cache(ev,p):
 import pickle
 base=O/f'normal_{ev}_{p}.json'
 if not base.exists():base.write_text(json.dumps(normal(ev,p)))
 full=profile(ev,0,90);skip,a,z,e=prep32(ev,p,full)
 print('prep',core.cut,ev,p,'omitted',len(skip),flush=True)
 dat=(np.array(json.loads(base.read_text())['schedule']),full,skip,a,z,e)
 with (core.W/f'prep_{ev}_{p}.pkl').open('wb') as f0:pickle.dump(dat,f0)
 return dat
def initialize(job):
 ev,p=job
 for j in edges:
  where(j)
  file=core.W/f'prep_{ev}_{p}.pkl'
  if not file.exists():cache(ev,p)
if __name__=='__main__' and sys.argv[1]=='prepare':
 with ProcessPoolExecutor(int(sys.argv[2])) as pool:list(pool.map(initialize,product(events,'PG')))
# Identical retained hour sets give the same linear subproblem. Omitted hours have
# feasible zero-loss schedules before and after setting the reactive margins.
import pickle
from functools import lru_cache
@lru_cache(maxsize=2)
def inputs(j,ev,p):
 where(j)
 with (core.W/f'prep_{ev}_{p}.pkl').open('rb') as fi:return pickle.load(fi)
def cases(j,ev,p):
 base,full,skip,init,final,err=inputs(j,ev,p)
 k=mats[p];tasks={}
 for o,h in product(range(0,25,3),[12,24,30,36,42,48,54,60,66]):
  gap=float((full[2][:,o:o+h]-.45*.6*k[:,0,None]).max())
  key=tuple(map(int,np.setdiff1d(np.arange(o,o+h),skip))) if gap<=1e-6 else ('heat',)
  tasks.setdefault(key,[]).append((o,h,gap))
 return [(j,ev,p,key,pairs) for key,pairs in tasks.items()]
def evaluate(job):
 j,ev,p,key,pairs=job;where(j)
 path=core.W/f'group_{ev}_{p}_{pairs[0][0]}_{pairs[0][1]}.json'
 if path.exists():return
 tick=time.monotonic();base,full,skip,init,final,err=inputs(j,ev,p)
 k=mats[p];rows=[];dt=str(f.dates[v.CAND[ev][0]].date())
 if key!=('heat',):
  act=np.array(key,dtype=int);pool=None
  if len(act):
   sub=select(full,act)
   d1,m,en,e1=priority(k,ev,None);margin=getq(d1,sub)
   d2,t,ens,e2=priority(k,ev,margin)
   if t>1.000005:
    lp,ix=lp0(k,ev,margin);c=np.zeros(lp.n);c[ix['u'].ravel()]=1;lp.c=[c];r,e=solve(lp)
    pool=float(r.fun/g.p.TOTAL);assert pool<=t+1e-6;e2=max(e2,e)
  else:d1=d2=None;m=en=e1=t=ens=e2=0.
 for o,h,gap in pairs:
  a=dict(branch='-'.join(v.edges[j]),event=ev,date=dt,start=o,hours=h,plan=p,heatgap=gap)
  if gap>1e-6:
   a.update(status='heat',passed=False);rows.append(a);continue
  period=np.arange(o,o+h);idx,ii,kk=np.intersect1d(skip,period,return_indices=True)
  assert np.array_equal(np.setdiff1d(period,idx),act)
  if not len(idx):x,y=d1,d2
  else:
   x=stitch(d1,init,idx,ii,act,h)
   y=stitch(d2,final,idx,ii,act,h)
  prof=select(full,period)
  margin,first=check(x,k,base,o,h,prof)
  _,b=check(y,k,base,o,h,prof)
  ref,u,q=margin
  assert np.max(np.sign(q)*y['Qh'][ref,u]+np.abs(q)+.05-.175*.6*k[ref,0])<1e-6
  assert abs(y['u'].sum()-ens)<1.1e-5
  assert abs(np.max(np.bincount(v.zone,weights=y['u'].sum(1))/g.p.B0)-t)<1e-6
  a.update(initial=m,dq=first['maxdq'],excess=first['qviol'],grade=t,ens=ens,pool_if_failed=pool,lp_error=max(e1,e2,err),status='pass' if t<=1.000005 else 'total' if pool>1.000005 else 'local',**b)
  a['ac_ok']=bool(max(b[w] for w in ['mismatch','volt','pviol','qviol','heatviol','ramp'])<=1e-6 and b['loading']<=1.000001)
  a.update(zero_hours=len(idx),passed=a['status']=='pass' and a['ac_ok'])
  rows.append(a)
 path.write_text(json.dumps(rows))
 print(j,ev,p,len(key),len(rows),rows[0]['status'],round(time.monotonic()-tick,2),flush=True)
def collect():
 a=pd.DataFrame([r for path in O.glob('branch_*/group_*.json') for r in json.loads(path.read_text())])
 a=a.sort_values(['branch','event','start','hours','plan'])
 assert len(a)==1296 and not a.duplicated(['branch','event','start','hours','plan']).any()
 a.to_csv(O/'holdout.csv',index=False)
 b=pd.DataFrame([{k:x for k,x in json.loads(path.read_text()).items() if k!='schedule'} for path in O.glob('normal_*.json')])
 b.sort_values(['event','plan']).to_csv(O/'intact.csv',index=False)
 print(a.groupby(['branch','date','plan']).passed.sum())
 print(a.groupby(['branch','plan','status','passed']).size())
if __name__=='__main__' and sys.argv[1]=='run':
 jobs=[z for j,ev,p in product(edges,events,'PG') for z in cases(j,ev,p)]
 jobs.sort(key=lambda x:-len(x[3]))
 print('jobs',len(jobs),'active hours',sum(len(x[3]) for x in jobs),flush=True)
 with ProcessPoolExecutor(int(sys.argv[2])) as executor:list(executor.map(evaluate,jobs))
 collect()
