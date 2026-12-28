"""Frozen feeder hindcast. Use non-overlapping triples from prior HIND dates in chronological order."""
import audit26 as a
from audit26 import f,fv,json,A,np
from datetime import date,timedelta
import hashlib,scipy
if __name__=='__main__':
 dates=[date.fromisoformat(str(i)[:10]) for i in fv.em.DATES]
 hind=sorted(int(i) for i in fv.em.HIND)
 assert len(hind)==68 and set(hind).isdisjoint(fv.em.TRAIN)
 starts=[];eligible=set(hind)
 for d in hind:
  if all(d+i in eligible and dates[d+i]==dates[d]+timedelta(days=i) for i in range(3)):
   starts.append(d);eligible.difference_update(range(d,d+3))
 assert len(fv.POOL)==1000
 fv.POOL.extend((d,t) for d in starts for t in (1,2,3))
 print('windows',len(starts),'left out',[str(dates[x]) for x in sorted(eligible)],'normalizers',f.norm,f.rn,flush=True)
 target=A/'hind.jsonl';sig=hashlib.sha256(a.Path('audit26.py').read_bytes()+a.Path(__file__).read_bytes()+a.Path('SHA256SUMS_v25.txt').read_bytes()+scipy.__version__.encode()).hexdigest()
 known=set()
 if target.exists():
  for x in map(json.loads,target.read_text().splitlines()):
   assert x['sig']==sig
   if x['status']!='unknown':known.add((x['event'],x['plan']))
 with target.open('a') as log:
  for i in range(1000,len(fv.POOL)):
   d,t=fv.POOL[i]
   for p in 'PG':
    if (i,p) in known:continue
    x=a.job(('held',i,[0,18,12,24][t],[0,30,48,36][t],p))
    x.update(scope='hind',group='2015',sig=sig)
    print(json.dumps(x),file=log,flush=True);print(i,p,x['date'],x['status'],round(x['secs'],2),flush=True)
