from pathlib import Path
import subprocess as sp,re,json,hashlib,concurrent.futures,sys
if not __debug__: sys.exit("Ejecuta sin -O para activar las comprobaciones.")
from xml.etree import ElementTree as el
base=Path('dist/studium')
checks=[]
def verify(row):
 f=Path(row['file'])
 assert row['status']=='COMPILED' and hashlib.sha256(f.read_bytes()).hexdigest()==row['sha256']
 a={item['path']:item['sha256'] for item in row['inputs']}
 for n in ('cover','typography','editorial'):
  k='shared/latex/studium-'+n+'.tex'
  assert a[k]==hashlib.sha256(Path(k).read_bytes()).hexdigest()
 sp.run(['qpdf','--check',str(f)],check=True,stdout=sp.DEVNULL)
 data=sp.check_output(['pdftotext','-bbox',str(f),'-'])
 pages=el.fromstring(re.sub(rb'[\x00-\x08\x0B\x0C\x0E-\x1F]', b' ',data)).findall('.//{*}page')
 issues=[]
 for j,p in enumerate(pages,1):
  w=p.findall('{*}word')
  if not w:issues.append((j,'empty'))
  if any(float(t.attrib['xMin']) < -1 or float(t.attrib['xMax'])>float(p.attrib['width'])+1 or float(t.attrib['yMin']) < -1 or float(t.attrib['yMax'])>float(p.attrib['height'])+1 for t in w):issues.append((j,'bounds'))
  if any('\ufffd' in str(t.text) for t in w):issues.append((j,'encoding'))
  if j==1:assert 'STUDIUM' in ' '.join(str(t.text) for t in w).upper(),f
 print(f.name,len(pages),issues[:5],flush=True)
 return dict(file=str(f),pages=len(pages),sha256=row['sha256'],issues=issues)
for b in sorted(base.glob('*/build-report.json')):
 q=json.loads(b.read_text());assert q['status']=='compiled'
 checks.extend(q['documents'])
assert len(checks)==21
with concurrent.futures.ThreadPoolExecutor(4) as ex:done=list(ex.map(verify,checks))
(base/'quality.json').write_text(json.dumps(done,indent=2))
print('Total',sum(x['pages'] for x in done))
assert all(not x['issues'] for x in done)
