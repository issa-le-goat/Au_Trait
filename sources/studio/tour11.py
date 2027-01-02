# tour 11 : la batterie, et les defauts trouves par les quatre profils. Passe apres tour10.py
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)

# ---- 1. la batterie
# telephone verrouille ou appli en arriere-plan : la relecture attend le retour. Sur ordinateur, elle continue dans l'autre onglet
r("sfTour=fn=>{const p=sfQ.then(fn,fn);","sfVeille=()=>document.hidden&&matchMedia('(pointer:coarse)').matches?new Promise(ok=>{const f=()=>{if(!document.hidden){document.removeEventListener('visibilitychange',f);ok()}};document.addEventListener('visibilitychange',f)}):null,sfTour=fn=>{const g=()=>{const v=sfVeille();return v?v.then(fn):fn()},p=sfQ.then(g,g);")
# le son se rendort dix secondes apres le dernier geste, au lieu de vingt-cinq
r("SX.suspend().catch(()=>{})},25000)","SX.suspend().catch(()=>{})},10000)")

# ---- 2. le bilan reste a portee apres « Mes gaffes »
r("const G=P.game,b=G&&bots().find(x=>x.id==G.b);if(!b){go('jouer');return}","const RB=!P.game&&A.fbi,G=RB?RB.G:P.game,b=G&&bots().find(x=>x.id==G.b);if(!b){go('jouer');return}")
r("P.game=null;if(!G.rp)P.rv=","A.fbi=!G.rp&&!G.f0&&!OD(b)&&G.m.length>3?{G,over,quit,tps,mo:A.mo,dq:A.dq,em:A.em,fg:A.fg}:null;P.game=null;if(!G.rp&&!(quit&&G.m.length<4))P.rv=")
r(" if(!G.m.length)begin();else{said="," if(RB){over=RB.over;quit=RB.quit;tps=RB.tps;A.mo=RB.mo;A.dq=RB.dq;A.em=RB.em;A.fg=RB.fg;A.v1=0;G.vu=0;return draw()}\n if(!G.m.length)begin();else{said=")
r("""${G?'<button class="act" id="res">Reprendre ma partie</button>':''}""","""${G?'<button class="act" id="res">Reprendre ma partie</button>':A.fbi&&!f?'<button class="act sec2" id="res">Revoir mon dernier bilan</button>':''}""")
r("if(G)$('#res').onclick=()=>go('partie');","if($('#res'))$('#res').onclick=()=>go('partie');")
r("""${d.length?'<button class="act" id="rs">Commencer</button>':''}</div></header>""","""${d.length?'<button class="act" id="rs">Commencer</button>':''}${A.fbi&&!P.game?'<button class="act sec2" data-go="partie">Revoir mon dernier bilan</button>':''}</div></header>""")

# ---- 3. une partie en cours n'est jamais remplacee sans demander, d'ou que l'on vienne
r("function jeuGarde(id,va){const G=P.game,b=G&&bots().find(x=>x.id==G.b);if(!G||!b||G.rp||G.f0||G.vu||!Array.isArray(G.m)||G.m.length<2)return va();","function jeuGarde(id,va){const G=P.game,b=G&&bots().find(x=>x.id==G.b);if(!G||!b||G.rp||G.f0||G.vu||!Array.isArray(G.m)||G.m.length<2)return va();if(location.hash!='#jouer'){A.gd=[id,va];return go('jouer')}")
r("function pageJ(){","function pageJ(){if(A.gd){const d=A.gd;A.gd=null;return jeuGarde(...d)}")
r("if(h=='@bot'){P.game={b:'kavi',me:P.bc=='b'?'b':'w',m:[]};save();return go('partie')}","if(h=='@bot')return jeuGarde('kavi',()=>{btQuitte(P.game);P.game={b:'kavi',me:P.bc=='b'?'b':'w',m:[]};save();go('partie')});")
r("btQuitte(P.game);P.game={b:o.b.id,me:v.c||'w',m:[]};save();go('partie')}","jeuGarde(o.b.id,()=>{btQuitte(P.game);P.game={b:o.b.id,me:v.c||'w',m:[]};save();go('partie')})}")

