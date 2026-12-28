"""Collect the two IJEPES issue-date title searches or process cached API responses."""
from pathlib import Path
import csv,re,json,sys,collections,urllib.request
folder=Path(__file__).resolve().parents[1]/'Review'
base='https://api.crossref.org/journals/0142-0615/works?filter=from-pub-date:2024-01-01,until-pub-date:2026-12-31,type:journal-article&query.title={}&rows=300&select=DOI,title,published,volume'
r={}
for k,name in [('microgrid','micro'),('microgrids','plural')]:
 d=json.loads((Path(sys.argv[1])/(name+'.json')).read_text()) if len(sys.argv)>1 else json.load(urllib.request.urlopen(base.format(k),timeout=90))
 m=d['message'];assert len(m['items'])==m['total-results']
 for a in m['items']:
  doi=a['DOI'].lower();t=a['title'][0].strip()
  if not (doi.startswith('10.1016/j.ijepes.') and 'microgrid' in t.lower()):continue
  excluded=re.match(r'^(guest editorial|corrigendum|retraction notice|retracted|erratum|withdrawn)',t,re.I)
  r[doi]=[a['published']['date-parts'][0][0],a.get('volume',''),'https://doi.org/'+doi,t,int(bool(re.search('[?？]',t))),excluded[1] if excluded else '']
with (folder/'IJEPES_titles.csv').open('w',newline='',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow(['Crossref year','volume','DOI URL','title','question mark','excluded record type']);w.writerows(sorted(r.values()))
for yy in (2024,2025,2026,None):
 s=[a for a in r.values() if (yy==None or a[0]==yy) and not a[-1]]
 print(yy,'n',len(s),'question marks',sum(a[4] for a in s),'planning',sum(bool(re.search(r'\bplanning\b',a[3],re.I)) for a in s))
 print('possible', [a[3][:75] for a in s if re.search(r'^(when|why|where|how|what|which|who|can|does|do|are|is|will|would|could|should|may|has|have|did|was|were)\b',a[3],re.I)])
