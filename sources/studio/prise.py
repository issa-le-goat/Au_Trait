"""Un theme « Pieces en prise » : les problemes ou le premier coup prend une piece que rien ne defend. « M'entrainer » y mene."""
import json
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("const CATS=[['fourchettes',","const PRISE=new Set("+json.dumps(json.load(open('studio/prise.json')),ensure_ascii=False,separators=(',',':'))+");\nconst CATS=[['prise','Pièces en prise','Une pièce n\\'est plus défendue. Vois-la, et prends-la.'],['fourchettes',")
r("const inC=c=>PUZZLES.filter(p=>p.c==c)","const inC=c=>c=='prise'?PUZZLES.filter(p=>PRISE.has(p.k)).sort((a,b)=>(a.r||900)-(b.r||900)):PUZZLES.filter(p=>p.c==c)")
r("const DG={fourchettes:","const DG={prise:[['wR',0,1.500],['bN',2.800,1.500],[0,1.500,2.800,1.500]],fourchettes:")
r("P.last={p:p.k,c:!A.mix","const lp=P.last||{};P.last={p:p.k,c:!A.mix&&!A.ch&&!A.rev&&PRISE.has(p.k)&&(A.th=='prise'||lp.p==p.k&&lp.c=='prise')?'prise':!A.mix")
i=h.index("function playP(i){");j=h.index("/* tables de finales */",i);b=h[i:j]
for x,y,n in(("const p=PUZZLES[i],L=p.mv,","const p=PUZZLES[i],pc=(P.last||{}).c=='prise'?'prise':p.c,L=p.mv,",1),("const L0=inC(p.c)","const L0=inC(pc)",1),("CATS.find(c=>c[0]==p.c)","CATS.find(c=>c[0]==pc)",1)):
    assert b.count(x)==n,(x,b.count(x));b=b.replace(x,y)
print('retours',b.count("'c-'+p.c"));b=b.replace("'c-'+p.c","'c-'+pc");h=h[:i]+b+h[j:]
r("const q=P.p[p.k]?inC(p.c).find(x=>!P.p[x.k]):p;if(q)return{go:'p-'+q.i,t:L.c==q.c?CATS.find(c=>c[0]==q.c)[1]+', n° '+(inC(q.c).indexOf(q)+1)","const q=P.p[p.k]?inC(L.c=='prise'?L.c:p.c).find(x=>!P.p[x.k]):p;if(q)return{go:'p-'+q.i,t:L.c&&(L.c=='prise'||L.c==q.c)?CATS.find(c=>c[0]==L.c)[1]+', n° '+(inC(L.c).indexOf(q)+1)")
r("'Pièce laissée en prise':['echanges','les échanges et les pièces défendues']","'Pièce laissée en prise':['prise','les pièces en prise']")
r("PQR={mats:","PQR={prise:\"Après chaque coup adverse, cherche la pièce que plus rien ne défend.\",mats:")
open('studio/app.html','w').write(h)
