"""Independent monotonicity certificate, specific to zero-storage, CHP-only portfolios."""
import audit26 as au
from audit26 import np,f,fv,fp,fm,me,A,TRAIN,json,Path
import pandas as pd
def normal(i,p):
 k=fm.le.K[p];assert np.max(abs(k[:,1:]))<1e-9
 d=fv.POOL[TRAIN[i]][0];f.profile=fv.profile=fm.le.base
 H=f.profile(d,0)[2];lp=fv.em.LP();K=lp.var(k.shape,lo=k,hi=k)
 ix=fv.block(lp,K,d,0,service=False,weight=0)
 lp.rows([(ix['u'],1)],0)
 lp.rows([(ix['f'][:,1:],-1)],-.10*k[:,0,None],shape=(8,71))
 lp.rows([(ix['f'][:,1:],1)],.50*k[:,0,None]+1.15*H[:,:-1]/.45)
 r,res=fp.solve(lp)
 if not r.success or res>1e-6:r=lp.solve();res=lp.last_residual
 assert res<1e-6
 inp=r.x[ix['f']]
 np.savez_compressed(A/f'normal_{i}_{p}.npz',**{n:r.x[j] for n,j in ix.items()})
 return dict(event=i,plan=p,res=res,crit=float(r.x[ix['u']].sum()),down_margin=float(np.min(inp[:,1:]-.1*k[:,0,None])),up_margin=float(np.min(.5*k[:,0,None]+1.15*H[:,:-1]/.45-inp[:,1:])))
def trial(i,p,o,h):
 row=au.job(('sweep',int(i),int(o),int(h),p))
 assert row['status']!='unknown',row
 return row
if __name__=='__main__':
 log=A/'bridge.jsonl';cache={}
 if log.exists():
  for r in map(json.loads,log.read_text().splitlines()):cache[(r['event'],r['plan'],r['onset'],r['hours'])]=r
 def test(i,p,o,h):
  key=(i,p,o,h)
  if key not in cache:
   r=trial(*key); cache[key]=r
   with log.open('a') as s:print(json.dumps(r),file=s)
  return cache[key]
 normalpath=A/'normal.csv'
 if not normalpath.exists():
  results=[]
  for i in me.STRESS_DAYS:
   for p in 'PG':
    x=normal(i,p);results.append(x);print(x,flush=True)
  pd.DataFrame(results).to_csv(normalpath,index=False)
 # Old crossings are only search hints. Recheck every boundary with fresh physical, aggregate and zonal tests.
 old=pd.concat([pd.read_csv('analysis25/multi_events.csv'),pd.read_csv('analysis25/multi_onsets.csv')])
 rows=[];br=[]
 for i,o in [(i,3) for i in me.STRESS_DAYS]+[(19,o) for o in [0,6,12,18]]:
  for p in 'PG':
   hi=min(66,72-o);end=test(i,p,o,hi);cut={}
   for name,rule in [('local','G'),('agg','P')]:
    def fails(h):
     v=test(i,p,o,h)
     return v['status']=='heat' or v[name]>au.tol
    l=0;r=hi+1
    if fails(hi):
     r=hi;hint=int(old[(old.event==i)&(old.onset==o)&(old.investment==p)&(old.rule==rule)].first_fail_h.iloc[0])
     if fails(hint):r=hint
     else:l=hint
     if r>1 and not fails(r-1):l=r-1
     while r>l+1:
      m=(l+r)//2
      if fails(m):r=m
      else:l=m
    else:l=hi
    cut[name]=r
   k=fm.le.K[p];d=fv.POOL[TRAIN[i]][0]
   for h in range(1,hi+1):
    _,_,H,_,fuel,_=me.make_profile(o,h)(d,3)
    gap=float((H-.45*k[:,0,None]*fuel).max())
    status='heat' if gap>1e-6 else 'aggregate' if h>=cut['agg'] else 'masked' if h>=cut['local'] else 'pass'
    if (i,p,o,h) in cache:assert status==cache[i,p,o,h]['status']
    rows.append([i,p,o,h,gap,status,(i,p,o,h) in cache])
   br.append([i,p,o,hi,cut['local'],cut['agg']]);print(br[-1],flush=True)
 pd.DataFrame(rows,columns=['event','plan','onset','hours','heatgap','status','direct']).to_csv(A/'durations.csv',index=False)
 pd.DataFrame(br,columns=['event','plan','onset','hi','local','agg']).to_csv(A/'breaks.csv',index=False)
