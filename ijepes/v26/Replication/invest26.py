"""Co-optimize site capacities and a fixed budget vector. Keep aggregate budget 2 kWh."""
from share26 import *
from share26 import check
active=[int(np.where(em.DATES==day)[0][0]) for day in ['2019-01-24','2019-01-15']]
for it in range(360):
 lp=em.LP();K=lp.var((3,5),hi=em.CAPMAX,cost=em.ANCHOR)
 b=lp.var(3);lp.rows([(j,1) for j in b],2,eq=True)
 for d in [em.ANCH]+active:
  if d==em.ANCH:
   u,_,_=sy.add_day(lp,K,d,'econ',weight=1,reserve=True,emcap=350,rho=.02,budget=None)
   u=u[:,1:]
  else:u,_,_=sy.add_day(lp,K,d,'check',budget=None)
  lp.cvar(u,sy.w,limit=0,target=b)
 r=lp.solve();assert lp.last_residual<1e-6
 k=r.x[K];a=np.maximum(0,r.x[b]);print(it,r.fun,a,flush=True)
 order=np.argsort(-(.66*sy.L[em.TRAIN,:,16:22]-.25*sy.R[em.TRAIN,:,16:22]).sum((1,2)))
 candidates=em.TRAIN[order]
 for d in candidates:
  if check(k,d,a)>1e-6:
   assert d not in active and d!=em.ANCH;active.append(int(d));break
 else:break
else:raise ValueError('iteration limit')
data=dict(objective=float(r.fun),K=k.tolist(),budgets=a.tolist(),master_res=lp.last_residual,active=[str(em.DATES[i]) for i in active])
print(data,flush=True)
rows=[]
for name,ds in [('train',em.TRAIN),('later',em.TEST),('2015',em.HIND)]:
 for d in ds:
  rows.append([name,str(em.DATES[d]),check(k,d,a),dp.oracle(k,d,dp.B['G'])[0],dp.oracle(k,d,None)[0]])
df=pd.DataFrame(rows,columns=['sample','day','excess','grade','pool'])
print(df.groupby('sample')[['excess','grade','pool']].max(),flush=True)
assert df[df['sample']=='train'].excess.max()<1e-6
df.to_csv(A/'joint.csv',index=False);(A/'joint.json').write_text(json.dumps(data,indent=2))
