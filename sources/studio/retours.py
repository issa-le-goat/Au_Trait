"""Retours d'issa, un bloc par point."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
def css(x):
    global h
    i=h.index('</style>\n<svg width');h=h[:i]+x+h[i:]
# 1. aucun texte ne cite une couleur qui change avec le theme
r("vers ${last.to}, est en jaune.","vers ${last.to}, est surligné.")
r("Les cases bleues montrent sa cage","Les cases surlignées montrent sa cage")
# 2. quand on se trompe, Kavi parle de ce qu'on est en train de faire
r("const pick=a=>a[Math.random()*a.length|0];","""const pick=a=>a[Math.random()*a.length|0];
/* conseils de calcul pour les problemes, le plan pour les ouvertures, neutre ailleurs */
const NOO=['Pas celui-là. Repense au plan.','Autre coup, autre plan.','Il a l\\'air bien, mais il ne suit pas l\\'idée.','Pas si vite, on a un plan à suivre.','Même les grands maîtres révisent celui-là.'],NON=['On respire, et on reprend.','C\\'est en se trompant qu\\'on retient.','Pas grave, on le refait.'];
const nope=()=>{const m=location.hash.match(/^#([a-z])-(\\d+)?/)||[],p=m[1]=='p'&&PUZZLES[m[2]];return m[1]=='o'?NOO:p&&p.c!='pion'?NOP:NON};""")
r("t.textContent=pick(w?YES:NOP)","t.textContent=pick(w?YES:nope())")
r("msg=alt?`<p><b>${fr(m.san)}</b> est jouable : c'est la variante « ${alt.name} ». Ici, on étudie un autre coup.</p>`:`<p><b>${fr(m.san)}</b> n'est pas le coup de cette variante.</p>`;if(tries>1&&mode=='test')hint=2;draw()}","if(tries>1&&mode=='test')hint=2;msg=`<p class=\"say\"><b>${fr(m.san)}</b> ${alt?`se joue aussi : c'est la variante « ${alt.name} ». Ici, on étudie un autre coup.`:\"n'est pas le coup de cette variante.\"}</p>${mode=='test'&&hint?'':`<p class=\"say\">Voici l'idée. ${L[ply][1]}</p>`}`;draw()}")
r("   h+=msg+`<p class=\"ask\">${mode=='learn'","   if(msg)h=msg;h+=`<p class=\"ask\">${mode=='learn'")
# 3. le theme d'un probleme ne s'affiche que si le joueur l'a choisi : il devoile l'idee
r("P.last={p:p.k};save();","P.last={p:p.k,c:!A.mix&&!A.ch&&!A.rev&&(A.th==p.c||(P.last||{}).p==p.k&&(P.last||{}).c==p.c)?p.c:0};if(P.last.c)A.th=P.last.c;save();")
r("{A.rev=null;A.ch=null;","{A.rev=null;A.ch=null;A.th=null;")
r("t:CATS.find(c=>c[0]==q.c)[1]+', n° '+(inC(q.c).indexOf(q)+1),s:'Reprendre le problème'","t:L.c==q.c?CATS.find(c=>c[0]==q.c)[1]+', n° '+(inC(q.c).indexOf(q)+1):q.side=='b'?'Aux noirs de jouer':'Aux blancs de jouer',s:'Reprendre le problème'")
i=h.index("function homeO(){");j=h.index("\n const sg=()=>",i);h=h[:j]+"\n A.th=(P.last||{}).c||null;"+h[j:]
i=h.index("function pageC([c,n,d]){");j=h.index("\nfunction pageM(",i);assert h[j-1]=="}";h=h[:j-1]+";A.th=c}"+h[j:]
r("p.c=='celebres'&&p.id?p.t:`${cat[1]}, n° ${no+1}`","p.c=='celebres'&&p.id?p.t:P.last.c?`${cat[1]}, n° ${no+1}`:'Problème'")
r("A.mix?'problemes':'c-'+p.c);B.flip","A.mix||!P.last.c?'problemes':'c-'+p.c);B.flip")
r("p.th.startsWith('Mat')&&!A.mix?p.th","p.th.startsWith('Mat')&&P.last.c?p.th")
# le programme du jour ne donne plus le theme de ses problemes
r("CATS.find(x=>x[0]==z.c)[1]],'Cinq problèmes']","'Thème surprise'],'Cinq problèmes']")
# a l'ouverture, la carte de reprise attendait la fin de l'animation et restait sur la premiere lecon
r(".then(()=>{if(/^#(p|c|d|r)/.test(location.hash)||",".then(()=>{const maj=()=>{const I=$('#intro');if(I&&I.dataset.o)return setTimeout(maj,300);if(/^#(p|c|d|r)/.test(location.hash)||")
r("scrollY<40&&!$('#intro')&&!(location.hash.length<2&&!(P.last&&P.last.p)&&!Object.keys(P.p).length)))route()});","scrollY<40&&!(location.hash.length<2&&!(P.last&&P.last.p)&&!Object.keys(P.p).length)))route()};maj()});")
# 4. pendant qu'on doit jouer un coup, aucun bouton bleu : l'action, c'est l'echiquier
r("['Avancer',()=>{if(turn){ply++;msg='';draw()}},'pri',!turn]","['Avancer',()=>{if(turn){ply++;msg='';draw()}},'',!turn]")
r("()=>{hint++;help=true;draw()},'pri',hint>1]","()=>{hint++;help=true;draw()},'',hint>1]")
r("['Indice',hint,'pri',busy||!my]","['Indice',hint,'',busy||!my]")
r("['Indice',()=>{helped=true;hint=w[0];draw()},'pri']","['Indice',()=>{helped=true;hint=w[0];draw()}]",2)
r("()=>{hint++;miss=1;draw()},'pri',hint>1||busy]","()=>{hint++;miss=1;draw()},'',hint>1||busy]")
r("['Indice',()=>{hint=b[0].m;draw()},'pri'","['Indice',()=>{hint=b[0].m;draw()},''")
r("go(LESS[i+1]?'l-'+(i+1):'mats'):playL(i,j+1),'pri',!ok]","go(LESS[i+1]?'l-'+(i+1):'mats'):playL(i,j+1),ok?'pri':'',!ok]")
# 5. nouveau joueur : une seule chose a faire, la premiere lecon
r("function homeO(){","""const neuf=()=>!Object.keys(P.o).length&&!Object.keys(P.p).length&&!Object.keys(P.m).length&&!Object.keys(P.ls||{}).length&&!Object.keys(P.bw||{}).length&&!P.game;
function homeO(){""")
r("const o=OPENINGS[0];return{go:'o-'+o.id+'-0'","const o=OPENINGS.find(o=>o.id==ORD[P.lvl||0][0])||OPENINGS[0];return{go:'o-'+o.id+'-0'")
i=h.index("function homeO(){");j=h.index('<h2 class="sec">Ouvertures</h2>',i);k=h.index("${(n=>n?`<button class=\"rv\"",i)
h=h[:k]+"${neuf()?`<div id=\"kc\"><div class=\"co big0\">${kavi('ok','in')}<p class=\"bul\"><b>Salut, moi c'est Kavi, ton coach.</b> On commence par là : cinq minutes, et tu sais quoi jouer dès le premier coup. Le reste arrive juste après.</p></div></div>`:`"+h[k:j]+"`}"+h[j:]
r('<button class="act" id="rnd">Réviser au hasard</button>',"${neuf()?'':'<button class=\"act\" id=\"rnd\">Réviser au hasard</button>'}")
r(" $('#rnd').onclick="," if($('#rnd'))$('#rnd').onclick=")
# 6. grand ecran : l'accueil passe en deux colonnes
i=h.index("function homeO(){");a='<div class="g"><div class="in"><button class="cont"';j=h.index(a,i);h=h[:j]+'<div class="g"><div class="in h2c"><div class="hl"><button class="cont"'+h[j+len(a):]
a='<h2 class="sec">Ouvertures</h2><div class="seg"';j=h.index(a,i);h=h[:j]+'</div><div class="hr">'+h[j:]
a="Ta progression reste sur cet appareil.</p></div></div>`);";j=h.index(a,i);h=h[:j]+"Ta progression reste sur cet appareil.</p></div></div></div>`);"+h[j+len(a):]
css("""@media(min-width:1000px){.home>.in,.h2c{max-width:1200px}.h2c{display:grid;grid-template-columns:minmax(0,400px) minmax(0,1fr);gap:0 48px;align-items:start}.home .in{min-height:340px}.hr{margin-top:-62px;position:relative;z-index:2}.hr .seg{margin-top:14px;max-width:460px}#list .hr .grid{grid-template-columns:repeat(auto-fill,minmax(176px,1fr));padding-block:14px}#list .hl .cont{grid-template-columns:92px minmax(0,1fr) 48px;padding:14px}}
""")
# 8. en partie sur grand ecran, la liste des coups est dans la colonne de droite
r("$('#play').style.cssText='';","$('#play').style.cssText='';$('#play').classList.toggle('pt',location.hash=='#partie');")
r("if(on)s.scrollLeft=on.offsetLeft-s.clientWidth/2}","s.classList.toggle('nr',g0turn=='b');if(on){s.scrollLeft=on.offsetLeft-s.clientWidth/2;const a=on.getBoundingClientRect(),b=s.getBoundingClientRect();s.scrollTop+=a.top-b.top-(s.clientHeight-a.height)/2}}")
css("""@media(min-width:1000px) and (min-height:560px){.pt #moves{display:grid;grid-template-columns:1fr 1fr;align-content:start;gap:2px 8px;height:33%;max-height:250px;padding-block:8px;overflow:hidden auto;scrollbar-width:thin;scrollbar-color:var(--z5) transparent}.pt #moves.nr button:first-child{grid-column:2}.pt #moves button{text-align:left;font-size:16px;min-height:36px;padding:6px 12px;border-radius:10px;opacity:1}.pt #moves .on{background:var(--za);color:var(--zi)}.pt #moves:empty::before{content:"Les coups s'affichent ici.";grid-column:1/-1;color:var(--zs);font-size:15px;padding:6px 0}}
""")
# 9. l'echiquier au clavier : fleches, Entree, Echap, et des cases qui se nomment
r("b.append(this.u);\n  for(let i=0;i<64;i++)","b.append(this.u);b.setAttribute('role','group');b.setAttribute('aria-label','Échiquier. Flèches pour te déplacer, Entrée pour choisir et jouer, Échap pour annuler.');this.kf=this.flip?'e7':'e2';\n  for(let i=0;i<64;i++)")
r("e.dataset.s=s;e.setAttribute('aria-label',s);","e.dataset.s=s;e.tabIndex=s==this.kf?0:-1;")
r("  b.oncontextmenu=e=>e.preventDefault();","""  const foc=s=>{this.kf=s;for(const q of b.querySelectorAll('.sq')){const k=q.dataset.s==s;q.tabIndex=k?0:-1;if(k)q.focus({preventScroll:true})}};
  b.onkeydown=e=>{const pr=document.querySelector('.pro'),D={ArrowLeft:[-1,0],ArrowRight:[1,0],ArrowUp:[0,1],ArrowDown:[0,-1]}[e.key];
   if(e.key=='Escape'){if(!pr&&!this.sel&&!this.pm.length&&!this.mk.length)return;e.preventDefault();e.stopPropagation();if(pr){pr.remove();this.pq=null;foc(this.kf)}this.sel=null;this.pm=[];this.mk=[];this.ghost();this.paint();return}
   if(!D||e.ctrlKey||e.metaKey||e.altKey)return;e.preventDefault();if(pr){const L=[...pr.querySelectorAll('button')],i=L.indexOf(document.activeElement);L[(i+(D[0]||-D[1])+L.length)%L.length].focus();return}
   const s=e.target.dataset.s||this.kf,[x,y]=xy(s),v=this.flip?-1:1,X=x+D[0]*v,Y=y+D[1]*v;if(X>=0&&Y>=0&&X<8&&Y<8)foc(nm(X,Y))};
  b.addEventListener('focusin',e=>{const s=e.target.dataset.s;if(s&&s!=this.kf){this.kf=s;for(const q of b.querySelectorAll('.sq'))q.tabIndex=q.dataset.s==s?0:-1}});
  b.oncontextmenu=e=>e.preventDefault();""")
# apres une promotion choisie au clavier, on revient sur la case
r("d.remove();if(then)return then(b.dataset.k);","d.remove();const q=$(`#board .sq[data-s=\"${s}\"]`);if(q)q.focus({preventScroll:true});if(then)return then(b.dataset.k);")
r("  for(const m of[...this.mk,...this.lv?[this.lv]:[]])if(m.f!=m.t){const[x,y]=ct(m.f)","  this.noms(VV);\n  for(const m of[...this.mk,...this.lv?[this.lv]:[]])if(m.f!=m.t){const[x,y]=ct(m.f)")
r(" arrow(...a){this.arr=a;"," /* « e4, pion blanc », lu par les lecteurs d'ecran */\n noms(V){const to=new Set(this.sel?this.legal(this.sel).map(m=>m.to):[]),N={P:['pion','blanc','noir'],N:['cavalier','blanc','noir'],B:['fou','blanc','noir'],R:['tour','blanche','noire'],Q:['dame','blanche','noire'],K:['roi','blanc','noir']};for(const q of $('#board').querySelectorAll('.sq')){const s=q.dataset.s,p=V[s],k=p&&(this.vk&&this.vk.get(p)||p.k),n=s+', '+(k?N[k[1]][0]+' '+N[k[1]][k[0]=='w'?1:2]:'vide')+(this.sel==s?', choisie':to.has(s)?', coup possible':'')+(this.pm.some(m=>m.t==s)?', prévu':'');if(q.getAttribute('aria-label')!=n)q.setAttribute('aria-label',n)}},\n arrow(...a){this.arr=a;")
css(""".sq:focus-visible{outline:4px solid var(--za);outline-offset:-4px;box-shadow:inset 0 0 0 6px #fff;z-index:3}
""")
open('studio/app.html','w').write(h)
