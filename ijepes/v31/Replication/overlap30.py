"""For each test window, find the nearest single investment start."""
from pathlib import Path
import csv,datetime as dt,json
def rows(q):return list(csv.DictReader(open(q)))
a=rows('verification/work/revision_v10/feeder_G_audit_0.csv')
pairs=rows('analysis26/paired.csv')
held={r['event']:r['group'] for r in map(json.loads,Path('analysis26/held.jsonl').read_text().splitlines())}
assert len(a)==100
with open('r30/overlap.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow('event group start kind investment_id investment_start investment_kind days_apart common_hours POOL GRAD'.split())
 for q in pairs:
  if q['set']!='All':continue
  s=dt.date.fromisoformat(q['date']);x=min(a,key=lambda r:(abs((s-dt.date.fromisoformat(r['date'])).days),r['date']));g=abs((s-dt.date.fromisoformat(x['date'])).days)
  assert not any(y['date']==q['date'] and y['kind']==q['kind'] for y in a)
  w.writerow([int(q['event']),held[int(q['event'])],q['date'],q['kind'],x['event'],x['date'],x['kind'],g,max(0,72-24*g),q['P'],q['G']])
