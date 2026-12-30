from daily30 import em,np,pd,json,Path,dp,dr,W,cap
import daily30 as w
sy=w.sy=dp.sy=em.System(3,'complete')
k0=lambda p:np.array(json.load(open(dr.V10/f'daily_{p}_screen_plan.json'))['K'])
b=dp.B['G']
m=json.load(open(W/'dailyM.json'))
ks={p:k0(p) for p in 'PELG'};ks['M']=np.array(m['K'])
# A single date can certify a lower bound on the worst ratio of any cost-matched aggregate minimizer.
active=m['extra'];lp=em.LP();K=lp.var((3,5),hi=em.CAPMAX,cost=em.ANCHOR)
t=lp.var(1,hi=m['native_limit']+1.e-6)[0];q=lp.var(1)[0]
for d in [em.ANCH]+active:
 u,_,_=sy.add_day(lp,K,d,'econ' if d==em.ANCH else 'check',weight=1 if d==em.ANCH else 0,reserve=d==em.ANCH,emcap=350 if d==em.ANCH else None,rho=.02 if d==em.ANCH else 0,budget=None)
 if d==em.ANCH:u=u[:,1:]
 w.pooled(lp,u,t)
 u,_,_=sy.add_day(lp,K,d,"check",budget=None)
 z=lp.var(u.shape);lp.rows([(z,b[:,None]),(u,-1)],eq=True);lp.cvar(z,sy.w,limit=0,target=q)
cost=np.concatenate(lp.c);lp.rows([(i,cost[i]) for i in np.flatnonzero(cost)],cap+1e-7)
obj=np.zeros(lp.n);obj[q]=1;lp.c=[obj]
r=lp.solve();print('restricted lower bound',r.fun,flush=True);assert lp.last_residual<1e-6
(W/'tie.json').write_text(json.dumps(dict(minimum=r.fun,res=lp.last_residual,K=r.x[K].tolist(),cost=cost@r.x),indent=2))
# Uniform proportional CHP expansion of POOL with fixed remainder at common GRAD service.
active=m['extra'].copy()
for step in range(360):
 lp=em.LP();k=ks['P'];hi=k.copy();hi[:,0]=em.CAPMAX[0];K=lp.var(k.shape,lo=k,hi=hi,cost=em.ANCHOR)
 u=lp.var(1)[0];lp.rows([(K[:,0],1),(u,-k[:,0])],k[:,0],eq=True)
 dp.day(lp,K,em.ANCH,'G',True)
 for d in active:dp.day(lp,K,d,'G')
 r=lp.solve();kk=r.x[K];vals=[dp.oracle(kk,d,b)[0] for d in em.TRAIN]
 if max(vals)<=1.000005:break
 new=int(em.TRAIN[np.argmax(vals)]);assert new not in active;active.append(new)
assert max(vals)<=1.000005
res=dict(K=kk.tolist(),fraction=r.x[u],cost=r.fun,res=lp.last_residual,active=active,peak=max(vals))
(W/'uniform.json').write_text(json.dumps(res,indent=2));ks['U']=kk;print(res,flush=True)
df=pd.read_csv('r30/year.csv',index_col=0)
days=pd.to_datetime(df.index,utc=True)[::24].strftime('%Y-%m-%d').to_numpy()
n=len(em.X);em.X=np.concatenate([em.X,df.values.reshape(-1,24,3,3).transpose(0,2,1,3)]);em.DATES=np.r_[em.DATES,days]
sy=dp.sy=em.System(3,'complete');rows=[]
for p,k in ks.items():
 for s,ds in [('2017',range(n,len(em.X)))]+([('train',em.TRAIN),('later',em.TEST),('2015',em.HIND)] if p=='U' else []):
  for d in ds:
   a=dp.oracle(k,d,b)[0];total=dp.oracle(k,d,None)[0] if a>1.000005 else None
   rows.append([p,s,em.DATES[d],a,total])
 pd.DataFrame(rows,columns=['plan','sample','date','grade','pool_if_failed']).to_csv(W/'extra.csv',index=False)
 print(p,flush=True)
