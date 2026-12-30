"""An optimistic loss bound for a single-zone island under the fixed feeder investments."""
from hold32 import where,edges,profile,v,f,g,mats,np,pd,O
import networkx as nx, json
def evaluate():
    a=pd.read_csv(O/'holdout.csv')
    index=['branch','event','date','start','hours']
    pairs=a.pivot(index=index,columns='plan',values='passed').reset_index()
    delta=(mats['G'][:,0]-mats['P'][:,0]).sum()
    limits=g.p.B0
    upper=json.loads((O/'expansion.json').read_text())['expansion']['extra_input']
    assert upper<1.63 and delta<1.63
    delta=1.63
    results=[]
    for j,z in zip(edges,[3,4]):
        where(j)
        branch='-'.join(v.edges[j])
        grid=v.G.copy()
        grid.remove_edge(*v.edges[j])
        nodes=next(comp for comp in nx.connected_components(grid) if len(comp)<len(v.zone)/2)
        mask=v.zone==z
        assert nodes=={bus for bus,i in v.idx.items() if mask[i]}
        assert [k for k,h in enumerate(v.hubs) if h in nodes]==[z]
        k=mats['P'][z,0]
        for event,b in pairs[pairs.branch==branch].groupby('event'):
            load,renew,*_=profile(event,0,90)
            net=(.6*load[mask]-renew[mask]).sum(0)
            for row in b.itertuples():
                s,h=row.start,row.hours
                def loss(kw):
                    return np.maximum(net[s:s+h]-.35*.60*kw,0.).sum()
                # A necessary input rating ignoring losses, ordinary load and voltage limits.
                lo,hi=0.,float(net.max())/.21+1
                for _ in range(50):
                    mid=(lo+hi)/2
                    if loss(mid)>limits[z]:lo=mid
                    else:hi=mid
                q=dict(branch=branch,zone=z+1,date=row.date,start=s,hours=h,P=row.P,G=row.G,
                       allowance=limits[z],P_kW=k,added_kW=delta,G_kW=mats['G'][z,0],minimum_kW=hi,
                       P_loss=loss(k),expanded_loss=loss(k+delta),G_loss=loss(mats['G'][z,0]))
                assert (not row.G or q['G_loss']<=limits[z]*1.000006) and (not row.P or q['P_loss']<=limits[z]*1.000006)
                results.append(q)
    a=pd.DataFrame(results)
    a.to_csv(O/'island.csv',index=False)
    b=a[a.G & ~a.P]
    print(b.groupby('date').size())
    print(b.groupby('date').apply(lambda r: (int((r.P_loss>r.allowance*1.000005).sum()),int((r.expanded_loss>r.allowance*1.000005).sum()),(r.minimum_kW-r.P_kW).min(),(r.minimum_kW-r.P_kW).max())))
    print(b.sort_values('minimum_kW',ascending=False).head(2).to_string(index=False))
if __name__=='__main__':evaluate()
