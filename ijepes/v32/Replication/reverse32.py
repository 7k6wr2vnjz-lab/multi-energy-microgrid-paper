"""Lower bound the pooled risk of any zonal optimum if priority is retained on the planning set."""
from annual32 import model,cap,em,np,json,pd,out
def reverse():
    r=[]
    for key in ['GC','GE']:
        z=json.loads((out/('ann_'+key+'.json')).read_text())
        d=int(np.where(em.DATES=='2019-01-24')[0][0])
        for rule in ['PC','PE']:
            k,c,t,q,err=model(z['active'],key,cap+1.e-5,[d],z['t'],evaluation=rule)
            print(key,rule,em.DATES[d],q,c,t,err,flush=True)
            r.append([key,rule,em.DATES[d],q,c,t,err])
    pd.DataFrame(r,columns='plan rule date lower_bound cost relaxed_risk error'.split()).to_csv(out/'reverse.csv',index=False)
if __name__=='__main__':reverse()
