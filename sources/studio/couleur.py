"""Mes parties : l'ouverture reconnue est toujours une ouverture de ma couleur."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function leave(g){const m=g.m.split(' ');let b=null;for(const o of OPENINGS)o.vars.forEach(","function leave(g){const m=g.m.split(' ');let b=null;for(const o of OPENINGS)if(o.side==g.me)o.vars.forEach(")
r("const s=k*2+(o.side==g.me?1:0);if(!b||s>b.s)","const s=k*2+(o.vs?0:1);if(!b||s>b.s)")
# les analyses deja faites sont corrigees une fois
r("async function analyse(G,cb){","""function cxCouleur(){if(!P.imp||P.imp.lc)return;for(const g of P.imp.g){const o=g.L&&OPENINGS.find(o=>o.id==g.L.o);if(!o||o.side==g.me)continue;if(g.m){const L=leave(g);g.L={k:L.k,o:L.o,i:L.i,n:L.n,x:L.x,y:L.y,mine:L.mine}}else g.L={...g.L,k:0,x:'',mine:false}}P.imp.lc=1;save()}
async function analyse(G,cb){""")
r("function pageI(){","function pageI(){cxCouleur();")
open('studio/app.html','w').write(h)
