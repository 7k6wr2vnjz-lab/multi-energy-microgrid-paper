from pathlib import Path
from zipfile import ZipFile
from docx import Document
import csv, re,collections,pymupdf as fitz
base=Path(__file__).resolve().parents[1]
def rows(p):
 with (base/p).open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))
def data(num):return rows('Artwork/source_data/fig'+num+'.csv')
def doc(name=''):return Document(base/('IJEPES_v28'+name+'.docx'))
d=doc();p=d.paragraphs;title=p[0].text;ab=p[4].text
assert title==doc('_Supplement').paragraphs[1].text and title in Document(base/'Ancillary/IJEPES_v28_Cover_Letter.docx').paragraphs[1].text
assert title==d.core_properties.title
for a in base.rglob('*.docx'):
 with ZipFile(a) as z:
  cnt=' '.join(z.read(n).decode() for n in z.namelist() if n.endswith('xml'))
  for q in ['When does aggregate','何时会掩盖','Planning questions','Two winter days can']:assert q not in cnt
for suffix in ['', '_CN', '_Supplement']:
 pdf=fitz.open(base/f'IJEPES_v28{suffix}.pdf')
 normal=lambda s:re.sub(r'[\s\u00ad]+','',s)
 assert normal(doc('_CN').paragraphs[0].text if suffix=='_CN' else title) in normal(pdf[0].get_text())
print('Title consistent across front pages, English metadata, supplement and letter.')
for suffix in ['', '_CN']:
 text=' '.join(t.text for t in doc(suffix).paragraphs[6:20])
 assert not re.search('[?？]',text)
 cited=set()
 for a,b in re.findall(r'(\d+)(?:[–-](\d+))?',','.join(re.findall(r'\[([\d ,–-]+)\]',text))):cited.update(range(int(a),int(b or a)+1))
 assert cited==set(range(1,48)),cited
print('Introduction citations 1–47 present in both languages.')
a=data('01')[0]
assert a['n']=='359' and round(float(a['A']),3)==round(float(a['B']),3)==2 and round(float(a['C']),3)==3.581
print('Minimum budget: 2 vs 3.581 kWh. Planning days: 359.')
tab=d.tables[3].rows
pool,grad=map(lambda row: [x.text for x in row.cells],[tab[1],tab[4]])
premium=100*(float(grad[2])/float(pool[2])-1)
assert [pool[1],grad[1]]==['POOL','GRAD'] and round(premium,2)==0.64
print('Objective:',pool[2],grad[2],round(premium,5),'%')
replay={k:next(r for r in data('10a') if r['investment']==k and r['test']=='GRAD') for k in ['POOL','GRAD']}
assert replay['POOL']['failures']==pool[-1]=='8' and replay['GRAD']['failures']==grad[-1]=='0' and all(z['n']=='302' for z in replay.values())
print('Graded test over 302 days: 8 vs 0 failures.')
extra=[x for x in data('GA') if x['set']=='All']
assert len(extra)==900 and sum(x['P']=='pass' for x in extra)==895 and all(r['P']==r['G'] for r in extra)
print('Same 895 passes over 900 additional window/disturbance pairs.')
for k,h in [('POOL',39),('GRAD',53)]:
 z={int(r['hours']):float(r['ratio']) for r in data('08') if r['investment']==k and r['rule']=='GRAD'}
 assert min(i for i,x in z.items() if x>1.000005)==h
 print(k,'first violation under graded limits',h,'hours')
for n in ['359','2 kWh','3.581','0.64%','302','895','900','39','52']:assert n in ab and n in doc('_CN').paragraphs[4].text
t=rows('Review/IJEPES_titles.csv');s=[x for x in t if not x['excluded record type']]
assert len({r['DOI URL']for r in t})==len(t)==256 and len(s)==251 and not any(re.search('[?？]',a['title'])for a in s)
print('Crossref title sample:',collections.Counter(x['Crossref year']for x in s),'without question marks.')
print('Abstract word count',len(ab.split()),'Highlights characters',[len(p.text)for p in Document(base/'Ancillary/IJEPES_v28_Highlights.docx').paragraphs])
