from _style import *
q=read('07');t=read('07b')
f=fig(3.36);title(f,.007,'36 h outage on 9 January','A',.936);title(f,.455,'Starts meeting the limits out of nine','B',.936)
a=f.add_axes([.078,.195,.318,.585]);b=f.add_axes([.56,.199,.43,.595])
a.axhspan(1,1.40,facecolor='#F9EDE6',zorder=0);a.axhline(1,c=OR,lw=.8,ls='--')
for j,(r,name,c,m) in enumerate([('P','POOL',BL,'o'),('G','GRAD',TE,'D')]):
 v=q[q.plan==r].sort_values('start')
 assert len(v)==9 and v.ac_ok.all()
 a.plot(v.start,v.grade,color=c,marker=m,markersize=4,ls='-' if not j else '--',lw=1.3,label=name,mew=.6,mec=WH)
a.set(xlim=(-1.15,25),xticks=range(0,25,3),ylim=(.70,1.36),yticks=[.8,1,1.2,1.3],xlabel='Outage start (h)',ylabel='Maximum zonal ratio')
a.text(1,1.29,'Above limit',color=OR,fontsize=7.4)
grid(a);a.legend(ncol=2,loc='center',bbox_to_anchor=(.48,1.118))
heat=LinearSegmentedColormap.from_list('cold',['#F8EADF','#E0EAEA','#80C1B7','#006F66'])
b.set(xlim=(-.55,8.55),ylim=(8.37,-.55))
b.set_yticks([]);b.spines[:].set_visible(False);b.tick_params(length=0,pad=3)
for j,(ev,lab) in enumerate([(19,'9 Jan'),(21,'16 Jan'),(23,'23 Jan'),(25,'30 Jan')]):
 c=t[t.event==ev].sort_values('hours');assert len(c)==9
 b.text(-1.72,j*2.27+.5,lab,ha='right',va='center',fontsize=7.7,weight='bold')
 for k,policy in enumerate(['P','G']):
  y=j*2.27+k
  b.text(-.77,y,['P','G'][k],ha='right',va='center',color=[BL,TE][k],fontsize=7.8,weight='bold')
  for u,num in enumerate(c[policy+'_joint']):
   b.add_patch(pat.Rectangle((u-.50,y-.5),1,1,edgecolor=WH,lw=.7,fc=heat(num/9)))
   b.text(u,y,str(num),ha='center',va='center',color=NAV if num<8 else WH,fontsize=8.0,weight='bold')
b.set_xticks(range(9),c.hours.astype(int));b.set_xlabel('Outage duration (h)')
b.text(.5,1.108,'P   POOL          G   GRAD',ha='center',va='center',fontsize=8,transform=b.transAxes)
save(f,'07')
