import json,statistics as st
D=json.load(open('datos.json'))
a=D['MED-BEME']
p=[(x,y) for x,y in zip(a[6::24],a[15::24]) if None not in (x,y)]
assert (len(p),sum(x>y for x,y in p))==(261,249)
print('Medias emparejadas',list(map(st.mean,zip(*p))))
peaks={}
for k,v in D.items():
 h=[[x for x in v[i::24] if x!=None] for i in range(24)]
 if min(map(len,h))>=228:peaks[k]=max(range(24),key=lambda i:st.mean(h[i]))
assert len(peaks)==21 and sum(6<=i<=8 for i in peaks.values())==18
print(peaks)
