"""Daily network and a physical energy hub. All marks are editable vector primitives."""
from _style import *
from matplotlib.path import Path as Curve
q=read('02').value.values
assert np.allclose(q,[20,4,.35,.45,.9,3,.6,.4])
f=fig(4.24);a=f.add_axes([0,0,1,1]);a.set(xlim=(0,720),ylim=(422,0));a.axis('off')
gas='#775486';E='#11699E';H='#BE501C';eg='#DEEFF8';hg='#FBE7D9';fg='#E9E0EF'
def l(pts,c=NAV,w=1,ls='-',z=2):
 a.plot(*zip(*pts),lw=w,color=c,linestyle=ls,solid_capstyle='round',solid_joinstyle='round',zorder=z)
def t(x,y,s,c=NAV,size=8,weight='normal',ha='center'):
 a.text(x,y,s,fontsize=size,color=c,weight=weight,ha=ha,va='center',zorder=8)
def rect(x,y,w,h,fc=WH,ec=NAV,lw=.95,z=4,r=0):
 a.add_patch(pat.FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',facecolor=fc,edgecolor=ec,lw=lw,zorder=z))
def circ(x,y,r,fc=WH,ec=NAV,w=1,z=5):
 a.add_patch(pat.Circle((x,y),r,fc=fc,ec=ec,lw=w,zorder=z))
def poly(pts,fc,ec=NAV,w=.85,z=4):a.add_patch(pat.Polygon(pts,closed=True,fc=fc,ec=ec,lw=w,joinstyle='round',zorder=z))
def arrow(x,y,X,Y,c=E,two=False,lw=1.35):
 a.add_patch(pat.FancyArrowPatch((x,y),(X,Y),arrowstyle='<|-|>' if two else '-|>',lw=lw,mutation_scale=8.5,shrinkA=0,shrinkB=0,color=c,zorder=3))
def dot(x,y,c=E):circ(x,y,2.45,c,c,0,6)
def breaker(x,y,opened,vert=False):
 def pt(dx,dy):return (x-dy,y+dx) if vert else (x+dx,y+dy)
 l([pt(-6,0),pt(6,0)],WH,3, z=3)
 c=OR if opened else E
 l([pt(-6,0),pt(5,-7) if opened else pt(6,0)],c,1.35,z=5)
 for d in [-6,6]:circ(*pt(d,0),1.75,WH,c,.9,6)
def pylon(x,y):
 for s in [-1,1]:
  l([(x+s*9,y+14),(x+s*3,y-3),(x,y-16)],E,1.1)
  l([(x+s*5,y+7),(x-s*8,y+14)],E,.7)
 l([(x-13,y-2),(x,y-7),(x+13,y-2),(x-13,y-2)],E,.9)
 l([(x-9,y-9),(x,y-13),(x+9,y-9),(x-9,y-9)],E,.9)
 l([(x-3,y-2),(x+5,y+7),(x-5,y+7),(x+3,y-2)],E,.6)
def pv(x,y):
 l([(x,y-12),(x,y+11),(x-10,y+11),(x+10,y+11)],NAV,.9)
 poly([(x-12,y-12),(x+17,y-12),(x+12,y+5),(x-17,y+5)],'#417DA4')
 for d in [0,1,2]:l([(x-5+7*d,y-12),(x-10+7*d,y+5)],WH,.6,z=5)
 l([(x-14,y-4),(x+14,y-4)],WH,.6,z=5)
 x+=26;l([(x,y-8),(x-1,y+11),(x+1,y+11),(x,y-8)],NAV,1)
 for j in range(3):
  m=2*np.pi*j/3-.25;u,v=np.cos(m),np.sin(m)
  poly([(x,y-8),(x+u*5-v*1.7,y-8+v*5+u*1.7),(x+u*12,y-8+v*12)],E,E,.6)
 circ(x,y-8,1.6,WH,E,.75)
def tank(x,y):
 rect(x-12,y-13,24,27,hg,H,.9,r=3)
 for h,fc in [(13,'#F3BD97'),(-12,'#FFF6EF')]:a.add_patch(pat.Ellipse((x,y+h),23.8,6,facecolor=fc,edgecolor=H,lw=.85,zorder=5))
 l([(x-12,y-12),(x-12,y+13)],H,.8,z=6);l([(x+12,y-12),(x+12,y+13)],H,.8,z=6)
 l([(x-17,y-5),(x+6,y-5),(x-6,y),(x+6,y+5),(x-6,y+8),(x+17,y+8)],H,1.05,z=7)
def building(x,y,c,fill):
 rect(x-16,y-3,32,16,fill,c)
 rect(x-8,y-16,16,29,WH,c)
 l([(x-4,y-9),(x+4,y-9)],c,1.65,z=5);l([(x,y-13),(x,y-5)],c,1.65,z=5)
 for xx in [-12,12,-4,4]:
  for yy in [1,6]:rect(x+xx-1.1,y+yy,2.2,2,c,c,0,6)
 rect(x-2,y+9,4,4,c,c,0,6)
def switching(y,opened):
 xs=[30,110,190];col=SL if opened else E
 l([(15,y),(205,y)],col,2)
 for i,x in enumerate(xs):
  l([(x,y),(x,y+94)],col,1.1);dot(x,y,col);breaker(x,y+17,opened,True)
  rect(x-19,y+35,38,24,WH if opened else eg,E,1,5,4);t(x,y+47,f'MG {i+1}',NAV,7.8,'bold')
  dot(x,y+70,col)
 l([(30,y+70),(190,y+70)],col,1.1);breaker(70,y+70,opened);breaker(150,y+70,opened)
 l([(30,y+70),(30,y+94),(190,y+94),(190,y+70)],col,1.1)
 l([(110,y+73),(110,y+91)],WH,2.8,z=4)
 breaker(110,y+94,opened)
t(7,14,'A',TE,10.2,'bold','left');t(28,14,'Three microgrids',NAV,9.6,'bold','left')
t(241,14,'B',TE,10.2,'bold','left');t(263,14,'Power and heat flows within each microgrid',NAV,9.6,'bold','left')
l([(225,5),(225,412)],LT,.7)
t(110,47,'Grid-connected operation',NAV,8.5,'bold');t(110,69,'Utility supply',E)
switching(81,False)
t(110,196,'20 kW per grid connection',SL);t(110,211,'4 kW per tie in either direction',SL)
l([(12,226),(207,226)],LT,.7)
t(110,246,'Isolated outage',NAV,8.5,'bold');t(110,267,'Utility disconnected',SL)
switching(279,True)
t(110,399,'All three ties open',OR,8.4,'bold')
# Horizontal electricity and heat buses with explicit ports
l([(260,111),(702,111)],E,2.4);l([(260,318),(702,318)],H,2.4)
for x in [280,393,516,654]:dot(x,111)
pylon(280,56);pv(382,58);building(516,55,E,eg)
rect(635,46,36,20,WH,E,1.1,r=2);rect(671,52,3,8,E,E,.5)
for i in range(4):rect(639+7.4*i,50,5.3,12,TE if i!=3 else eg,TE,.4)
for x,s in [(280,'Utility'),(393,'Solar and wind'),(516,'Electric loads'),(645,'Battery')]:
 t(x,83,s);arrow(x,93,x,108,E,x==645) if x!=516 else arrow(x,108,x,92,E)
t(449,130,'60% critical · 40% ordinary',SL,7.8)
t(270,130,'Electricity',E,8.3,'bold','left')
arrow(690,76,690,108,E,True);t(690,63,'Ties',E,7.8)
# shared natural gas rail
l([(266,210),(266,267),(409,267),(409,231)],gas,1.45)
arrow(266,210,295,210,gas);arrow(409,267,409,231,gas);dot(266,210,gas)
t(264,192,'Gas',gas,8.2,'bold')
# CHP engine with dual outputs
x,y=321,210
rect(x-24,y-11,32,22,eg,NAV,1.1,r=2)
for d in range(4):rect(x-21+d*7,y-16,5,9,'#A3C9DC',NAV,.75,5)
for d in [0,1,2]:l([(x-19,y+d*4-1),(x-8,y+d*4-1)],NAV,.65,z=6)
circ(x+13,y,12,WH,NAV,1.1); t(x+13,y,'G',E,8.6,'bold')
l([(294,225),(348,225)],NAV,1.4,z=5)
t(320,241,'CHP',NAV,8.4,'bold')
arrow(334,196,334,114,E);dot(334,111)
t(343,157,'0.35 f',E,8.5,'bold','left')
l([(347,211),(362,211),(362,281),(334,281)],H,1.35)
arrow(334,281,334,315,H);dot(334,318,H);t(324,296,'0.45 f',H,8.4,'bold','right')
# gas boiler
x=409;rect(x-16,190,32,39,hg,NAV,1,r=4)
rect(x-12,184,9,6,WH,NAV,.9);circ(x,211,11,WH,H,.85)
a.add_patch(pat.PathPatch(Curve([(409,219),(396,216),(412,205),(408,201),(421,216),(409,219),(409,219)],[1,4,4,4,4,4,4]),fc=H,ec='none',zorder=6))
t(409,169,'Boiler',NAV,8.4,'bold')
l([(426,210),(449,210)],H,1.35);arrow(449,210,449,315,H);dot(449,318,H)
t(441,296,'0.90 g',H,8.4,'bold','right')
# heat pump
x=528;rect(x-21,190,42,38,PALE,NAV,1,r=3)
circ(x-3,209,14,WH,NAV,.8)
for j in range(4):
 m=math.pi*j/2;u,v=math.cos(m),math.sin(m)
 a.add_patch(pat.Ellipse((x-3+u*6,209+v*6),11,5,angle=math.degrees(m)+20,fc=TE,ec='none',zorder=6))
circ(x-3,209,2,WH,NAV,.5,7)
for j in range(4):l([(542,201+4*j),(546,201+4*j)],NAV,.6,z=6)
t(517,245,'Heat pump',NAV,8.3,'bold','right');arrow(528,111,528,187,E);dot(528,111)
arrow(528,229,528,315,H);dot(528,318,H);t(535,296,'3 × h',H,8.4,'bold','left');t(537,165,'h',E,8.4,'bold','left')
t(284,202,'f',gas,8.1,'bold');t(390,256,'g',gas,8.1,'bold')
# flow key
for yy,c,s in [(178,E,'Electric power'),(209,gas,'Fuel input'),(240,H,'Heat output')]:
 arrow(594,yy,616,yy,c);t(624,yy,s,c,8,'normal','left')
t(270,338,'Heat',H,8.3,'bold','left')
for x in [371,512,655]:dot(x,318,H);arrow(x,321,x,349,H,x==655)
for dx in range(-12,13,6):rect(371+dx-2.1,357,4.2,23,hg,H,.9,r=2)
l([(353,361),(389,361)],H,1.2);l([(353,375),(389,375)],H,1.2)
for dx in [-10,0,10]:
 xx=512+dx;l([(xx,380),(xx,356)],H,.95);arrow(xx,367,xx,354,H)
tank(655,367)
for x,s in [(371,'Local heat load'),(512,'Heat rejection'),(655,'Thermal storage')]:t(x,399,s,NAV,8.2)
save(f,'02')
