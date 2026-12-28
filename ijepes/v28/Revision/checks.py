from pathlib import Path
from docx import Document
from docx.oxml.ns import qn
from zipfile import ZipFile
from PIL import Image
from lxml import etree
import pymupdf as fitz,hashlib,re
v=Path(__file__).resolve().parents[1];old=v.parent/'v27';w=v/'Artwork/out'
print('Artwork inventory')
for ext in ['pdf','png','svg']:assert len(list(w.glob('*.'+ext)))==24
for p in sorted(w.glob('*.pdf')):
 d=fitz.open(p);page=d[0];fonts=page.get_fonts();assert not page.get_images() and not any(f[2]=='Type3' for f in fonts)
 assert all(d.extract_font(f[0])[3] for f in fonts)
 with Image.open(p.with_suffix('.png')) as im:assert min(im.info['dpi'])>599
 assert '<text' in p.with_suffix('.svg').read_text()
 print(p.name,'vector, embedded fonts, SVG text, 600 dpi')
 if p.stem=='Figure_02':page.get_pixmap(matrix=fitz.Matrix(2.4,2.4)).save(v/'Review/Figure_02_preview.png')
for suf,n in [('',10),('_CN',10),('_Supplement',13)]:
 pre='S' if n==13 else ''
 d=Document(v/('IJEPES_v28'+suf+'.docx'));a=Document(old/('IJEPES_v27'+suf+'.docx'))
 math=lambda doc:[x.xml if hasattr(x,'xml') else etree.tostring(x) for x in doc._element.xpath('.//m:oMath')]
 tab=lambda doc:[[c.text for row in t.rows for c in row.cells] for t in doc.tables]
 print('Word',suf,len(math(d)),'math',len(d.tables),'tables',len(d.inline_shapes),'pictures')
 assert math(a)==math(d) and tab(a)==tab(d)
 if suf=='':
  print('Abstract words',len(d.paragraphs[4].text.split()))
  assert len(d.paragraphs[4].text.split())<=250
  refs=lambda doc:[p.text for p in doc.paragraphs][[p.text for p in doc.paragraphs].index('References')+1:]
  assert refs(a)==refs(d)
  print('Same references',len(refs(d)))
  caps=[p.text for p in d.paragraphs if p.text.startswith('Fig. ')]
  assert caps==[p.text for p in Document(v/'Ancillary/IJEPES_v28_Figure_Captions.docx').paragraphs][:10]
 images=d._element.xpath('.//a:blip')
 assert len(images)==n
 for j,r in enumerate(images,1):assert d.part.related_parts[r.get(qn('r:embed'))].blob==(w/f'Figure_{pre}{j:02d}.png').read_bytes()
 pdf=fitz.open(v/('IJEPES_v28'+suf+'.pdf'));figs=[]
 for j,page in enumerate(pdf):
  t=page.get_text()
  assert '�' not in t
  assert not any(x[0]<34 or x[2]>563 for x in page.get_text('blocks'))
  if page.get_images():figs.append((j+1,len(page.get_images()), re.findall('(?:Fig\\. |图\\s*)S?\\d+',t)[:5]))
 print('PDF',len(pdf),'pages, figure pages',figs)
 assert sum(k[1] for k in figs)==n
for f in v.rglob('*.docx'):
 with ZipFile(f) as z:assert not z.testzip()
print('All checks passed')
