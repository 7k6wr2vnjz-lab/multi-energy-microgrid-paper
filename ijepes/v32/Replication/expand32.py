"""Upper bound on pure CHP additions to the fixed POOL design at the annual GRAD budget."""
from pathlib import Path
import sys,json,numpy as np
sys.path.insert(0,str(Path('verification/work/revision_v10').resolve()))
import feeder_priority as fp
v=fp.fv
o=Path('r32');o.mkdir(exist_ok=True)
def plan(r):return json.loads((fp.W/f'feeder_{r}_plan.json').read_text())
p,g=plan('P'),plan('G')
k=np.maximum(np.array(p['K']),0.)
assert np.all(k[:,1:]==0.)
def solve(mode):
    lp=v.em.LP();hi=k.copy()
    if mode=='expansion':hi[:,0]=v.CAP[:,0]
    K=lp.var(k.shape,lo=k,hi=hi,cost=v.ann)
    fp.block(lp,K,v.MID,0,None,weight=365/3)
    c=np.concatenate(lp.c)
    if mode=='expansion':
        lp.rows([(int(i),c[i]/1000.) for i in np.flatnonzero(c)],(g['objective']+1.e-4)/1000.)
        a=np.zeros(lp.n);a[K[:,0]]=-1;lp.c=[a]
    r,err=fp.solve(lp)
    assert r.success and err<1e-6,(r.message,err)
    cost=float(c@r.x)
    if mode=='base':assert abs(cost-p['objective'])<1e-4,(cost,p['objective'])
    else:assert cost<=g['objective']+.001
    return dict(objective=cost,extra_input=float(r.x[K].sum()-k.sum()),K=r.x[K].tolist(),error=float(err),solver=r.message)
a=dict(pool=p['objective'],cap=g['objective'],fixed=float(v.ann[0]),base=solve('base'),expansion=solve('expansion'))
print(a)
(o/'expansion.json').write_text(json.dumps(a,indent=2))
