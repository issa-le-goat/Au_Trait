"""Le bilan d'une defaite donne une habitude tiree de l'erreur principale, pas seulement un coup."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("async function biCalcul(G,r,fin,nom,vif){","""/* l'erreur principale -> l'habitude a prendre */
const /* partie arretee tot : ma plus grosse faute, en une phrase, et quoi regarder */biCourt=G=>{const e=(G.g||[]).slice().sort((a,b)=>b.l-a.l)[0];if(!e||e.l<150)return'';try{const r=new Chess(e.f);r.move(e.y);const m=e.x?r.move(e.x):null,z=cause(e.f,e.y,m,e.l,e.b,{grave:1});return z.t?`<p class="say"><b>${fr(e.y)}</b> t'a coûté cher. ${z.t}</p><p class="say">À retenir : ${habTxt(z,e.f,e.y,m).replace(/^./,c=>c.toLowerCase())}</p>`:''}catch(x){return''}},biHab=(E,bas)=>{if(!bas)return'';const y=E[bas.k+1],r=y&&y.b?new Chess(y.f).move(y.b):null,v=bas.c=='w'?1:-1;return habTxt(cause(bas.f,bas.m,r,-v*y.s,bas.b,{grave:1}),bas.f,bas.m,r)};
async function biCalcul(G,r,fin,nom,vif){""")
r("t:biPhrase(E,G.me,r,fin,fort,bas,basA,nom,fr,biPiece)}}","t:biPhrase(E,G.me,r,fin,fort,bas,basA,nom,fr,biPiece,r=='l'?biHab(E,bas):'')}}")
r("null,bascule(E,G.me),bascule(E,G.me=='w'?'b':'w'),G.o,fr,biPiece)","null,bascule(E,G.me),bascule(E,G.me=='w'?'b':'w'),G.o,fr,biPiece,r=='l'?biHab(E,bascule(E,G.me)):'')")
open('studio/app.html','w').write(h)
