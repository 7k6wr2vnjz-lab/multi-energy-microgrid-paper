"""Typeset review PDFs locally from editable Office documents with Pandoc and Typst."""
from pathlib import Path
import sys,subprocess,typst,re,os,shutil
V=Path(os.environ['V']).resolve();pdc=shutil.which('pandoc') or str(Path(os.environ['PYTHONPATH'])/'pypandoc/files/pandoc')
base=Path('../proof28').resolve()
for name in ['IJEPES_v28','IJEPES_v28_CN','IJEPES_v28_Supplement']:
 if sys.argv[1:] and name not in sys.argv:continue
 folder=base/name;folder.mkdir(exist_ok=True,parents=True);os.chdir(folder)
 subprocess.run([pdc,str(V/(name+'.docx')),'--extract-media=media','-t','typst','--wrap=none','-o','orig.typ'],check=True)
 src=Path('orig.typ').read_text().strip()
 cn=name.endswith('_CN');supp='Supplement' in name
 head='''#set page(paper:"a4",margin:(x:19mm,top:19mm,bottom:18mm), numbering:"1 / 1",number-align: center,
 header:context {if counter(page).get().first()>1 {set text(size:8pt,fill:rgb("426074")); [Capacity planning with zonal risk limits #h(1fr) '''+('Supplementary material' if supp else '研究组中文对照稿' if cn else 'Research article')+'''];line(length:100%,stroke:0.4pt+rgb("a3bcc1"))}})
#set text(font:("Times New Roman","Songti SC","Arial Unicode MS","Libertinus Serif"),size:10.6pt,fill:rgb("142635"))
#set par(leading:0.48em,spacing:0.64em,justify:true)
#show heading: set text(font:("Arial","Songti SC"),weight:"bold",fill:rgb("173c54"))
#show heading.where(level:1): set text(size:13pt)
#show heading.where(level:2): set text(size:11pt)
#show heading: set block(above:11pt,below:5pt)
#show figure: set block(breakable:true,above:5pt,below:6pt)
#show table: set text(size:8.1pt,font:("Times New Roman","Songti SC","Arial Unicode MS"))
#set table(inset: (x:2.5pt,y:3pt), stroke:none, fill:(_,y)=>if y==0 {rgb("dce9ed")}else if calc.odd(y){rgb("f4f7f8")})
#show table.cell.where(y:0): set text(weight:"bold")
#show math.equation: set text(size:9.6pt)
#set figure(gap:4pt)
'''
 src=src.replace('table.hline(),','').replace('\\1. ','1. ').replace('\\2. ','2. ')
 src=re.sub(r'^<[^>\n]+>\n','',src,flags=re.M)
 pars=src.split('\n\n');out=[];refs=False
 for j,s in enumerate(pars):
  s=s.strip()
  if not s:continue
  if j==0:s='#block(below:8pt)[#text(size:16pt,weight:"bold",fill:rgb("123b54"))['+s+']]'
  elif s.startswith('#box(image'):
   out.append('#block(breakable:false,above:7pt,below:7pt)[#align(center)['+re.sub(r', height: [0-9.]+in, width: [0-9.]+in',', width: '+('94%' if supp else '96%'),s)+']')
   continue
  elif out and out[-1].startswith('#block(breakable:false,above:7pt') and not out[-1].endswith(']]\n]'):
   out[-1]+='\n#block(above:3pt)[#set par(justify:false);#text(size:8.8pt)['+s+']]\n]';continue
  elif s.startswith('$') and re.search(r'\$\s*\([\w.]+\)$',s):
   eq,n=s.rsplit('$',1);s='#block(breakable:false)[#grid(columns:(1fr,32pt),align:(center+horizon,right+horizon),[\u0024 '+eq[1:]+' \u0024],['+n+'])]'
  elif re.match(r'^(#strong\[)?(Table |表 )',s):
   s='#block(sticky:true,below:2pt)[#text(size:9pt,weight:"bold")['+s+']]'
  elif s.startswith('#figure('):
   s=s.replace('#figure(\n  align(center)[#table(', '#align(center)[#table(').replace(')]\n  , kind: table\n  ',')]'+'\n').rstrip()
   if s.endswith(']\n)'):s=s[:-2]
   if not supp:s='#block(breakable:false)['+s+']'
  elif re.match(r'^(=+ )?(#strong\[)?(References|参考文献)',s):
   refs=True;s+='#parbreak()\n#set text(size:9pt)\n#set par(justify:false,leading:.35em,spacing:.43em)'
  if refs:s=re.sub(r'(https?://[^\s]+)',lambda m:m[0].replace('/','/\u200b'),s)
  out.append(s)
 content=head+'\n\n'.join(out)
 Path('proof.typ').write_text(content)
 try:
  pdf,w=typst.compile_with_warnings('proof.typ')
  print(name,len(pdf),str(w)[:220],flush=True);(V/(name+'.pdf')).write_bytes(pdf)
 except Exception as e:print(getattr(e,'diagnostic',repr(e))[:1200],flush=True)