# ---- 4. petites phrases et petits comptes
r("`<p class=\"s2d\">Deux défaites de suite, ça arrive.","`<p class=\"s2d\">${(L=>{let n=0;while(n<L.length&&L[L.length-1-n][1]===0)n++;return n>6?'Plusieurs':['Deux','Trois','Quatre','Cinq','Six'][n-2]})(BL())} défaites de suite, ça arrive.")
r("bad&&!G.pd?ajVite(dt,G.m.length):''","bad&&!G.pd&&!G.vt&&ajVite(dt,G.m.length)?(G.vt=1,ajVite(dt,G.m.length)):''")
# partie abandonnee avant d'avoir joue : ni defaite, ni XP
r("else if(!G.rp)btNote(b.id,","else if(!G.rp&&!(quit&&G.m.length<4))btNote(b.id,")
r("}else gain(over=='l'?5:15,'b')}","}else if(!quit||G.m.length>3)gain(over=='l'?5:15,'b')}")
# un mat en quatre rate se dit aussi
r("c0.s>=29994&&-ck.s<28e3","c0.s>=29993&&-ck.s<28e3")
# la ponctuation ne part plus seule a la ligne, dans une partie et dans le bilan
r("function bilan(G,b,r,fin,fini){","/* « : », « ? »… restent colles au mot d'avant. Le texte seulement, jamais les balises */\nconst txEsp=h=>h.replace(/>[^<]+|^[^<]+/g,s=>s.replace(/ ([:;?!»])/g,'\\u00a0$1').replace(/« /g,'«\\u00a0'));\nfunction bilan(G,b,r,fin,fini){")
r("dit=x=>{z.innerHTML=x},bref=x=>{s.textContent=x}","dit=x=>{z.innerHTML=txEsp(x)},bref=x=>{s.textContent=txEsp(x)}")
r("  $('#panel').innerHTML=h;$('#panel').scrollTop=0;$('#panel').onclick=cj?","  $('#panel').innerHTML=txEsp(h);$('#panel').scrollTop=0;$('#panel').onclick=cj?")

# ---- 5. « Trouve mieux » sur un appareil lent : un coup presque aussi fort est relu plus longtemps avant d'etre refuse
r("if(eg()||(o.ouv||o.jeu)&&b&&b.s+a.s<220||","if(eg()||(o.ouv||o.jeu)&&b&&b.s+a.s<220||o.large&&!o.ouv&&b&&b.s+a.s<o.large+150||")

# ---- 6. un coup qui laisse mater n'est jamais « Excellent », meme dans une partie deja perdue
r("biPer=(d,a,b)=>a<=-700&&d<170?0:","biPer=(d,a,b)=>b<=-29990&&a>-28e3?Math.max(d,b<=-29996?330:200):a<=-700&&d<170?0:")
# le bilan d'une partie finie par un mat montre comment il est arrive
r("/* sous le plateau : la phrase courte. La lecon a sa place dans la page */","""/* comment je me suis fait mater : son dernier coup, et le mien juste avant s'il pouvait l'eviter */
biMate=(E,me,mo)=>{const L=E.length-1,x=E[L-2],y=E[L-1];if(L<3||!E[L].f||!y||y.c==me||!new Chess(E[L].f).in_checkmate())return'';const v=me=='w'?1:-1,ev=x&&x.b&&x.b!=x.m&&x.s*v>-28e3;if(ev&&mo.some(m=>m.k==L-2&&m.t=='tournant'))return'';
 return`<section class="bfc"><h3>Le mat <small>coup ${biN(L-1)}</small></h3>${biMini({...(ev?x:{...y,b:y.m})},me=='b')}<div><p><b>${fr(y.m)}</b> : ton roi était attaqué, sans aucune case où aller.</p><p>${ev?`Juste avant, <b>${fr(x.m)}</b> le laissait faire. <b>${fr(x.b)}</b> l'évitait.`:'Juste avant, tu ne pouvais déjà plus l\\'éviter.'}</p></div></section>`},
/* sous le plateau : la phrase courte. La lecon a sa place dans la page */""")
r("${biDit(E,m,G.me,b.n)}</div></section>`).join('')}","${biDit(E,m,G.me,b.n)}</div></section>`).join('')}${r=='l'?biMate(E,G.me,mo):''}")

