"""Independent physical lower bounds for the three isolated dates and transfer of frozen shares."""
from annual32 import *
from itertools import product
def physics():
 rows=[]
 for r,site,day in product(['PC','GC'],range(3),['2019-01-15','2019-01-16','2019-01-17','2019-01-24']):
  d=int(np.where(em.DATES==day)[0][0]);i=site
  plan=json.loads((out/f'ann_{r}.json').read_text());k=np.array(plan['K'])
  b=dp.B['G'][i];s=annual.scenarios[4];I=annual.ts[4]
  demand=.60*annual.L[d,i,I]*s['load'];renew=annual.R[d,i,I]*s['res']
  c=.35*k[i,0];st=.76*k[i,3]
  # For any subinterval within isolation, even full power and no heat pump still leave this deficit.
  gaps=[(max(0,(demand[a:q]-renew[a:q]-c).sum()-min(st,.5*(q-a)*k[i,3])),a,q) for a in range(6) for q in range(a+1,7)]
  gap,a,q=max(gaps)
  tail=gap*min(1.,weights[3]/.1)
  lp=em.LP();K=lp.var(k.shape,lo=k,hi=k);U,X,V=annual.add_day(lp,K,d,'check',budget=None)
  cv=lp.var(1,cost=1)[0];lp.cvar(U[i:i+1],weights,limit=0,target=cv)
  sol=lp.solve()
  assert sol.fun>=tail-1e-6
  rows.append([r,day,i+1,b,I[a],I[q-1],demand[a:q].sum(),renew[a:q].sum(),c*(q-a),min(st,.5*(q-a)*k[i,3]),gap,tail,tail/b,sol.fun,sol.fun/b,sol.x[U[i,3]],lp.last_residual])
 df=pd.DataFrame(rows,columns='rule date site budget first last critical renewable chp battery uncovered risk_lb ratio_lb site_risk site_ratio isolated_ens residual'.split())
 df.to_csv(out/'mechanism.csv',index=False)
 print(df[df.site==2].T,flush=True)
def frozen():
 z=json.loads(Path('analysis26/joint.json').read_text())
 b=json.loads(Path('analysis26/share_P_train.json').read_text())[-1]['b']
 items={'frozen':(base('P')['K'],b),'joint':(z['K'],z['budgets'])}
 (out/'common.json').write_text(json.dumps(items,indent=2))
 rows=[]
 for item,(k,b) in items.items():
  for tag,ds in [('train',em.TRAIN),('later',em.TEST),('2017',early)]:
   for d in ds:
    rate=oracle(np.array(k),d,'GC',plain,np.array(b))
    rows.append([item,tag,str(em.DATES[d]),rate])
   print('frozen',item,tag,sum(e[3]>1+tol for e in rows if e[0]==item and e[1]==tag),flush=True)
 pd.DataFrame(rows,columns='case sample date ratio'.split()).to_csv(out/'frozen.csv',index=False)
if __name__=='__main__':
 physics()
 frozen()
