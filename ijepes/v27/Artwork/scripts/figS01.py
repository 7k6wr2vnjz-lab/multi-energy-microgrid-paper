from _style import *
d=read('S01a');r=read('S01b');f=fig(3.18)
a=f.add_axes([.087,.17,.379,.66]);title(f,.01,'French demand on 7 July 2020','A')
a.plot(d.hour,d.GW,c=BL,marker='o',ms=3);a.scatter(17,49.208,marker='D',c=TE,s=25,zorder=4);a.axvspan(16,22,fc=PALE,zorder=-2)
a.text(15.7,155,'OPSD  158 GW',ha='right',color=BL,weight='bold')
a.annotate('RTE  49.208 GW',xy=(17,49.208),xytext=(4,90),arrowprops=dict(arrowstyle='-',lw=.75,color=TE),color=TE)
a.set(ylim=(0,177),xlim=(0,23),xticks=[0,6,12,17,23],xlabel='Hour (UTC)',ylabel='Load (GW)');grid(a)
for i,(k,lim,s) in enumerate([('soc',122,'Pre-outage state of charge (%)'),('failures',360,'Days above the member limit (of 302)')]):
 b=f.add_axes([.614,.612-.45*i,.36,.212]);title(f,.514,s,'BC'[i],.95-.45*i)
 b.barh([1,0],r[k],color=[TE,SL],height=.59);b.set_yticks([1,0],r.price);b.set_xlim(0,lim);grid(b,'x')
 b.set_xticks([0,25,50,75,100] if i==0 else [0,100,200,300])
 for j,v in enumerate(r[k]):b.text(v+lim*.025,1-j,('%d'%v if i else '%.1f%%'%v),va='center',fontsize=8)
save(f,'S01')
