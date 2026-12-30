"""Evaluate both matched capacity vectors using each of the four service objectives."""
from annual32 import oracle,em,np,pd,json,out,ProcessPoolExecutor,sys
def job(keys):
    pol,rule,dates=keys
    K=np.array(json.loads((out/('ann_'+pol+'.json')).read_text())['K'])
    return [(pol,rule,em.DATES[d],oracle(K,d,rule)) for d in dates]
if __name__=='__main__':
    jobs=[(pol,r,b) for pol in ['PC','GC'] for r in ['PC','PE','GC','GE'] for b in np.array_split(em.TRAIN,8)]
    with ProcessPoolExecutor(int(sys.argv[1])) as p:
        a=pd.DataFrame([v for b in p.map(job,jobs) for v in b],columns=['plan','rule','date','ratio'])
    a.to_csv(out/'cross.csv',index=False)
    ix=a.groupby(['plan','rule']).ratio.idxmax()
    print(a.loc[ix].to_string(index=False))
