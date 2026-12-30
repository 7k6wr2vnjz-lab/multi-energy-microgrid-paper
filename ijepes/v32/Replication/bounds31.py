"""Check whether ties in the investment LP could overturn the matched comparison."""
from daily31 import em,np,pd,json,Path,sy,metric,out,caps
import itertools
def calc(rule,days,budget,peak,event):
 lp=em.LP();K=lp.var((3,5),hi=em.CAPMAX,cost=em.ANCHOR)
 t=lp.var(1,hi=peak+1.e-7)[0];q=lp.var(1)[0]
 for d in days:
  a=d==em.ANCH
  u,_,_=sy.add_day(lp,K,d,'econ' if a else 'check',weight=int(a),reserve=a,emcap=350 if a else None,rho=.02 if a else 0,budget=None)
  metric(lp,u[:,1:] if a else u,rule,t)
  if event is not None and d!=event:continue
  u,_,_=sy.add_day(lp,K,d,'check',budget=None)
  metric(lp,u,'GC',q)
 cost=np.concatenate(lp.c)
 lp.rows([(i,cost[i]) for i in np.flatnonzero(cost)],budget+1e-7)
 obj=np.zeros(lp.n);obj[q]=1;lp.c=[obj];r=lp.solve()
 assert lp.last_residual<1e-6
 return float(r.fun),lp.last_residual
rows=[]
for rule in ['PE','GE','PC','GC']:
 x=json.loads((out/f'{rule}_2.json').read_text())
 a=pd.read_csv(out/f'{rule}_2.csv');failed=a.loc[(a['sample']=='train')&(a.grade>1.000005),'date'].tolist()
 dates=[em.ANCH]+[int(np.where(em.DATES==d)[0][0]) for d in x['active']]
 for d in ['joint']+failed:
  event=None if d=='joint' else int(np.where(em.DATES==d)[0][0])
  # Separate second dispatch only on target date in the date-by-date test.
  group=dates if event is None else list(dict.fromkeys(dates+[event]))
  mn,err=calc(rule,group,caps[2],x['peak'],event)
  rows.append([rule,d,x['peak'],mn,err])
df=pd.DataFrame(rows,columns='rule date optimum lower_bound residual'.split())
print(df);df.to_csv('r31/optimal_ties.csv',index=False)
