# tour 11 : la batterie, et les defauts trouves par les quatre profils. Passe apres tour10.py
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)

# ---- 1. la batterie
# telephone verrouille ou appli en arriere-plan : la relecture attend le retour. Sur ordinateur, elle continue dans l'autre onglet
r("sfTour=fn=>{const p=sfQ.then(fn,fn);","sfVeille=()=>typeof document=='object'&&document.hidden&&matchMedia('(pointer:coarse)').matches?new Promise(ok=>{const f=()=>{if(!document.hidden){document.removeEventListener('visibilitychange',f);ok()}};document.addEventListener('visibilitychange',f)}):null,sfTour=fn=>{const g=()=>{const v=sfVeille();return v?v.then(fn):fn()},p=sfQ.then(g,g);")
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

# ---- 10. ce que mon coup a ouvert : la piece de derriere attaque maintenant
r("function expl(f,m,my,q){","""function expl(f,m,my,q){/* attaque a la decouverte : {s : la piece liberee, t : sa cible}. Une piece plus chere qu'elle, ou que rien ne defend */const explOuvre=(g0,g,v)=>{const c=v.color,e=c=='w'?'b':'w';let b=null;for(const t of ALL){const p=g.get(t);if(!p||p.color!=e||p.type=='k'||p.type=='p')continue;const av=by(g0,t,c);for(const s of by(g,t,c)){const a=g.get(s);if(s==v.to||av.includes(s)||!/[brq]/.test(a.type)||PVV[p.type]<=PVV[a.type]&&by(g,t,e).length)continue;if(!b||PVV[p.type]>b.v)b={s,t,v:PVV[p.type]}}}return b};""")
r("attaque ${at(T[0],1)}.`)}\n","attaque ${at(T[0],1)}.`)}\n if(!/[kq]/.test(v.flags)){const D=explOuvre(g0,g,v);if(D&&!T.includes(D.t))o.splice(v.captured||v.promotion?1:o.length,0,(x=>o.length?'Et '+x:x[0].toUpperCase()+x.slice(1))(`${at(D.s)} attaque maintenant ${at(D.t,1)}.`))}\n")

# ---- 11. le bilan dit la meme chose que Kavi pendant la partie
r("s0:c0.s}):null,cs=cz?cz.t:'';","s0:c0.s}):null,cs=cz?cz.t:'';if(cz&&cz.g)dejaDit.set(f0+'|'+ls.san,cz);")
r("biDit=(E,m,me,nom)=>{","/* ce que Kavi a deja dit d'un coup, garde le temps de la visite */dejaDit=new Map(),\nbiDit=(E,m,me,nom)=>{")
r("c=cause(x.f,x.m,mv(y.f,y.b)","c=(dejaDit.get(x.f+'|'+x.m)||{}).t||cause(x.f,x.m,mv(y.f,y.b)")
r("return habTxt(cause(bas.f,bas.m,r,","return habTxt(dejaDit.get(bas.f+'|'+bas.m)||cause(bas.f,bas.m,r,")

# ---- 12. le plan sert d'abord les erreurs du point faible qu'il annonce
r("pjErr=()=>{","/* le point faible qui correspond a une erreur de partie */pjDe=c=>TH[c]?TH[c][0]=='enprise'&&!pjPetit()?'menaces-cd':TH[c][0]:'',\npjErr=()=>{")
r("(pjMotif(e.f,e.b)==c||!!TH[e.c]&&TH[e.c][0]==c),o=[];","(pjDe(e.c)==c||pjMotif(e.f,e.b)==c),o=[];")
r("o.push(...L.filter(e=>!o.includes(e)&&va(e,c)).slice(0,2))","o.push(...L.filter(e=>!o.includes(e)&&va(e,c)).sort((a,b)=>(pjDe(b.c)==c)-(pjDe(a.c)==c)).slice(0,2))")
r("E.some(e=>pjDeux().some(f=>f.c==pjMotif(e.f,e.b)))","E.some(e=>pjDeux().some(f=>f.c==pjDe(e.c)||f.c==pjMotif(e.f,e.b)))")

