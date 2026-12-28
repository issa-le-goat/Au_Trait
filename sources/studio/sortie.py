"""Quitter la ligne avec un bon coup n'est pas une faute : Stockfish compare le coup joue au coup prevu. Mes parties, Tes ouvertures, et le mode « De memoire »."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function leave(g){","""/* y vaut-il x dans la position f ? 1 : moins de 0,30 pion d'ecart selon Stockfish, 0 : non, null : moteur absent. Pres de la limite, il regarde plus longtemps */
const lgM=new Map(),lgProche=async(f,x,y)=>{const k=f+x+y;if(lgM.has(k))return lgM.get(k);const m=s=>new Chess(f).move(s),X=m(x),Y=m(y);if(!X||!Y)return null;try{const ec=async t=>{const a=await sfPv(f,t,X),b=await sfPv(f,t,Y);return a.s-b.s};let e=await ec(500);if(Math.abs(e-30)<18)e=await ec(1500);const v=e<30?1:0;lgM.set(k,v);return v}catch(z){return null}},
lgFen=(M,k)=>{const c=new Chess();for(const s of M.slice(0,k))if(!c.move(s))return null;return c.fen()},
/* L.bon : garde avec la partie. Les parties deja lues sont regardees a l'ouverture de la page */
lgPartie=async g=>{const L=g.L;if(!L||!L.mine||!L.x||!L.y||L.k<2||L.bon!==undefined||!g.m)return false;const f=lgFen(g.m.split(' '),L.k),v=f&&await lgProche(f,L.x,L.y);if(v===null||!f)return false;L.bon=v;return true};
async function lgTout(){const I=P.imp,t=T;if(!I||A.lgt)return;A.lgt=1;let n=0;try{for(const g of I.g)if(await lgPartie(g)){n++;if(T!=t||P.imp!=I)break}}finally{A.lgt=0}if(n){save();if(T==t&&P.imp==I&&location.hash=='#importer'){const y=scrollY;pageI();scrollTo(0,y)}}}
function leave(g){""")
r("R.push({...g,L:{k:L.k,o:L.o,i:L.i,n:L.n,x:L.x,y:L.y,mine:L.mine},","{const z={m:g.m,L};await lgPartie(z);if(t!=T)return null}R.push({...g,L:{k:L.k,o:L.o,i:L.i,n:L.n,x:L.x,y:L.y,mine:L.mine,...(L.bon===undefined?{}:{bon:L.bon})},")
r("(g.L.mine?`Tu en sors au coup","(g.L.mine&&g.L.bon?`Coup ${(g.L.k>>1)+1} : ${esc(fr(g.L.y))} est bon aussi. Ici, tu apprends ${fr(g.L.x)}.`:g.L.mine?`Tu en sors au coup")
r("function pageI(){cxCouleur();","function pageI(){cxCouleur();if(P.imp)setTimeout(lgTout,300);")
# de memoire : un bon coup hors variante ne compte pas comme une faute
r("  err++;tries++;fx.add(ply);B.shake();","""  if(mode=='test'&&!deja.has(ply+m.san)){const f=fenAv(),n=ply,t=T;deja.add(ply+m.san);busy=true;B.show(...(c=>[c,c.move(m.san)])(new Chess(f)),null);$('#panel').innerHTML='<p class="say" role="status">Je regarde ton coup…</p>';ctl([]);return void lgProche(f,L[ply][0],m.san).then(v=>{if(t!=T||n!=ply)return;busy=false;if(!v)return played(m);msg=`<p class="say"><b>${fr(m.san)}</b> est bon aussi. Cherche maintenant le coup de ta variante.</p>`;draw()})}
  err++;tries++;fx.add(ply);B.shake();""")
r("const fx=new Set(),EN=P.enc;","const fx=new Set(),deja=new Set(),EN=P.enc,fenAv=()=>{const c=new Chess();for(const x of L.slice(0,ply))c.move(x[0]);return c.fen()};")
r("ob(e.L)&&int(e.L.k,0,600)&&","ob(e.L)&&int(e.L.k,0,600)&&(e.L.bon===undefined||int(e.L.bon,0,1))&&")
open('studio/app.html','w').write(h)
