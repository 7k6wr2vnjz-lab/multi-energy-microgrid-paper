"""Run the hour selection recorded in dispatch_methods.csv, respecting the original tie-break convention."""
from phase31 import *
import short31 as sh
def batched(item):
 ev,p,pairs=item
 sh.run(ev,p,set(pairs))
if __name__=='__main__':
 frame=pd.read_csv('dispatch_methods.csv')
 jobs=[];compressed={}
 for r in frame.itertuples():
  if r.method=='reduced':compressed.setdefault((r.event,r.plan),[]).append((r.start,r.hours))
  else:jobs.append((r.event,r.start,r.hours,r.plan))
 assert len(jobs)+sum(map(len,compressed.values()))==648
 with ProcessPoolExecutor(int(sys.argv[1])) as executor:
  list(executor.map(test,jobs))
  list(executor.map(batched,[(e,p,pairs) for (e,p),pairs in sorted(compressed.items())]))
