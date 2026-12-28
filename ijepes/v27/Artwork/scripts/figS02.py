from _style import *
d=read('S02');f,a,b,c,e=four(['Test networks (10 members)','End-to-end time','Dispatch workload','Peak process memory'],5.12)
a.axis('off');a.set(xlim=(0,10),ylim=(0,5))
for j in [0,1]:
 u=np.arange(10)*2*np.pi/10;pt=np.array([2.1+1.72*np.sin(u),2.9+1.72*np.cos(u)]).T if not j else np.array([[7,4.5],[6,3.5],[8,3.5],[5.5,2.5],[6.5,2.5],[7.5,2.5],[8.5,2.5],[5.15,1.5],[5.8,1.5],[6.5,1.5]])
 for i in range(1,10):
  a.plot(*pt[[i,(i-1)//2 if j else i-1]].T,color=SL,lw=1)
 if j==0:a.plot(*pt[[0,9]].T,color=SL,lw=1)
 a.scatter(*pt.T,c=NAV,s=23,ec=WH,lw=.6,zorder=4);a.text(7 if j else 2.1,.12,'Radial' if j else 'Ring',ha='center',fontsize=8.5)
for k,ax,unit in [('wall_s',b,'Elapsed time (s)'),('calls',c,'Dispatch calls'),('peak_rss_mib',e,'Peak RSS (MiB)')]:
 for top,ls,m in [('ring','-','o'),('radial','--','s')]:
  if ax==c and top=='radial':continue
  for met,col in [('screen',TE),('full',BL)]:
   r=d[(d.top==top)&(d.method==met)].sort_values('n')
   ax.plot(r.n,r[k],ls=ls,marker=m,mfc=WH if top=='radial' else col,color=col,label=(top.title()+' · ' if ax!=c else '')+met)
 ax.set(xticks=[5,10,20],xlabel='Microgrids',ylabel=unit);ax.set_ylim(0,d[k].max()*1.21);grid(ax)
 if ax==b:ax.legend(loc='upper left',fontsize=7.6,handlelength=1.7,labelspacing=.32)
 if ax==c:ax.legend(loc='center right',ncol=2,handlelength=1.4)
save(f,'S02')
