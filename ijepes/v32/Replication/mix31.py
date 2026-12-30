"""Replan all technologies with a delayed and optionally enlarged thermal profile."""
import sys,numpy as np,json,warnings,time
from pathlib import Path
sys.path.insert(0,str(Path('verification/work/revision_v10').resolve()))
import feeder_priority as fp
v=fp.fv
warnings.filterwarnings('ignore',message='Unrecognized options detected')
case,pol=sys.argv[1:3]
# Parallel invocations on the same working directory use one writer per design.
import fcntl
locks=Path('r31/logs');locks.mkdir(exist_ok=True,parents=True)
lock=(locks/(case+pol+'.lock')).open('w')
fcntl.flock(lock,fcntl.LOCK_EX)
factor,price={'lag':(1.,1.),'lag_b':(1.,.5),'warm':(1.25,.5)}[case]
base=v.f.profile
def profile(d,kind):
 L,R,H,grid,fuel,lim=base(d,kind)
 H0=base(d,0)[2]
 Hs=np.roll(H0.reshape(v.Z,3,24),6,axis=2).reshape(v.Z,72)
 assert np.allclose(Hs.sum(1),H0.sum(1))
 H=Hs*factor*np.where(grid==0,[1.,1.10,1.20,1.15][kind],1.)[None,:]
 return L,R,H,grid,fuel,lim
v.profile=v.f.profile=profile
v.ann=v.ann.copy();v.ann[3]*=price
b=fp.B[pol]
active=[19,23]
folder=Path('r31/mix')/case;folder.mkdir(exist_ok=True,parents=True)
for it in range(101):
 path=folder/f'{pol}{it}.json'
 if path.exists():plan=json.loads(path.read_text());assert plan['blocks']==active
 else:
  plan=fp.master(active,b);path.write_text(json.dumps(plan,indent=2))
 k=np.array(plan['K']);print(active,plan['objective'],k.sum(0),flush=True)
 out=folder/f'{pol}{it}.jsonl'
 cache={r['id']:r for r in map(json.loads,out.read_text().splitlines())} if out.exists() else {}
 for i in range(100):
  if i not in cache:
   # Check common grade first. Passing also certifies pooled service.
   ok,ens,_,res=fp.check(k,i,fp.B0)
   row={'id':i,'grade':ok,'native':ok,'res':res}
   if not ok:
    if pol=='P':
     good,_,_,res=fp.check(k,i,None)
     row.update(native=good,res=res)
    good,_,rr,res=fp.check(k,i,fp.B0,True)
    row.update(ratio=rr,ratio_res=res)
    if good:assert rr>1+1e-6
   with out.open('a') as f:print(json.dumps(row),file=f)
   cache[i]=row
  if not cache[i]['native']:
   assert i not in active
   active.append(i);break
 else:
  print('verified',pol,it,len(cache),sum(r['grade'] for r in cache.values()),flush=True);break