# ---- 13. apres un coffret, trois minutes tranquilles avant un succes
r("A.cofT=T;e.remove();","A.cofT=T;A.suP=Date.now()+18e4;e.remove();")
r("if(!suFile.length)return;const occ=","if(!suFile.length)return;if(A.suP>Date.now()){suT=setTimeout(suMontre,A.suP-Date.now());return}const occ=")

# ---- 14. « retour » ramene d'ou l'on vient
r("const go=h=>{location.hash=h};","""const go=h=>{location.hash=h};
/* le bouton retour d'une page qu'on ouvre de plusieurs endroits. M : {d'ou : nom affiche}. Une sous-page ne change rien */
addEventListener('hashchange',e=>{A.pv=(e.oldURL||'').split('#')[1]||'ouvertures'},{capture:true});
const bkDe=(page,M,def,lib)=>{const K=A.bkm=A.bkm||{};if(M[A.pv])K[page]=A.pv;else if(TABS.some(t=>t[0]==A.pv))delete K[page];const k=K[page];return`<button class="back" data-go="${k||def}">‹ ${k?M[k]:lib}</button>`};""")
r("""d.length?'Ce que tu risques d\\'oublier.':'Rien à revoir pour l\\'instant.','<button class="back" data-go="ouvertures">‹ Accueil</button>'""","""d.length?'Ce que tu risques d\\'oublier.':'Rien à revoir pour l\\'instant.',bkDe('reviser',{profil:'Profil',jouer:'Jouer',problemes:'Problèmes'},'ouvertures','Accueil')""")
r("""'<button class="back" data-go="personnalisation">‹ Personnalisation</button>','aR')+`<div class="xpb">""","""bkDe('sets',{profil:'Profil'},'personnalisation','Personnalisation'),'aR')+`<div class="xpb">""")
r("""A.pq?'<button class="back" data-go="parametres">‹ Paramètres</button>':'<button class="back" data-go="problemes">‹ Problèmes</button>'""","""A.pq?'<button class="back" data-go="parametres">‹ Paramètres</button>':bkDe('pourquoi',{serie10:'Série de 10',nonstop:'Non-stop'},'problemes','Problèmes')""")

