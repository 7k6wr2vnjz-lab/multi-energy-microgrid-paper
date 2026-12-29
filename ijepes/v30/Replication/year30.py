from audit26 import fv,f,fm,np,json,Path,job
import sys,pandas as pd
from concurrent.futures import ProcessPoolExecutor
df=pd.read_csv('r30/year.csv',index_col=0)
dates=pd.to_datetime(df.index,utc=True)[::24]
x=df.values.reshape(-1,24,3,3).transpose(0,2,1,3)
n=len(f.dates);assert np.isfinite(x).all()
f.shape=np.vstack([f.shape,x[:,:,:,0].mean(1)])
f.ren=np.vstack([f.ren,x[:,:,:,1:].sum(-1).mean(1)])
f.dates=f.dates.append(dates)
fv.em.DATES=np.r_[fv.em.DATES,dates.strftime('%Y-%m-%d').to_numpy()]
starts=[];used=set()
for i in range(len(dates)-2):
 if i not in used and (dates[i+2]-dates[i]).days==2:
  starts.append(i+n);used.update(range(i,i+3))
fv.POOL.extend((i,k) for i in starts for k in [1,2,3])
def task(arg):
 i,p=arg;t=fv.POOL[i][1]
 r=job(('held',i,[0,18,12,24][t],[0,30,48,36][t],p));r.update(scope='2017',group='2017')
 if r['status']=='unknown':raise RuntimeError(str(r))
 return r
if __name__=='__main__':
 path=Path('r30/year.jsonl');done=set()
 if path.exists():done={(r['event'],r['plan']) for r in map(json.loads,path.read_text().splitlines())}
 print('windows',len(starts),'dropped',len(dates)-len(used),'normalizers',f.norm,f.rn,flush=True)
 with ProcessPoolExecutor(int(sys.argv[1])) as ex,path.open('a') as o:
  for r in ex.map(task,[(i,p) for i in range(1000,len(fv.POOL)) for p in 'PG' if (i,p) not in done]):
   print(json.dumps(r),file=o,flush=True)
