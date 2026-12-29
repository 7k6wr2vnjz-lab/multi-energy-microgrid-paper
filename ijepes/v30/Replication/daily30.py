from daily26 import dr,dp,em,np,pd,json,Path
import sys
W=Path('r30');cap=json.load(open(dr.V10/'daily_G_screen_plan.json'))['objective']
def pooled(lp,U,t):
 z=lp.var((1,U.shape[1]));lp.rows([(z[0],1)]+[(u,-1) for u in U],eq=True)
 lp.cvar(z,sy.w,limit=0,target=t)
def solve(p):
 global sy
 matched=p=='M';sy=dp.sy=em.System(3,'complete',season=not matched)
 b=dp.B.get(p)
 econ=[(em.ANCH,1)] if matched else [(i,w) for i,w,_,_ in em.reps(sy)]
 active=[int(np.where(em.DATES==d)[0][0]) for d in ['2019-01-15','2019-01-24']]
 for step in range(360):
  lp=em.LP();K=lp.var((3,5),hi=em.CAPMAX,cost=em.ANCHOR if matched else em.ANNCAP)
  T=lp.var(1,hi=2)[0] if b is None else None
  for d,w in econ+[(d,0) for d in active if d not in dict(econ)]:
   u,_,_=sy.add_day(lp,K,d,'econ' if w else 'check',weight=w,reserve=bool(matched and w),emcap=350 if matched and w else None,rho=.02 if matched else 0,budget=b)
   if b is None:pooled(lp,u[:,1:] if w else u,T)
  if matched:
   cost=np.concatenate(lp.c);inds=np.flatnonzero(cost)
   lp.rows([(i,cost[i]) for i in inds],cap)
   cost2=np.zeros(lp.n);cost2[T]=1;lp.c=[cost2]
  r=lp.solve();assert lp.last_residual<1e-6
  k=r.x[K];J=float(cost@r.x if matched else r.fun);bound=float(r.x[T]) if matched else 2.
  print(p,step,J,bound,k.sum(0),flush=True)
  vals=[dp.oracle(k,d,b)[0]*2 for d in em.TRAIN]
  if max(vals)<=bound+1e-6:break
  new=int(em.TRAIN[np.argmax(vals)]);assert new not in active+[u for u,w in econ];active.append(new)
 else:raise RuntimeError
 result=dict(policy=p,objective=J,K=k.tolist(),native_limit=bound,peak_train=max(vals),extra=active,res=lp.last_residual,capital=float((k*(em.ANCHOR if matched else em.ANNCAP)).sum()))
 (W/f'daily{p}.json').write_text(json.dumps(result,indent=2))
 rows=[]
 for s,dates in [('train',em.TRAIN),('later',em.TEST),('2015',em.HIND)]:
  for i,d in enumerate(dates):
   grade=dp.oracle(k,d,dp.B['G'])[0]
   native=vals[i]/2 if s=='train' else dp.oracle(k,d,b)[0]
   a=native if b is None else None
   op=None
   if not matched and s=='train':
    m=em.LP();kk=m.var(k.shape,lo=k,hi=k)
    u,_,_=sy.add_day(m,kk,d,'econ',weight=1,budget=b)
    if b is None:dp.pool_limit(m,u[:,1:],2)
    op=m.solve().fun;assert m.last_residual<1e-6
   rows.append([s,str(em.DATES[d]),grade,native,op])
 df=pd.DataFrame(rows,columns=['sample','date','grade','native_over_2_or_ratio','operating'])
 df.to_csv(W/f'daily{p}.csv',index=False)
 print(p,df.groupby('sample').grade.agg(['max',lambda x:sum(x>1.000005)]),flush=True)
if __name__=='__main__':
 for p in sys.argv[1:]:solve(p)
