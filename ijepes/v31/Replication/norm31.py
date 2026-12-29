"""Check corrected grid injections and create heat-only exclusion records ahead of the LP sweep."""
from phase31 import *
normal=[]
for ev,p in [(e,p) for e in [19,21,23,25] for p in 'PG']:
 base=connected(ev,p)
 k=mats[p];prof=profile(ev,0,96,False);lp,ix=lp0(k,ev);fu=ix['f']
 lp.rows([(ix['u'],1)],0);lp.rows([(fu,-1)],-.10*k[:,0,None])
 a=prof[2]*1.15/.45
 bound=.5*k[:,0,None]+np.minimum(a[:,np.maximum(np.arange(96)-1,0)],a[:,np.minimum(np.arange(96)+1,95)])
 lp.rows([(fu,1)],bound)
 c=np.zeros(lp.n);c[ix['q'].ravel()]=1;lp.c=[c];r,e=solve(lp)
 x={key:r.x[z] for key,z in ix.items()}
 assert np.max(abs(x['f']-base))<1e-6
 pf,s=g.runpf(x,*prof)
 P=x['p']+s.delta_kw.to_numpy()
 Q=((prof[0]-x['u']-x['o'])*v.qratio[:,None]).sum(0)-x['Qh'].sum(0)-x['Qc'].sum(0)+s.delta_kvar.to_numpy()
 assert P.min()>=-1.e-6 and P.max()<=5000.000001 and np.max(abs(Q))<=3000.000001
 normal.append(dict(event=ev,plan=p,pmin=P.min(),pmax=P.max(),qabs=abs(Q).max(),vmin=pf.ac_min.min(),vmax=pf.ac_max.max(),loading=pf.max_loading.max(),residual=pf.residual.max()))
 print(normal[-1],flush=True)
pd.DataFrame(normal).to_csv('r31/grid.csv',index=False)
