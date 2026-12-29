"""Repeat each failed AC replay with the full island interval and tighten directional limits if needed."""
import phase31 as m
from phase31 import *
from pathlib import Path
loc=Path('r31/alternate');loc.mkdir(exist_ok=True,parents=True)
original=m.lp0
def run(row):
 ev,o,h,p=[row[k] for k in ['event','start','hours','plan']]
 outfile=loc/f'detail_{ev}_{o}_{h}_{p}.json'
 if outfile.exists():return
 base=connected(ev,p);k=mats[p];prof=profile(ev,o,h)
 x,t,en,err=m.priority(k,ev,None);(j,u,q),b=check(x,k,base,o,h,prof)
 caps={s:np.full(q.shape,np.inf) for s in [-1,1]}
 count=0;rows=[]
 while count<4:
  count+=1
  for s in [-1,1]:
   live=s*q>=0
   caps[s][live]=np.minimum(caps[s][live],.175*.6*k[j[live],0]-np.abs(q[live])-.05)
  def refine(K,event,margin):
   lp,ix=original(K,event)
   for s in [1,-1]:
    sel=np.isfinite(caps[s]);bound=caps[s][sel]
    if sel.any():lp.rows([(ix['Qh'][j[sel],u[sel]],s)],bound)
   return lp,ix
  m.lp0=refine
  try:y,t,en,err=m.priority(k,ev,None)
  finally:m.lp0=original
  (jj,uu,q),b=check(y,k,base,o,h,prof);assert np.array_equal(jj,j) and np.array_equal(uu,u)
  good=max(b[key] for key in ['volt','pviol','qviol','heatviol','ramp','mismatch'])<=1.e-6 and b['loading']<=1.000001
  a=dict(event=ev,start=o,hours=h,plan=p,pass_number=count,grade=t,ens=en,lp_error=err,ac_ok=good,**b)
  print(a,flush=True);rows.append(a)
  if good or b['qviol']<=1e-6:break
 outfile.write_text(json.dumps(rows))
if __name__=='__main__':
 for path in sorted(W.glob('phase*.json')):
  row=json.loads(path.read_text())
  if row.get('ac_ok')==False:run(row)
