import sys,numpy as np,json,warnings,time
from pathlib import Path
sys.path.insert(0,str(Path('verification/work/revision_v10').resolve()))
import feeder_priority as fp
v=fp.fv
warnings.filterwarnings('ignore',message='Unrecognized options detected')
v.ann=v.ann.copy();v.ann[3]*=.5
pol=sys.argv[1];b=fp.B[pol]
active=[19,23]
folder=Path('r30/bat');folder.mkdir(exist_ok=True)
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
