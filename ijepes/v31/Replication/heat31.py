"""Decompose the change in the annual objective when the delayed heat load grows."""
from pathlib import Path
import sys, json, numpy as np
sys.path.insert(0,str(Path('verification/work/revision_v10').resolve()))
import feeder_priority as fp
v=fp.fv
H=v.profile(v.MID,0)[2]
rows={}
def result(case,p):
 file=max(Path('r31/mix',case).glob(p+'[0-9]*.json'),key=lambda x:int(x.stem[1:]))
 a=json.loads(file.read_text())
 annual=v.ann.copy();annual[3]*=.5
 return a['objective'],np.array(a['K']),annual
for p in 'PG':
 u,k0,c=result('lag_b',p);w,k1,_=result('warm',p)
 extra=.25*H.sum()*365/3
 cap=(k1-k0).sum(0)
 rows[p]=dict(annual_heat_increment=float(extra),price=0.001,annual_heat_credit=float(extra*.001),capacity_changes=cap.tolist(),capacity_cost_increase=float(cap@c),objective_change=w-u,remaining_change=float(w-u-cap@c+extra*.001))
 print(p,rows[p],flush=True)
assert all(np.max(np.abs(np.array(result(a,p)[1][:,[1,2,4]])))<1.e-6 for a in ['lag_b','warm'] for p in 'PG')
Path('r31/heat.json').write_text(json.dumps(rows,indent=2))