r("if(court)return dit(lec(le)+ajTemps(G));","if(court)return dit(lec(le)+(r=='l'?biMate(E,G.me,[]):'')+ajTemps(G));")

# ---- 7. une reprise est une reprise
r("(?:, que rien ne protégeait|, et tu peux reprendre : c'est un échange à valeur égale)?\\./,'Il reprend $1 en $2.')","(?:, que rien ne protégeait|, et tu peux reprendre : c'est un échange à valeur égale| avec [^.]*, qui vaut moins)?\\./,PVV[av.captured]==PVV[ls.captured]?'Il reprend en $2 : c\\'est un échange.':'Il reprend $1 en $2.')")
# il peut reprendre en y perdant un peu : ce n'est pas « il ne peut pas »
r("L==0?(typeof echange=='function'&&echange(g,v.to)[0]<PVV[v.captured]?","L==0?(typeof echange=='function'&&echange(g,v.to)[0]>0&&echange(g,v.to)[0]<PVV[v.captured]?`. ${my?'S\\'il reprend, tu y gagnes':'Si tu reprends, il y gagne'} quand même.`:typeof echange=='function'&&echange(g,v.to)[0]<PVV[v.captured]?")
# le bon coup n'est pas repete
r(" Mieux : <b>${fr(y.san)}</b>.${bad&&"," ${cs&&cs.includes(`<b>${fr(y.san)}</b>`)?'':`Mieux : <b>${fr(y.san)}</b>.`}${bad&&")

# ---- 8. « En prise ? » : pourquoi une piece defendue est quand meme en danger
r("epTxt=(g,x)=>{","""epPq=(g,x)=>{if(!x.d.length)return'';const v=PVV[g.get(x.s).type],e=epF(g,x.s);if(Math.min(...x.a.map(s=>PVV[g.get(s).type]))<v)return` ${e?'Elle':'Il'} vaut plus que ce qui l'attaque.`;
 for(const s of x.d){const h=new Chess(g.fen()),p=h.remove(s),E=p.color=='w'?'b':'w',t=ALL.find(q=>{const y=h.get(q);return y&&y.color==p.color&&(y.type=='k'||y.type=='q'&&p.type!='q')&&by(h,q,E).length>by(g,q,E).length});if(t)return` Mais si ${epNom(g,s)} bouge, ${epNom(g,t)} est attaqué${epF(g,t)} : ${epF(g,s)?'elle':'il'} ne défend pas vraiment.`}
 if(x.a.length>x.d.length)return' Il y a plus d\\'attaquants que de défenseurs.';
 for(const s of x.a){const h=new Chess(g.fen()),p=h.remove(s),z=by(h,x.s,p.color).filter(q=>!x.a.includes(q));if(z.length)return` Derrière ${epNom(g,s)}, ${epNom(g,z[0])} attaque aussi.`}return''},
epTxt=(g,x)=>{""")
r("epPerd(g,x.s)?'En danger.':","epPerd(g,x.s)?'En danger.'+epPq(g,x):")
r("Un coup sûr ne perd pas de pièce, ni tout de suite ni juste après.","Un coup sûr ne perd rien, pas même un pion, ni tout de suite ni juste après.")

# ---- 9. ecrans
r("const pbCourt=p=>p.court||","const pbCourt=p=>p.c=='pions'&&p.mv&&/#$/.test(p.mv[p.mv.length-1][0])&&/arrive trop tard/.test(p.court||'')?'Ton pion arrive au bout, et le mat suit.':p.court||")
# un titre trop long rapetisse au lieu d'etre coupe
r("speechSynthesis.cancel()};B.init()}","speechSynthesis.cancel()};B.init();{const h=$('.bar h1');if(h.scrollWidth>h.clientWidth){h.style.fontSize=Math.max(13,Math.floor(18*h.clientWidth/h.scrollWidth))+'px';if(h.scrollWidth>h.clientWidth)h.style.cssText+=';white-space:normal;line-height:1.1'}}}")

open('studio/app.html','w').write(h)
