"""« Pourquoi ? » contre les bots : la suite du moteur jouee sur l'echiquier, puis une regle. Plus jamais le resume repete."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function pbMontre(p,o){const S=pqScenes(p),",open('studio/habitude.js').read()+"function pbMontre(p,o){const S=p.sc||pqScenes(p),")
# la suite du moteur est parfois trop courte : il la complete
r("/* c0 : avant le coup, ck : apres, vu de l'autre.","pvLong=C=>Promise.race([(async()=>{for(let k=0;k<3&&C.pv.length<3;k++){const g=new Chess(C.f);g.move(C.san);for(const s of C.pv)if(!g.move(s))return;if(g.game_over())return;const a=await sfPv(g.fen(),350);C.pv.push(...(a.pv||[a.m.san]))}})(),new Promise(y=>setTimeout(y,4e3))]),\n/* c0 : avant le coup, ck : apres, vu de l'autre.")
r("qv='',qn1=0,over='',","qv='',qn1=0,cj=null,film=0,over='',")
r("function draw(){if(qs&&!over)return qmDraw();","function draw(){if(film)return;if(qs&&!over)return qmDraw();")
r("cchG()?warn&&cn?cn+txPq(note):'':txC()?warn&&cn?cn+txPq(note):","cchG()?warn&&cn?cn+(cj?PQBT:txPq(note)):'':txC()?warn&&cn?cn+(cj?PQBT:txPq(note)):")
r(":note+his;const hb=",":note+(cj&&(bad||warn)?PQBT:'')+his;const hb=")
r("$('#panel').innerHTML=h;$('#panel').scrollTop=0;if($('#txj'))","$('#panel').innerHTML=h;$('#panel').scrollTop=0;$('#panel').onclick=cj?e=>{if(!e.target.closest('.nsq'))return;film=1;$('#panel').onclick=null;journal('pourquoi_ouvert',{apres_erreur:true});const f=()=>{film=0;B.cells=[];B.arr=[];draw()};const C=cj,t1=location.hash,va=()=>{if(film&&location.hash==t1&&cj==C)pbMontre(pqBot(C),{nom:'Reprendre la partie',suite:f,fin:f})};if(C.pv.length>2)va();else{$('#panel').innerHTML='<p class=\"say\" role=\"status\">Je prépare la suite…</p>';ctl([]);pvLong(C).then(va,va)}}:null;if($('#txj'))")
r("qn1=0;let w0=","qn1=0;cj=null;let w0=")
r("const cz=warn?cause(","if(warn&&!G.pd)cj={f:f0,san:ls.san,pv:ck.pv&&ck.pv.length?ck.pv:[new Chess(f).move({...ck.m,promotion:ck.m.promotion||'q'}).san]};const cz=warn?cause(")
r("cs=cz?cz.t:'';","cs=cz?cz.t:'';if(cj){cj.z=cz;cj.dit=cs.replace(/<[^>]*>/g,'')}")
r("function undo(){T++;qs=null;","function undo(){T++;qs=null;cj=null;")
# le bot joue pendant qu'on regarde : pas de redessin de l'echiquier avant la fin
open('studio/app.html','w').write(h)
