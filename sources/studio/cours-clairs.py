"""Lecons : apres la bonne reponse, la suite se joue sur l'echiquier (champ su : une liste de coups, ou une liste par coup accepte)."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("draw(w);if(s.r){const K=++playL.k","draw(w);const S=s.su&&(Array.isArray(s.su)?s.su:s.su[v.san]);if(S){suite(v.san,S)}else if(s.r){const K=++playL.k")
r(" function played(m){const v=new Chess(g.fen()).move(m);if(s.q.includes(v.san)){ok=true;",""" /* le coup trouve, puis ce qui suit, un coup par seconde. « Revoir » repart du coup trouve */
 let film=null;
 function suite(c,S){film=()=>{const K=++playL.k,T1=T;g=new Chess(g0.fen());const w=g.move(c);B.show(g,w,null);const pas=n=>{if(n<S.length)setTimeout(()=>{if(playL.k!=K||T!=T1)return;const x=g.move(S[n]);if(x)B.show(g,x,null);pas(n+1)},calm()?900:n?1150:1000)};pas(0)};film();barre()}
 function played(m){const v=new Chess(g.fen()).move(m);if(s.q.includes(v.san)){ok=true;""")
i=h.index("  ctl([['Précédent',()=>playL(i,j-1)");j=h.index("ok?'pri':'',!ok]])}",i)+len("ok?'pri':'',!ok]])}")
z=h[i:j].replace("  ctl([['Précédent',()=>playL(i,j-1),'',!j],","  barre()}\n function barre(){const end=j+1>=l.s.length;ctl([['Précédent',()=>playL(i,j-1),'',!j],...(film?[['Revoir',()=>film()]]:[]),")
h=h[:i]+z+h[j:]
r("Un seul coup bloque une pièce devant son roi.","Un seul coup bloque une pièce : si elle bougeait, son roi serait pris.")
open('studio/app.html','w').write(h)