# ---- 15. mots
r("const T=hits(x,w.to).filter(s=>{const p=x.get(s);return p&&p.color!=w.color&&/[nbrq]/.test(p.type)&&echange(z,s)[0]>1});return T.length?","const T=hits(x,w.to).filter(s=>{const p=x.get(s);return p&&p.color!=w.color&&/[nbrq]/.test(p.type)&&echange(z,s)[0]>1});if(T.length>1&&x.get(T[0]).type==x.get(T[1]).type)return`Tu attaques ses deux ${PN[x.get(T[0]).type].split(' ')[1]}s`;return T.length?")
r("ton pion arrivait au bout et devenait ${PUNE[S.pr.t]}.","ton pion arrivait au bout et devenait ${/[rb]/.test(S.pr.t)?'une dame':PUNE[S.pr.t]}.")
r("'Tu progresses, ça se voit.'","'Bien vu, continue comme ça.'")
r("'Programme du jour terminé !'","'Objectif du jour atteint !'")
r("pour ton programme du jour</small>","pour ton objectif du jour</small>")
r("La séance du jour ajoute 50.","L'objectif du jour (une variante, cinq problèmes, une victoire) ajoute 50.")
r("'Séance du jour finie : voir mon bilan'","'Plan du jour fini : voir mon bilan'")
r("`${pjNom(f.c)} : ${pjMen(","`${pjNom(f.c)}\\u00a0: ${pjMen(")
r("`${pjNom(f.c)} : ${n} problèmes`","`${pjNom(f.c)}\\u00a0: ${n} problèmes`")
r(":b.s>-120?'la partie restait égale':'tu résistais mieux'}",":b.s>-120?sol&&pqMat((z=>{z.move(sol.san);return z})(new Chess(f)),me)>0&&pnBilan(f,b.pv,me).b>=1?'tu avais un pion de plus':'la partie restait égale':'tu résistais mieux'}")
# la lecon tranche : le mat est-il encore la ?
r("const mot=(s.nd||{})[v.san]||s.no,","const mot=(s.nd||{})[v.san]||(/^Soit le mat en f7/.test(s.no)?(c.moves().includes('Qxf7#')?'Le mat en f7 est toujours là.':'Le mat est arrêté, mais ce coup te coûte trop.')+s.no.replace(/^.*?trop\\./,''):s.no),")
# des pourcentages qui font 100
r("${GOI.slice().sort((a,b)=>Q[b]-Q[a]).map(c=>`<div><span>${CATS","${(()=>{const S=GOI.reduce((n,c)=>n+Q[c],0)||1,E=GOI.map(c=>[c,Q[c]/S*100]),R=Object.fromEntries(E.map(([c,v])=>[c,Math.floor(v)]));let n=100-Object.values(R).reduce((a,b)=>a+b,0);E.sort((a,b)=>b[1]%1-a[1]%1).forEach(([c])=>{if(n-->0)R[c]++});A.gpc=R;return''})()}${GOI.slice().sort((a,b)=>Q[b]-Q[a]).map(c=>`<div><span>${CATS")
r("<em>${Math.round(Q[c]*100)} %</em>","<em>${A.gpc[c]} %</em>")
# mes progres connait mes points faibles
r(":'Continue avec des problèmes à ton niveau.'}</p><button class=\"act\" id=\"hw\">${w?'M\\'entraîner':'Problème à mon niveau'}",":pjFaibles().length?`Tes parties et tes problèmes montrent : ${enSuite(pjFaibles().map(f=>pjDit(f.c)))}. Ton plan du jour les travaille.`:'Continue avec des problèmes à ton niveau.'}</p><button class=\"act\" id=\"hw\">${w?'M\\'entraîner':pjFaibles().length?'Voir mon plan du jour':'Problème à mon niveau'}")
r("w?go('c-'+w):mix()};","w?go('c-'+w):pjFaibles().length?go('ouvertures'):mix()};")

# ======== retours du coach et de Noe ========
# ---- 16. les raisons d'une faute
# une prise reprise : ce qui est donne, et seulement ensuite ce qui est menace
r("   const M=csMenace(h,e,r),AP=","""   if(r.captured&&m.captured&&r.to==m.to){const E=echange(new Chess(g.fen()),r.to);if(E[0]-PVV[m.captured]>=1&&E[1].some(k=>k!='p'))return R0('perte',`Il peut jouer <b>${fr(r.san)}</b>, et t${perduTxt({p:E[1],c:[m.captured,...E[2]]}).slice(1)}`)}
   /* une piece deja attaquee de la meme facon avant mon coup : ce n'est pas lui qui la met en danger */
   const z0=csTour(g0,e),deja=s=>!!z0&&!by(h,s,e).includes(r.to)&&(x=>x&&x.color==c&&x.type==h.get(s).type)(g0.get(s))&&echange(z0,s)[0]>=2,M0=csMenace(h,e,r),M=M0&&M0.s?(s=>s.length?{s}:null)(M0.s.filter(s=>!deja(s))):M0,AP=""")
