"""Pour une erreur ou une gaffe, la perte concrete d'abord : mat, fourchette, prise, piece piegee, puis ce que la suite de Stockfish fait perdre."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
# la suite du moteur accompagne sa note
r("a=j(pv[0]||l.split(' ')[1]);a?ok({s,m:a,r:j(pv[1])}):no(1)});","a=j(pv[0]||l.split(' ')[1]),b=a&&j(pv[1]),L=b?[a.san,b.san]:a?[a.san]:[];if(b)for(const u of pv.slice(2,10)){const x=j(u);if(!x)break;L.push(x.san)}a?ok({s,m:a,r:b,pv:L}):no(1)});")
r("let r=b.r;if(!r){const g=new Chess(f);g.move(m.san);r=(await sfPv(g.fen(),150)).m}return{c0:{s:a.s,m:a.m},ck:{s:-Math.min(a.s,b.s),m:r},sf:1}","let r=b.r,pv=(b.pv||[]).slice(1);if(!r){const g=new Chess(f);g.move(m.san);const z=await sfPv(g.fen(),150);r=z.m;pv=z.pv}return{c0:{s:a.s,m:a.m,pv:a.pv},ck:{s:-Math.min(a.s,b.s),m:r,pv},sf:1}")
r("const cs=warn?consequence(f0,ls.san,ck.m,ck.s,new Chess(f0).move({...c0.m,promotion:c0.m.promotion||'q'}).san):'';","const cz=warn?cause(f0,ls.san,ck.m,ck.s,new Chess(f0).move({...c0.m,promotion:c0.m.promotion||'q'}).san,{grave:bad,pv:ck.pv,pv0:c0.pv}):null,cs=cz?cz.t:'';")
r("consequence(x.f,x.m,mv(y.f,y.b),-(x.c=='w'?1:-1)*y.s,x.b)","consequence(x.f,x.m,mv(y.f,y.b),-(x.c=='w'?1:-1)*y.s,x.b,{grave:p>=170})")
open('studio/app.html','w').write(h)
