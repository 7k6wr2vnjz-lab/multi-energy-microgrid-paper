import os,sys,math
from pathlib import Path
import numpy as np,pandas as pd
import matplotlib as mpl
mpl.use('Agg')
from matplotlib import pyplot as plt
from matplotlib import patches as pat
from matplotlib.lines import Line2D
from matplotlib.colors import LinearSegmentedColormap
SEED=42
np.random.seed(SEED)
base=Path(__file__).resolve().parent.parent
out=base/'out';out.mkdir(exist_ok=True)
NAV='#152F46';BL='#1768A1';TE='#007C72';OR='#C45220';GD='#E8AA49';VI='#77558B';SL='#526A7D';HI='#AD372C';LT='#D6E1E7';PALE='#EFF4F6';WH='#ffffff'
P=['POOL','EQ','PROP','GRAD'];cols=[BL,VI,'#A96A06',TE];marks=['o','s','^','D']
mpl.rcParams.update({'font.family':'sans-serif','font.sans-serif':['Arial','Liberation Sans','DejaVu Sans'],'mathtext.fontset':'stixsans','pdf.fonttype':42,'svg.fonttype':'none','ps.fonttype':42,'svg.hashsalt':'IJEPES27','axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':SL,'axes.labelcolor':NAV,'axes.linewidth':.65,'axes.axisbelow':True,'xtick.color':NAV,'ytick.color':NAV,'xtick.major.size':2.5,'ytick.major.size':2.5,'xtick.major.width':.6,'ytick.major.width':.6,'text.color':NAV,'axes.labelsize':9,'xtick.labelsize':8,'ytick.labelsize':8,'legend.fontsize':8,'font.size':8.5,'legend.frameon':False,'legend.borderpad':.15,'legend.handletextpad':.55,'legend.columnspacing':1.3,'lines.linewidth':1.45,'lines.markersize':4.4,'savefig.bbox':None,'axes.unicode_minus':True})
def read(name):return pd.read_csv(base/'source_data'/('fig'+name+'.csv'))
def fig(h=3):return plt.figure(figsize=(7.24,h),facecolor=WH)
def title(f,x,t,letter,y=.95):
 f.text(x,y,letter,fontsize=10.2,color=TE,fontweight='bold',va='center')
 f.text(x+.032,y,t,fontsize=9.6,color=NAV,fontweight='bold',va='center')
def grid(ax,axis='y'):ax.grid(axis=axis,lw=.55,color=LT)
def save(f,n):
 key='Graphical_Abstract' if n=='GA' else 'Figure_'+n
 f.canvas.draw();ren=f.canvas.get_renderer();box=f.bbox
 for node in f.findobj(mpl.text.Text):
  if node.get_visible() and node.get_text():
   b=node.get_window_extent(ren)
   if b.width>0 and min(b.x0,b.y0,box.x1-b.x1,box.y1-b.y1)<-1:print('BOUND',n,node.get_text()[:28],np.round(b.extents))
 for ext in ['pdf','svg','png']:
  f.savefig(out/f'{key}.{ext}',dpi=600,facecolor=WH,metadata={'Date':None} if ext=='svg' else {'CreationDate':None} if ext=='pdf' else {})
 plt.close(f)
def legend(f,items,y=.03,x=.5,n=None):
 f.legend(handles=items,loc='center',bbox_to_anchor=(x,y),ncol=n or len(items))
def item(l,c,m='o',ls='-',fc=None):return Line2D([],[],lw=1.4,color=c,marker=m,markerfacecolor=fc or c,ls=ls,label=l)
def matrix(b,m):
 for i in range(4):
  for j in range(4):
   v=m[i,j];c='#D9ECEA' if v<=1.000005 else '#FBE1C9'
   b.add_patch(pat.Rectangle((j-.5,i-.5),1,1,fc=c,ec=WH,lw=1.4))
   b.text(j,i,f'{v:.3f}' if 0 < v < .01 else f'{v:.2f}',va='center',ha='center',fontsize=8.05,color=NAV if v<=1.000005 else '#933D15',weight='bold' if i==j else 'normal')
 b.set(xlim=(-.5,3.5),ylim=(3.5,-.5));b.set_xticks(range(4),P,fontsize=7.2);b.set_yticks(range(4),P,fontsize=7.6)
 b.tick_params(length=0);b.spines[:].set_visible(False);b.xaxis.tick_top()
def four(labels,h=4.65):
 f=fig(h);aa=[]
 for i,l in enumerate(labels):
  x=(i%2)*.496;y=(i//2)*.48
  title(f,x+.01,l,'ABCD'[i],.964-y)
  aa.append(f.add_axes([x+.1,.605-y,.37,.275]))
 return f,*aa
def two(labels,h=3.12):
 f=fig(h);aa=[]
 for i,l in enumerate(labels):
  title(f,.01+.50*i,l,'AB'[i])
  aa.append(f.add_axes([.093+.5*i,.18,.382,.61]))
 return f,*aa
def three(labels):
 f=fig(2.82);aa=[]
 for i,l in enumerate(labels):
  title(f,.008+.331*i,l,'ABC'[i])
  aa.append(f.add_axes([.091+.331*i,.20,.225,.604]))
 return f,*aa
def pairbar(a,v,w,t,unit,legendon=True):
 x=np.arange(len(v))
 for j,(col,r) in enumerate([(BL,v),(TE,w)]):
  a.bar(x+(-.19,.19)[j],r,.358,color=col)
 a.set_xticks(x,t);a.set_ylabel(unit);a.set_ylim(bottom=0,top=max(max(v),max(w))*1.34);grid(a)
 if legendon:a.legend(['Base','Extended'],ncol=2,loc='upper right',fontsize=7.6,handlelength=1.1)
