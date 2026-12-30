"""Construct and verify an allocation lower bound from separate weighted dispatch LPs."""
from daily31 import np,em,json,Path,sy,base
from itertools import product
P=Path('r32');P.mkdir(exist_ok=True)
k=np.array(base('P')['K'])
dates=['2019-01-15','2019-01-24']
days=[int(np.where(em.DATES==s)[0][0]) for s in dates]
lp=em.LP();K=lp.var(k.shape,lo=k,hi=k);b=lp.var(3,cost=1)
rix=[]
for d in days:
 u,_,_=sy.add_day(lp,K,d,'check',budget=None)
 lp.cvar(u,sy.w,limit=0,target=b)
 rix.append(lp.grp[False][4]-3+np.arange(3))
r=lp.solve()
alloc=r.x[b];lam=-r.ineqlin.marginals[np.array(rix)]
assert min(alloc)>0 and np.abs(lam.sum(0)-1).max()<1.e-7 and lam.min()>-1.e-7
def lower(d,w):
 m=em.LP();sk=m.var(k.shape,lo=k,hi=k)
 risk=m.var(3,cost=w)
 u,_,_=sy.add_day(m,sk,d,'check',budget=None)
 m.cvar(u,sy.w,limit=0,target=risk)
 res=m.solve();assert m.last_residual<1e-6
 return res.fun
z=[lower(d,wt) for d,wt in zip(days,lam)]
assert abs(sum(z)-sum(alloc))<1.e-7
binary=[lower(d,w) for d,w in zip(days,([0.,1.,0.],[1.,0.,1.]))]
a=dict(dates=dates,K=k.tolist(),joint=alloc.tolist(),dual=lam.tolist(),separate=z,binary=binary,singletons=[[lower(d,t) for t in np.eye(3)]for d in days],residual=lp.last_residual)
(P/'dual.json').write_text(json.dumps(a,indent=2));print(a)