# la piece qui reprend est celle du coup annonce, pas une autre de meme valeur
r("const[v,p,c]=echange(g,s),w=v-","const[v,p,c]=echange(g,s),qr=rep&&rep.from&&g.get(rep.from),w=v-")
r("if(w<2||!p.length)return null;return{v:w,p,c:","if(w<2||!p.length)return null;if(qr&&c.length&&qr.type!=c[0]&&PVV[qr.type]==PVV[c[0]])c[0]=qr.type;return{v:w,p,c:")
# ce que je gagnais, en entier
r("const[v,d]=echange(g,x.to),w=PVV[x.captured]-v;","const[v,d,k]=echange(g,x.to),w=PVV[x.captured]-v;")
r("return t<.5?null:{x,w,d,t}}","return t<.5?null:{x,w,d,t,k}}")
r("return{...R0('rate',`Tu pouvais prendre ${{n:","if(q.k.length){const N=pnNet(q.d,[q.x.captured,...q.k]);if(N.c.length)return{...R0('rate',`Tu pouvais gagner ${csDes(N.c)}${N.p.length?` contre ${csDes(N.p)}`:''} avec <b>${fr(mieux)}</b>.`),g:1}}return{...R0('rate',`Tu pouvais prendre ${{n:")
# le pion du roi : pas quand on le prend simplement, ni quand une piece etait a gagner
r("   if(m.piece=='p'&&!m.captured&&!(r.captured&&r.captured!='p')&&ab","   const gp=mieux?csPerte(g0,o.pv0,e):null,gv=!!gp&&gp.p.some(k=>k!='p')&&csVrai(g0,gp,c,o.l,ap);\n   if(m.piece=='p'&&!m.captured&&!gv&&!(r.captured&&(r.captured!='p'||r.to==m.to))&&ab")
r("if(y&&csVrai(g0,y,c,o.l,ap))return R0('rate',`Tu pouvais gagner ${csDes(y.p)}${y.c.length?` contre ${csDes(y.c)}`:''} avec <b>${fr(mieux)}</b>.`)}","if(y&&csVrai(g0,y,c,o.l,ap))return{...R0('rate',`Tu pouvais gagner ${csDes(y.p)}${y.c.length?` contre ${csDes(y.c)}`:''} avec <b>${fr(mieux)}</b>.`),...(gv&&o.l>=330?{g:1}:{})}}")
r("return l===undefined||l-ap-100*csMat(g0,c)>=115*(v(y.p)-v(y.c))}","const n=v(y.p)-v(y.c);return l===undefined||l-ap-100*csMat(g0,c)>=115*n||/* la faute coute bien plus que la piece : c'est elle */n>=2&&l>=190*n&&y.c.every(k=>k=='p')}")
# « tu passes a cote » : pas si mon coup faisait deja la meme chose
r("if(u)return R0('rate',`Tu passes à côté de <b>${fr(w.san)}</b>. ${u}`)","const ca=u&&(u.match(/en [a-h][1-8]/g)||[]).pop(),um=ca?net(f,m,true,/fourchette|attaque|prends/):'';if(u&&!(um&&um.includes(ca)))return R0('rate',`Tu passes à côté de <b>${fr(w.san)}</b>. ${u}`)")

# ---- 17. les verdicts : pas de falaise quand on gagne encore largement, ni d'Erreur a un cheveu quand on reste bien
r("b>=450&&b<28e3?Math.min(d,90):d,biN=","b>=450&&b<28e3?Math.min(d,90):b>=300&&b<450?Math.min(d,90+(450-b)*1.6):b>=-60&&d<200?Math.min(d,165):d,biN=")

