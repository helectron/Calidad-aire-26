import json,csv,math,statistics
from pathlib import Path
def load(f):return json.loads(Path(f).read_text())
pos={}
ids='MED-PROV MED-ALTA MED-SCRI ITA-CJUS COP-CVID CAL-JOAR MED-FISC - EST-HOSP MED-ARAN ITA-CONC - - MED-BEME SAB-RAME EST-TABL BEL-FEVE MED-PBLQ - MED-SELE GIR-EPM BAR-TORR CEN-TRAF MED-CES MED-VILL'.split()
rows=sorted(r for r in csv.reader(open('fuentes/coords')) if r[-1]=='2025')
for k,(name,y,x,_) in zip(ids,rows):
 if k!='-':pos[k]=[float(x),float(y),name]
print([(k,v[2][:8]) for k,v in pos.items()])
B=[]
for f in ['barrios']+['capa'+str(i) for i in range(14,21)]:
 for feat in load('fuentes/'+f)['features']:
  p=feat['properties'];g=feat['geometry'];a=g['coordinates']
  rings=[r[0] for r in (a if g['type']=='MultiPolygon' else [a])]
  name=(p['nombre_bar']+' · '+p['nombre_com'].title()+' · Medellín') if f=='barrios' else p['NOM_BARRIO']+' · Comuna '+str(p['COMUNA'])+' · Itagüí'
  ring=max(rings,key=lambda r:abs(sum(x*v-y*u for (x,y),(u,v) in zip(r,r[1:]))))
  ys=[y for x,y in ring];best=0
  for j in range(1,40):
   h=min(ys)+(max(ys)-min(ys))*j/40
   cuts=sorted(x+(h-y)*(u-x)/(v-y) for (x,y),(u,v) in zip(ring,ring[1:]) if (y>h)!=(v>h))
   for l,r in zip(cuts[::2],cuts[1::2]):
    if r-l>best:best=r-l;pt=[round((l+r)/2,6),round(h,6)]
  assert best
  B.append([name,pt,rings,p.get('indicador_','U')])
Path('geo.json').write_text(json.dumps([pos,B],ensure_ascii=False,separators=(',',':')))
print(len(B),[b[0] for b in B if 'mercedes' in b[0].lower()])
