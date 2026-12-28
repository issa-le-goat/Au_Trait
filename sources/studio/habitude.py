"""Le bilan d'une defaite donne une habitude tiree de l'erreur principale, pas seulement un coup."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("async function biCalcul(G,r,fin,nom,vif){","""/* l'erreur principale -> l'habitude a prendre */
const biHab=(E,bas)=>{if(!bas)return'';const y=E[bas.k+1],r=y&&y.b?new Chess(y.f).move(y.b):null,v=bas.c=='w'?1:-1;return habTxt(cause(bas.f,bas.m,r,-v*y.s,bas.b,{grave:1}),bas.f,bas.m,r)};
async function biCalcul(G,r,fin,nom,vif){""")
r("t:biPhrase(E,G.me,r,fin,fort,bas,basA,nom,fr,biPiece)}}","t:biPhrase(E,G.me,r,fin,fort,bas,basA,nom,fr,biPiece,r=='l'?biHab(E,bas):'')}}")
r("null,bascule(E,G.me),bascule(E,G.me=='w'?'b':'w'),G.o,fr,biPiece)","null,bascule(E,G.me),bascule(E,G.me=='w'?'b':'w'),G.o,fr,biPiece,r=='l'?biHab(E,bascule(E,G.me)):'')")
open('studio/app.html','w').write(h)