# ---- 18. un mat rate reste un mat : en revision, et dans le plan
r("c:cz&&cz.k=='rate'?'Occasion manquée':kind(f,z.san,ls)});","c:cz&&cz.k=='rate'?'Occasion manquée':kind(f,z.san,ls),s:c0.s,...(cz&&cz.mat?{mt:cz.mat}:{})});")
r("b:y.san,x:z.san,n:G.m.length-1,","b:y.san,x:z.san,n:G.m.length-1,...(cz&&cz.mat?{mt:cz.mat}:{}),")
r("o:'Contre '+b.n,c:'Occasion manquée'});if(warn)","o:'Contre '+b.n,c:'Occasion manquée',s:c0.s,...(cz.mat?{mt:cz.mat}:{})});if(warn)")
r("<b>${fr(done.san)}</b> ${expl(e.f,done,true)}</p>${ajMieux(e.f,done,e.b,ajx)}","<b>${fr(done.san)}</b> ${mtDit(e,done,ajx)}</p>${ajMieux(e.f,done,e.b,ajx)}",2)
r("/* ce que Kavi a deja dit d'un coup","/* e.mt : il y avait un mat en mt coups. Un autre coup accepte tout pres du premier mate aussi */mtDit=(e,v,d)=>!e.mt||new Chess(v.after||(g=>{g.move(v.san);return g.fen()})(new Chess(e.f))).in_checkmate()?expl(e.f,v,true):d<30?`${/\\+/.test(v.san)?'C\\'est échec, et le':'Le'} mat suit : en ${e.mt} coups, il ne peut plus l'éviter.`:`Tu gagnes aussi, mais il y avait un mat en ${e.mt} coups avec <b>${fr(e.b)}</b>.`,\npjMe=e=>e.mt?'mats':pjMotif(e.f,e.b),/* la partie etait deja perdue : rien a y apprendre */pjMort=e=>e.s!==undefined?e.s<=-600:(g=>pqMat(g,g.turn())<=-7)(new Chess(e.f)),\n/* ce que Kavi a deja dit d'un coup")
r(".map(e=>[pjMotif(e.f,e.b)]);if(P.imp",".map(e=>[pjMe(e)]);if(P.imp")
r("(pjDe(e.c)==c||pjMotif(e.f,e.b)==c),o=[];","(pjDe(e.c)==c||pjMe(e)==c),o=[];")
r("f.c==pjDe(e.c)||f.c==pjMotif(e.f,e.b)))","f.c==pjDe(e.c)||f.c==pjMe(e)))")
r("const L=ERR().slice().sort((a,b)=>(a.dm?1:0)-(b.dm?1:0)||d(a)-d(b)),F=pjDeux()","const L=ERR().filter(e=>!pjMort(e)).sort((a,b)=>(a.dm?1:0)-(b.dm?1:0)||d(a)-d(b)),F=pjDeux()")
# deja perdu : les coups qui se valent passent
r("if(o.jeu&&s<=-700&&v>-28e3&&s-v<80)return true;","if(o.jeu&&s<=-700&&v>-28e3&&s-v<Math.max(120,-.25*s))return true;")

# ---- 19. Non-stop : rate puis passe, c'est rate
r("if(!fait){S.l=[...S.l,[S.k,2]].slice(-40);if(!S.ca)S.m=nsElan(S.m||0,2);","if(!fait){const rat=S.p&&S.p.k==S.k&&S.p.m>0?0:2;S.l=[...S.l,[S.k,rat]].slice(-40);if(!rat){S.n=(S.n||0)+1;S.q=0}if(!S.ca)S.m=nsElan(S.m||0,rat);")

