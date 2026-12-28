"""Mes parties : toute la ligne ouvre la partie (celles de demonstration aussi), gaffes marquees dans les coups, « Rejouer ce moment »."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
# les parties de demonstration gardent leurs coups et un numero
r("g:R.map(({m,...g})=>g),t:","g:dmId(R),t:")
r("function pageI(){cxCouleur();","""const dmId=L=>L.map(g=>{const i=DEMO.findIndex(d=>d.o==g.o&&d.me==g.me&&(!g.m||g.m==d.m));return i<0?g:{...g,m:DEMO[i].m,id:'d'+(i+1)}});
function pageI(){cxCouleur();if(P.imp&&P.imp.demo&&P.imp.g.some(g=>!g.id)){P.imp.g=dmId(P.imp.g);save()}""")
r("(e.id===undefined||/^[cl][\\w-]{1,24}$/.test(e.id))","(e.id===undefined||/^[cld][\\w-]{1,24}$/.test(e.id))")
r("/^[cl][\\w-]{1,24}$/.test(g.id)?`<button data-go=\"relire-${g.id}\"","/^[cld][\\w-]{1,24}$/.test(g.id)?`<button class=\"rlz\" data-go=\"relire-${g.id}\"")
r("${I.demo?'':'<p class=\"foot\">« Bilan » : toute la partie, coup par coup. « Rejouer » : seulement tes erreurs.</p>'}","<p class=\"foot\">Touche une partie pour la revoir coup par coup.${I.demo?'':' « Rejouer » : seulement tes erreurs.'}</p>")
r("${I.demo?'':`<div class=\"dpr\">${rlLien(g)}${dpErrs(g).length?","${`<div class=\"dpr\">${rlLien(g)}${!I.demo&&dpErrs(g).length?")
# gaffes et erreurs dans la liste des coups
r("function bilanV(){B.flip=G.me=='b';","""const marque=()=>[...$('#moves').children].forEach((b,i)=>{if(!grave(i))return;const e=document.createElement('em');e.className='rlk '+RLN[Q[i]][1];e.textContent=Q[i]=='ga'?'??':'?';e.setAttribute('aria-label',RLN[Q[i]][0]);b.append(' ',e)});
 /* retrouver le bon coup dans ma partie, puis la continuer de la contre un bot */
 function rejV(k){const x=E[k],y=E[k+1],bad=new Chess(x.f).move(x.m),b=new Chess(x.f).move(x.b),pu=y.b&&new Chess(y.f).move(y.b),su=mes.find(j=>j>k);let g=new Chess(x.f),ok=null,ind=0,txt='',busy=0;A.rl={id,k};B.flip=G.me=='b';
  const dr=()=>{const l=k?new Chess(E[k-1].f).move(E[k-1].m):null;B.show(g,ok||l,ok||busy?null:joue);strip('w',ok?[...M.slice(0,k),ok.san]:M.slice(0,k),k+(ok?1:0),()=>{});if(ok)B.arrow([ok.from,ok.to,'var(--zw)']);else if(!busy)B.arrow(...(ind>1?[[b.from,b.to]]:ind?[[b.from]]:[[bad.from,bad.to,'#c22a1c']]));
   pan.innerHTML=ok?`<h2 class="good">${ok.san==x.b?'C\\'est le meilleur coup.':'Ton coup marche aussi.'}</h2><p class="say"><b>${fr(ok.san)}</b> ${expl(x.f,ok,true)}</p>${ok.san==x.b?'':`<p class="say o">Le plus fort était <b>${fr(x.b)}</b>.</p>`}`:busy?'<p class="say">Je regarde ton idée…</p>':`${txt||`<p class="say">Coup ${biN(k)}, tu as joué <b>${fr(x.m)}</b>. ${pu?`L'autre pouvait répondre <b>${fr(y.b)}</b>. ${expl(y.f,pu,false)}`:''}</p>`}<p class="ask">${ind>1?`Joue ${fr(x.b)}, de ${b.from} vers ${b.to}.`:'Trouve mieux.'}</p>`;pan.scrollTop=0;
   ctl(ok?[['Ma partie',()=>va(k)],...(g.game_over()?[]:[['Jouer la suite',()=>{A.from={o:'',n:0,side:G.me,t:`Contre ${G.o}, coup ${biN(k)}`,m:[...M.slice(0,k),ok.san]};go('jouer')}]]),su===undefined?['Bilan',()=>va(-1),'pri']:['Erreur suivante',()=>rejV(su),'pri']]:busy?[]:[['Ma partie',()=>va(k)],[ind?'Montrer le coup':'Indice',()=>{ind++;dr()},'',ind>1]]);if(ok)$('#ctl .pri').focus({preventScroll:true})},
  joue=async m=>{const t=T,c=new Chess(x.f),v=c.move(m);let bon=v.san==x.b||c.in_checkmate();if(v.san==x.m)txt=`<p class="say">C'est le coup de la partie.${pu?` Regarde ce que <b>${fr(y.b)}</b> te fait.`:' Cherche autre chose.'}</p>`;else if(!bon){busy=1;g=c;dr();const a=await ask({fen:x.f,t:350}),r=await ask({fen:c.fen(),t:350});if(t!=T||A.rl.k!=k)return;busy=0;bon=!!(a&&r)&&a.s+r.s<70;if(!bon){g=new Chess(x.f);const q=r&&r.m?new Chess(c.fen()).move({...r.m,promotion:r.m.promotion||'q'}):null;txt=`<p class="say"><b>${fr(v.san)}</b> ne suffit pas.${q?` L'autre joue ${fr(q.san)}. ${expl(c.fen(),q,false)}`:''}</p>`}}
   if(bon){g=c;ok=v;snd('ok',.1);seFait(!ind);journal('moment_rejoue')}else B.shake();dr()};dr()}
 function bilanV(){B.flip=G.me=='b';""")
r("strip('w',M,0,i=>va(i-1));const r={g:'w'","strip('w',M,0,i=>va(i-1));marque();const r={g:'w'")
r("strip('w',M,k+1,i=>va(i-1));\n  const f=","strip('w',M,k+1,i=>va(i-1));marque();\n  const f=")
r("${b?'<p class=\"foot\">Flèche rouge : le coup joué. L\\'autre : le meilleur.</p>':''}${f&&Q[k]","${b?'<p class=\"foot\">Flèche rouge : le coup joué. L\\'autre : le meilleur.</p>':''}${b&&moi(k)&&!new Chess(x.f).in_checkmate()?'<button class=\"act\" id=\"rlj\">Rejouer ce moment</button>':''}${f&&Q[k]")
r("  if($('#rlg'))$('#rlg').onclick=()=>{favTouche(f);","  if($('#rlj'))$('#rlj').onclick=()=>rejV(k);\n  if($('#rlg'))$('#rlg').onclick=()=>{favTouche(f);")
# continuer sa partie contre un bot
r("const f=A.from&&OPENINGS.find(o=>o.id==A.from.o),G=P.game;","const f=A.from&&(A.from.m?{side:A.from.side,vars:[{name:esc(A.from.t),mv:A.from.m.map(x=>[x])}]}:OPENINGS.find(o=>o.id==A.from.o)),G=P.game;")
i=h.rindex('</style>\n<svg width');h=h[:i]+"""#list .rlp>div{position:relative}#list .rlp .rlz{position:static;transform:none!important}.rlz::after{content:"";position:absolute;inset:0}.rlp :is(.ecr,.dpr button:not(.rlz)){position:relative;z-index:1}.rlp>div:has(.rlz:focus-visible){outline:3px solid var(--zw);outline-offset:-3px;border-radius:12px}
.rlk{font-style:normal;font-size:12px;font-weight:800;padding:1px 5px;border-radius:5px;margin-left:2px}
"""+h[i:]
open('studio/app.html','w').write(h)
