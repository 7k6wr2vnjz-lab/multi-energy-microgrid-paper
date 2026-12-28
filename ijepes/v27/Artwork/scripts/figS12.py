from _style import *
d=read('S12');f,a,b,c=three(['Exact dispatch calls','Recourse blocks','Master variables'])
for x,k in zip([a,b,c],['exact_calls','blocks','variables']):
 q=d[k];r=x.bar([0,1,2],q,color=[SL,BL,TE],width=.67);x.set_ylim(0,max(q)*1.26);grid(x)
 x.set_xticks(range(3),['Seq.','Rank','EB']);x.bar_label(r,labels=[f'{v:,}' for v in q],padding=3,fontsize=7.8)
 if k=='variables':x.set_yticks([0,50000,100000,150000],['0','50k','100k','150k'])
save(f,'S12')
