"""Recreate the first 100 entries of the pointwise spot check. Full enumeration lives in bridge26.py."""
import audit26 as a
from itertools import islice
from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
 args=list(islice(a.jobs('sweep'),100))
 out=a.A/'sweep.jsonl'
 sig=a.hashlib.sha256(a.Path('audit26.py').read_bytes()+a.Path('SHA256SUMS_v25.txt').read_bytes()+a.scipy.__version__.encode()).hexdigest()
 with ProcessPoolExecutor(2) as pool,out.open('x') as f:
  for arg,r in zip(args,pool.map(a.job,args)):
   assert r['status']!='unknown'
   print(a.json.dumps(dict(r,key=arg,sig=sig)),file=f,flush=True)
