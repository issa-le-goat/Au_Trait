"""Probleme rate : la reponse adverse qui refute le coup, en une phrase, et « Voir la solution »."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function pbJeu(p,o){",open('studio/refute.js').read()+"function pbJeu(p,o){")
r("bravo=()=>{fini=true;if(!miss&&!ind&&","bravo=()=>{fini=true;clearTimeout(rfT);if(!miss&&!ind&&")
r("const joue=m=>{const s=sol(),t=new Chess(g.fen()),w=t.move(m)","""let rfT=0,rf=0;const revient=()=>{rf=0;pose();o.dit(k?'Et ensuite ?':'À toi. Cherche encore.')},
 solution=()=>{rf=0;ind=9;const T1=T;const pas1=()=>{if(T!=T1)return;last=mk(g,L[k][0]);k++;if(k>=L.length||g.game_over())return bravo();B.show(g,last,null);o.dit('Voici la solution.');rfT=setTimeout(pas1,calm()?500:900)};B.show(g,last,null);o.dit('Voici la solution.');rfT=setTimeout(pas1,calm()?200:500)},
 rate1=(t,w)=>{const n=++rfN,T1=T;rf=n;B.show(t,w,null);B.shake();const base=p.ouv?'Pas le coup que tu as appris.':p.soft?'Pas le coup de la partie.':'Pas celui-là.';o.dit(base,'oups');const bts=()=>{const e=$('#panel');if(!e)return;e.insertAdjacentHTML('beforeend',rfBt());e.querySelector('.rfb').onclick=v=>{const b=v.target.closest('[data-rf]');if(!b)return;v.stopPropagation();b.dataset.rf=='1'?solution():revient()}};
  $('#board').addEventListener('pointerdown',function f(){$('#board').removeEventListener('pointerdown',f,true);if(rf==n&&T==T1)revient()},true);
  if(p.ouv||p.soft)return bts();bts();refute(t,w).then(r=>{if(!r||rf!=n||T!=T1)return;B.show(t,w,null);B.arrow([r.m.from,r.m.to,'#c22a1c']);setTimeout(()=>{if(rf!=n||T!=T1)return;B.show(r.h,r.m,null);B.arrow([r.m.from,r.m.to,'#c22a1c']);o.dit(`${base}<small>${r.t}</small>`,'oups');bts()},calm()?0:420)}).catch(()=>{})};let rfN=0;
 const joue=m=>{const s=sol(),t=new Chess(g.fen()),w=t.move(m)""")
i=h.index("miss++;o.pas&&o.pas(k,miss,ind);pose();B.shake();o.dit(p.ouv?");j=h.index("'oups')};",i)+len("'oups')};")
h=h[:i]+"miss++;o.pas&&o.pas(k,miss,ind);rate1(t,w)};"+h[j:]
r("return{indice(){if(fini)return;ind++;","return{indice(){if(fini)return;if(rf)revient();ind++;")
# --- les problemes par theme
i=h.index("  const rs=x.moves({verbose:true}),cap=rs.find(r=>r.to==w.to)");j=h.index("ctl([['Reprendre mon coup',()=>{warn='';draw()},'pri']])}",i)
h=h[:i]+"""  if(x.in_stalemate()){B.show(x,w,null);B.shake();$('#panel').innerHTML=txt+`<p><b>${fr(w.san)}</b> ne suffit pas : c'est pat, plus aucun coup légal, donc partie nulle.</p>`}
  else{B.show(x,w,null);B.shake();const t0=T;$('#panel').innerHTML=txt+`<p><b>${fr(w.san)}</b> Pas celui-là.</p>`;refute(x,w).then(r=>{if(!r||T!=t0||done)return;B.show(r.h,r.m,null);B.arrow([r.m.from,r.m.to,'#c22a1c']);$('#panel').innerHTML=txt+`<p><b>${fr(w.san)}</b> Pas celui-là. ${r.t}</p>`;$('#panel').scrollTop=1e4}).catch(()=>{})}
  $('#panel').scrollTop=1e4;
  miss=1;if(Q){jp(false);chR(0);rate(p,false);srKo('p:'+p.k);return ctl([[Q.i<4?'Problème suivant':'Voir mon score',chNext,'pri']])}ctl([['Voir la solution',()=>{T++;help=true;hint=0;const T1=T,pas=()=>{if(T!=T1)return;last=mk(g,L[k][0]);san.push(last.san);txt+=line(last,L[k][1]);k++;if(k>=L.length){fin();return draw()}B.show(g,last,null);strip(p.side,san,san.length);ctl([]);setTimeout(pas,calm()?500:900)};B.show(g,last,null);ctl([]);setTimeout(pas,400)}],['Reprendre mon coup',()=>{T++;warn='';draw()},'pri']])}"""+h[j+len("ctl([['Reprendre mon coup',()=>{warn='';draw()},'pri']])}"):]

i=h.rindex('</style>\n<svg width');h=h[:i]+""".rfb{margin-top:14px}.rfb .act{margin:0;flex:1}
"""+h[i:]
open('studio/app.html','w').write(h)