# ---- 20. ecrans
r("t.className='joue';t.textContent='joué';","t.className='joue';t.innerHTML='<i>joué</i>';")
r("font:700 clamp(12px,3.4vw,15px)/1 Figtree,sans-serif;color:#fff;background:#c22a1c;border-radius:6px;padding:3px 0}","height:12.5%;font:700 clamp(12px,3.4vw,15px)/1 Figtree,sans-serif;color:#fff}.joue i{display:block;font-style:normal;background:#c22a1c;border-radius:6px;padding:3px 0}")
r("return n?serS(n):'Pas commencée'}","return n?serS(n):P.ser&&P.ser.n?'À relancer':'Pas commencée'}")
r("'Vas-y, joue un coup'","'À toi, joue un coup'")
r("shell('Pépin',PRH[G.h][1],","shell('Pépin',PRH[G.h][1].replace('Pépin te laisse','Il te laisse').replace('Pépin a','Il a'),")
r("av!=document.body)av.focus({preventScroll:true});suMontre()}","av!=document.body)av.focus({preventScroll:true});/* un seul a la fois : le suivant laisse lire ce qu'il y a dessous */if(suFile.length)A.suP=Date.now()+18e4;suMontre()}")
r("if(de&&DM[de.k])L.push(","if(nb('ep'))L.push('Série <b>En prise ?</b> terminée');if(de&&DM[de.k])L.push(")
r("B.show(x,w,null);B.shake();$('#panel').innerHTML=tete+'<p class=\"say pnt\"","B.show(x,w,null);B.shake();$('#panel').innerHTML=tete.replace(/ (Pas celui-là|Ce n'est pas le coup de cette position célèbre)\\./,' <span class=\"pcl\" hidden>$&</span>')+'<p class=\"say pnt\"")
r("const e=$('#panel .pnt');if(!e)return;e.innerHTML=`${R.egal?`Ce coup","const e=$('#panel .pnt');if(!e)return;if(!R.egal||p.soft)document.querySelectorAll('#panel .pcl').forEach(x=>x.hidden=false);e.innerHTML=`${R.egal?`Ce coup")
# un resume de probleme qui oublie la piece gagnee
r("?'Ton pion arrive au bout, et le mat suit.':p.court||","?'Ton pion arrive au bout, et le mat suit.':pbGain(p)||p.court||")
r("/* un message en bas, avec un retour possible */","/* ce qu'on gagne vraiment, quand le resume parle d'autre chose */function pbGain(p){const t=p.court||'',k=/^Ton coup arrête sa menace/.test(t);if(!p.start||!p.mv||!k&&!(/était enfermée/.test(t)&&/\\+/.test(p.mv[0][0])))return'';const g=new Chess(p.start),P=[],C=[];for(const x of p.mv){const m=g.move(x[0]);if(!m||m.promotion)return'';if(m.captured)(m.color==p.side[0]?C:P).push(m.captured)}if(/#$/.test(p.mv[p.mv.length-1][0]))return'';const N=pnNet(P,C);return N.c.some(x=>x!='p')&&N.c.reduce((a,x)=>a+PVV[x],0)-N.p.reduce((a,x)=>a+PVV[x],0)>=2?`Tu gagnes ${csDes(N.c)}${N.p.length?` contre ${csDes(N.p)}`:''}.`:''}\n/* un message en bas, avec un retour possible */")

# la coche du set choisi tombait aussi dans son echiquier
r(".cfm button[aria-pressed=true] span::before",".cfm button[aria-pressed=true]>span::before")
# accueil defile : le menu passe sur un fond, plus sur les titres
r("b.classList.toggle('dk',y>Math.max(0,e-8));","b.classList.toggle('dk',y>(H.classList.contains('home')?16:Math.max(0,e-8)));")
# petit ecran, deux defaites de suite : trois boutons sur une ligne, le resultat reste visible
r("return[c?['Un adversaire plus calme',","const ct=innerHeight<620&&innerWidth<=innerHeight;return[c?[ct?'Plus calme':'Un adversaire plus calme',")
r("['Comprendre ce qui m\\'a battu',","[ct?'Comprendre':'Comprendre ce qui m\\'a battu',")
r("#ctl.egal button{flex:1 1 0}","#ctl.egal button{flex:1 1 0}@media(max-height:619px) and (max-aspect-ratio:1/1){#play:not(.pz) #ctl{gap:6px}#play:not(.pz) #ctl button:nth-child(3):last-child,#play:not(.pz) #ctl button:nth-last-child(3):first-child,#play:not(.pz) #ctl button:nth-last-child(2):nth-child(2){padding-inline:6px}}")

open('studio/app.html','w').write(h)
