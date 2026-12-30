"""Replay the two fixed annual designs using the same forecasts up to the outage.
All 14 dispatch variables and all tie flows are common up to the hour of the observed failure.
This is a service sensitivity with fixed equipment. Normal operating cost is not reoptimized.
"""
from annual32 import annual,metric,weights,em,np,pd,json,Path,out,early,ProcessPoolExecutor,sys
import inspect,textwrap,copy
src=textwrap.dedent(inspect.getsource(em.System.add_day))
assert src.count('U=[];costs=[];dispatch=[]')==1 and src.count('lo=-self.q[si],hi=self.q[si])')==1
src=src.replace('U=[];costs=[];dispatch=[]','U=[];costs=[];dispatch=[];flows=[]')
src=src.replace('lo=-self.q[si],hi=self.q[si])','lo=-self.q[si],hi=self.q[si]);flows.append(q)')
src=src.replace('return Us,V,None','return Us,V,np.array(flows)')
ns=vars(em).copy()
exec(src,ns)
sys0=copy.deepcopy(annual)
for s in sys0.scenarios:
    for a in ['res','load']:
        s[a]=np.where(np.arange(24)<s['start'],1.,s[a])
def calc(k,d,linked):
    lp=em.LP();K=lp.var(k.shape,lo=k,hi=k)
    u,x,y=ns['add_day'](sys0,lp,K,d,'econ',weight=0.,budget=None)
    if linked:
        for i,s in enumerate(sys0.scenarios[1:],1):
            h=s['start']
            for a in (x,y):
                lp.rows([(a[i,:,:h].ravel(),1),(a[0,:,:h].ravel(),-1)],eq=True)
    t=lp.var(1,cost=1)[0]
    metric(lp,u[:,1:],'GC',t)
    r=lp.solve()
    assert lp.last_residual<1e-6
    return r.fun,lp.last_residual
def replay(job):
    tag,rule,idx=job
    k=np.array(json.loads((out/f'ann_{rule}.json').read_text())['K'])
    ans=[]
    for d in idx:
        a,e1=calc(k,d,False)
        b,e2=calc(k,d,True)
        assert b>=a-1e-6
        ans.append((tag,rule,em.DATES[d],a,b,max(e1,e2)))
    return ans
if __name__=='__main__':
    jobs=[(tag,r,i) for tag,dates in [('train',em.TRAIN),('later',em.TEST),('2017',early)] for r in ('PC','GC') for i in np.array_split(dates,12)]
    with ProcessPoolExecutor(int(sys.argv[1])) as pool:ans=[row for batch in pool.map(replay,jobs) for row in batch]
    a=pd.DataFrame(ans,columns='sample rule date known shared residual'.split())
    a.to_csv(out/'prefix.csv',index=False)
    print(a.groupby(['sample','rule'])[['known','shared']].agg(['max',lambda v:sum(v>1.000005)]))
    print(a.loc[(a['sample']=='train')&(a.shared>1.000005)])
