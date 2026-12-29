"""Prepare source tables added to the replication archive."""
from pathlib import Path
import shutil,csv,sys
from collect31 import read
d=Path(sys.argv[1]);d.mkdir(exist_ok=True,parents=True)
def save(name,a):
 with (d/name).open('w') as w:
  q=csv.DictWriter(w,a[0].keys());q.writeheader();q.writerows(a)
for src,dst in [('budget','04'),('weather_counts','05b'),('phase_counts','07b')]:
 f=Path('r31/'+src+'.csv')
 if f.exists():shutil.copyfile(f,d/('fig'+dst+'.csv'))
shutil.copyfile('r30/sweep.csv',d/'fig05.csv')
path=Path('r31/phases.csv')
if path.exists():
 a=read(path);save('fig07.csv',[{k:q[k] for k in ('date','hours','start','plan','status','ac_ok','grade')} for q in a if q['event']=='19' and q['hours']=='36'])
a=[]
for r in ['PC','GC']:
 k=r+'_2'
 f=Path('r31/day/'+k)
 import json
 x=json.loads(f.with_suffix('.json').read_text())
 for row in read(f.with_suffix('.csv')):
  if row['date'] in ['2019-01-15','2019-01-16','2019-01-17']:
   a.append(dict(rule=r,date=row['date'],ratio=row['grade'],battery2=x['K'][1][3],cost=x['J']))
save('figGA.csv',a)
