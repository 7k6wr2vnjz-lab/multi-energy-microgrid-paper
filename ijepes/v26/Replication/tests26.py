"""Test classification, inject a solver failure and independently repeat nontrivial decisions."""
import audit26 as a
from unittest.mock import patch
from pathlib import Path
import json
if __name__=='__main__':
 for inp,ans in [((0.9,1.0),'pass'),((1,1.000005),'pass'),((.9,1.002),'masked'),((1.01,1.1),'aggregate'),((None,None,.01),'heat'),((None,1),'unknown'),((float('nan'),1),'unknown'),((2,1),'unknown')]:
  assert a.classify(*inp)==ans
 with patch.object(a,'solve',side_effect=RuntimeError('injected solver failure')):
  r=a.job(('held',233,24,36,'P'))
  assert r['status']=='unknown' and 'injected' in r['error'] and r['heatgap']<0
 print('classification and injected failure PASS')
 log=[]
 for arg in [('held',233,24,36,'P'),('sweep',23,3,8,'P'),('sweep',19,3,38,'P'),('sweep',19,3,39,'P'),('sweep',19,3,52,'P'),('sweep',19,3,53,'P')]:
  r=a.job(arg)
  assert r['status']!='unknown'
  group='held' if arg[0]=='held' else 'bridge'
  orig=next(x for x in map(json.loads,(a.A/(group+'.jsonl')).read_text().splitlines()) if tuple(x[k] for k in ('event','onset','hours','plan'))==arg[1:])
  assert r['status']==orig['status']
  for k in ['agg','local','heatgap']:
   if r[k]!=None:assert abs(r[k]-orig[k])<5e-6,(k,r[k],orig[k])
  log.append(r);print(arg,r['agg'],r['local'],r['status'],flush=True)
 (a.A/'rechecks.json').write_text(json.dumps(log,indent=2))
