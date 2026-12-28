from _style import *
f=fig(2.98);a=f.add_axes([.079,.19,.266,.575]);b=f.add_axes([.442,.19,.202,.59]);c=f.add_axes([.769,.19,.207,.59])
for x,t,m in zip([.01,.374,.688],['Peak loss ratio','Storage at MG 1','Common limits'],'ABC'):title(f,x,t,m)
d=read('10a');m=d.pivot(index='investment',columns='test',values='peak').loc[P,P].values;matrix(a,m);a.set_xlabel('Columns = evaluation rules',labelpad=8,fontsize=8.3)
r=read('10bc')
for ax,k,col,m,y,lim in [(b,'battery_member1',BL,'o','Battery (kWh)',1.6),(c,'common_max_ratio',TE,'D','Peak loss ratio',.10)]:
 ax.axvline(.5,color=SL,ls='--',lw=.8);ax.plot(r.g,r[k],color=col,marker=m,mec=WH,mew=.6,clip_on=False)
 ax.set(xlim=(0,1.05),ylim=(0,lim),xticks=[.1,.5,1],xlabel='Priority multiplier $g$',ylabel=y);grid(ax)
c.set_yticks([0,.025,.05,.075,.10],['0','0.025','0.05','0.075','0.10'])
save(f,'10')
