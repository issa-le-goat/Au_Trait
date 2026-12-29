"""Un coup rate dans un probleme : toujours la reponse de Stockfish, jouee sur l'echiquier, et pourquoi. Meme chose partout ou l'on resout un probleme."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function pbJeu(p,o){let vu=0;",open('studio/pourquoi-non.js').read()+"function pbJeu(p,o){let vu=0;")
# les problemes au doigt : accueil, serie de 10, revisions, sans fin…
a=h.index("  if(p.ouv||p.soft)return bts();bts();refute(t,w)");b=h.index("let rfN=0;",a)
h=h[:a]+"""  bts();if(!t.game_over())o.dit(`${base}<small>Je regarde pourquoi…</small>`,'oups'),bts();const vif=()=>rf==n&&T==T1;
  pourquoiNon(g,w,sol(),{nul:pbNul(p),large:p.ouv?60:0}).then(R=>{if(!vif())return;if(R.egal&&!p.ouv&&!p.soft){miss--;o.pas&&o.pas(k,miss,ind);revient();return o.dit('Ce coup marche aussi, Stockfish est d\\'accord. Cherche l\\'autre.')}
   const film=()=>pnFilm(t,w,R,vif);o.dit(`${base}<small>${R.egal?'Ce coup se joue aussi, mais ce n\\'est pas celui qu\\'on cherche.':R.t||'Il y a mieux.'}</small>`,'oups');bts(R,film);if(!R.egal)film()}).catch(()=>{if(vif()){o.dit(base,'oups');bts()}})};"""+h[b:]
r("bts=()=>{const e=$('#panel');if(!e)return;e.insertAdjacentHTML('beforeend',rfBt());e.querySelector('.rfb').onclick=","bts=(R,film)=>{const e=$('#panel');if(!e)return;e.querySelectorAll('.rfb,.pnr').forEach(x=>x.remove());e.insertAdjacentHTML('beforeend',(R?pnSuite(R):'')+rfBt());if(R&&e.querySelector('.pnv'))e.querySelector('.pnv').onclick=v=>{v.stopPropagation();film()};e.querySelector('.rfb').onclick=")
r("dit=(x,c='')=>{t.textContent=x;t.className=c}","dit=(x,c='')=>{t.textContent=x.replace(/<small>/g,' ').replace(/<[^>]*>/g,'');t.className=c}")
# la page d'un probleme
r("""  if(p.soft&&!x.in_stalemate()){miss=1;B.shake();warn=`<p><b>${fr(w.san)}</b> n'est pas le coup de cette position célèbre. Cherche plus spectaculaire, ou demande un indice.</p>`;return draw()}
""","")
a=h.index("  if(x.in_stalemate()){B.show(x,w,null);B.shake();$('#panel').innerHTML=txt+");b=h.index("  $('#panel').scrollTop=1e4;\n  miss=1;if(Q)",a)
h=h[:a]+"""  const t0=T,m0=miss,vif=()=>T==t0&&!done,tete=(txC()?'':txt)+`<p><b>${fr(w.san)}</b> ${p.soft?'Ce n\\'est pas le coup de cette position célèbre.':'Pas celui-là.'}</p>`;B.show(x,w,null);B.shake();$('#panel').innerHTML=tete+'<p class="say pnt" role="status">Je regarde pourquoi…</p>';
  pourquoiNon(g,w,L[k][0],{nul:pbNul(p)}).then(R=>{if(!vif())return;if(R.egal&&!Q&&!p.soft){miss=m0;T++;warn=`<p role="status"><b>${fr(w.san)}</b> marche aussi, Stockfish est d'accord. La solution prévue passe par un autre coup : cherche-le.</p>`;return draw()}
   const e=$('#panel .pnt');if(!e)return;e.innerHTML=`${R.egal?`Ce coup marche aussi, Stockfish est d'accord. ${p.soft?'Mais ici, on cherche celui de la partie.':'La solution prévue passe par un autre coup.'}`:R.t||'Il y a mieux.'}`;$('#panel').insertAdjacentHTML('beforeend',pnSuite(R));speak();const f=()=>pnFilm(x,w,R,vif),v=$('#panel .pnv');if(v)v.onclick=f;$('#panel').scrollTop=txC()?0:1e4;if(!R.egal)f()}).catch(()=>{const e=$('#panel .pnt');if(vif()&&e)e.remove()});
"""+h[b:]
# les menaces adverses
r("""const z=await refute(c,v).catch(()=>null);if(!vif())return;t=z?`Cette menace est parée, mais ce coup en permet une autre. ${z.t}`:'Cette menace est parée, mais il y a mieux.';a=z&&z.m}""","""const T2=T;R=await pourquoiNon(new Chess(f),v,mnUci(new Chess(f),x[5][0]),{large:40}).catch(()=>null);if(!vif()||T!=T2)return;if(R&&R.egal){miss=m0;return fin(v,0)}t=`Cette menace est parée, mais ${R&&R.t?`ce coup en permet une autre. ${R.t}`:'il y a mieux.'}`}""")
r("miss=1;B.shake();const r=mnReste(x,c);let t='',a=null;","const m0=miss;miss=1;B.shake();const r=mnReste(x,c);let t='',a=null,R=null;")
r("if(a){B.arr=[[a.from,a.to,'#c22a1c']];B.paint()}pan.innerHTML=`<p class=\"say\" role=\"status\"><b>${fr(v.san)}</b> ${t}</p>`;","if(a){B.arr=[[a.from,a.to,'#c22a1c']];B.paint()}pan.innerHTML=`<p class=\"say\" role=\"status\"><b>${fr(v.san)}</b> ${t}</p>${R?pnSuite(R):''}`;if(R){const n=T,film=()=>pnFilm(c,v,R,()=>vif()&&T==n&&!!$('#panel .pnr'));if($('#panel .pnv'))$('#panel .pnv').onclick=film;film()}")
r("['Reprendre mon coup',()=>{T++;warn='';draw()},'pri']])}\n draw()}","['Réessayer',()=>{T++;warn='';draw()},'pri']]);pnSeul()}\n draw()}")
r("chR(0);rate(p,false);srKo('p:'+p.k);return ctl([[Q.i<4?'Problème suivant':'Voir mon score',chNext,'pri']])}","chR(0);rate(p,false);srKo('p:'+p.k);ctl([[Q.i<4?'Problème suivant':'Voir mon score',chNext,'pri']]);return pnSeul()}")
# ses propres gaffes, et le moment cle d'une partie
for d,mi in(("if(!ok&&v.san!=e.y){busy=1;B.show(c,v,null);$('#panel').innerHTML='<p class=\"say\">Je regarde ton idée…</p>';ctl([]);const a=await ask({fen:e.f,t:350}),b=c.in_checkmate()","miss=1"),("\n  if(!ok&&v.san!=e.y){busy=1;B.show(c,v,null);$('#panel').innerHTML='<p class=\"say\">Je regarde ton idée…</p>';ctl([]);const a=await ask({fen:e.f,t:350}),r=c.in_checkmate()","miss++")):
    a=h.index(d);b=h.index("\n  if(ok)",a);assert b-a<1100
    h=h[:a]+"if(!ok){busy=1;B.show(c,v,null);$('#panel').innerHTML='<p class=\"say\">Je regarde pourquoi…</p>';ctl([]);const R=await pourquoiNon(new Chess(e.f),v,e.b,{large:70}).catch(()=>null);if(t!=T)return;busy=0;ok=!!(R&&R.egal&&v.san!=e.y);if(!ok){"+mi+";txt='';B.shake();return pnRejoue(e,v,c,R,draw)}}"+h[b:]
i=h.rindex('</style>\n<svg width');h=h[:i]+"""#panel .pnt.pnt b,#panel .bul .pnt.pnt b{background:none;padding:0;margin:0;color:inherit}#panel .co.pnc{grid-template-columns:38px minmax(0,1fr)}#panel .co.pnc .kv0{width:38px;height:38px}.pnr{display:flex;align-items:center;gap:10px;margin:6px 0 0}#pnl{flex:1;min-width:0;display:flex;flex-wrap:wrap;gap:4px}
#pnl b{padding:3px 7px;border-radius:7px;font-weight:600;background:var(--z1)}#pnl b.on{background:var(--za);color:var(--zi)}
.pnv{min-height:44px;margin:0 0 0 auto;padding:0 14px;border:0;border-radius:10px;background:var(--z1);color:inherit;font:inherit;font-weight:600;cursor:pointer}
"""+h[i:]
open('studio/app.html','w').write(h)
