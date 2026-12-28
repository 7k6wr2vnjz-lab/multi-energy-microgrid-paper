from daily26 import *
def evaluate(k,d,policy):
 lp=em.LP();K=lp.var(k.shape,lo=k,hi=k)
 U,V,m=sy.add_day(lp,K,d,'oracle')
 pref={}
 for j in range(1,5):
  s=sy.scenarios[j];a=s['start']
  if a not in pref:
   L,R=sy.L[d].copy(),sy.R[d].copy();H=sy.H.copy()
   sy.L[d]*=s['load'];sy.R[d]*=s['res'];sy.H=H*s['load']
   try:pref[a]=intact(k,d,policy)[1]
   finally:sy.L[d]=L;sy.R[d]=R;sy.H=H
  lp.rows([(V[j-1,:,:a,:],1)],pref[a][:,:a,:],eq=True)
 r=lp.solve();return r.fun,lp.last_residual
if __name__=='__main__':
 k=small()[1];rows=[]
 for d in em.TEST:
  a,res=evaluate(k,d,'flat');b,r=evaluate(k,d,'tou')
  rows.append([str(em.DATES[d]),a,b,max(res,r)])
 df=pd.DataFrame(rows,columns=['date','flat','tou','residual'])
 print(df.max(),(df[['flat','tou']]>2/3+1e-6).sum())
 df.to_csv(A/'legacy.csv',index=False)
