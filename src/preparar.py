from pathlib import Path
import xlrd,zipfile,json,datetime as dt,hashlib,subprocess,statistics
D={}; seen=set(); hashes={}
Path('raw').mkdir(exist_ok=True)
for m,mes in enumerate('enero febrero marzo abril mayo junio julio agosto septiembre octubre'.split(),1):
 f=Path('raw')/f'DatosValidados_{mes}2026.zip'
 if not f.exists(): subprocess.run(['curl','-fsSL','https://siata.gov.co/IDEAM/'+f.name,'-o',str(f)],check=True)
 hashes[f.name]=hashlib.sha256(f.read_bytes()).hexdigest()
 z=zipfile.ZipFile(f)
 assert not z.testzip()
 for n in z.namelist():
  if 'PM2.5_' not in n:continue
  s=xlrd.open_workbook(file_contents=z.read(n)).sheet_by_index(0)
  for i in range(1,s.nrows):
   k,var,u,t,end,mod,v,code=s.row_values(i)
   d=dt.datetime.strptime(t,'%d/%m/%Y %I:%M:%S %p')
   h=(d.timetuple().tm_yday-1)*24+d.hour
   assert d.month==m and d.year==2026 and (k,h) not in seen and var=='PM2.5' and u=='ug/m3' and (v=='null' or v>=0),(k,t,v)
   seen.add((k,h))
   if k not in D:D[k]=[None]*7296
   D[k][h]=None if v=='null' else v
print(len(seen),len(D),sum(a.count(None) for a in D.values()),sorted(D))
Path('datos.json').write_text(json.dumps(D,separators=(',',':')))
Path('huellas.json').write_text(json.dumps(hashes,indent=2))
