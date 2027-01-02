# tour 12 : les envies des quatre profils, sans serveur. Passe apres tour11.py
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)

# ---- 1. mes parties contre les bots : la liste, et le bilan complet de chacune
r("rlDe=id=>P.imp&&P.imp.g.find(g=>g.id==id),","""/* une partie contre un bot, tiree de P.em, sous la forme des parties lues. Ses notes restent en memoire, rien n'est garde en plus */rbC=new Map(),
rbId=e=>{let n=7;for(const c of e.m+'|'+e.d+'|'+e.o)n=(n*31+c.charCodeAt(0))>>>0;return'b'+n.toString(36)},
rbL=()=>(P.em||[]).filter(e=>e&&e.m&&/^[wb]$/.test(e.me)).slice().reverse(),
rbDe=id=>{if(!rbC.has(id)){const e=rbL().find(e=>rbId(e)==id);if(!e)return null;rbC.set(id,{id,bot:1,me:e.me,r:e.r=='w'?'g':e.r=='l'?'p':'n',o:e.o,d:e.d,m:e.m,L:{k:0,i:0},bl:[]})}return rbC.get(id)},
rlDe=id=>id[0]=='b'?rbDe(id):P.imp&&P.imp.g.find(g=>g.id==id),""")
r("const G=rlDe(id);if(!G)return go('importer');","const G=rlDe(id),ou=id[0]=='b'?'parties':'importer';if(!G)return go(ou);")
r("shell('Bilan',`Contre ${nom}`,'importer')","shell('Bilan',`Contre ${nom}`,ou)")
r("pan.innerHTML=h},fin=()=>go('importer');","pan.innerHTML=h},fin=()=>go(ou);")
r("const lus=P.imp.g.filter(","const lus=(P.imp?P.imp.g:[]).filter(")
r("function pageE(){","""function pageParties(){const L=rbL(),N=[...new Set(L.map(e=>e.o))],f=N.includes(A.rbf)?A.rbf:'',V=L.filter(e=>!f||e.o==f),b=f&&bots().find(b=>b.n==f),T={w:['V','g'],l:['D','p']};
 list('jouer',top_('Mes parties contre les bots',L.length?`Touche une partie pour la revoir coup par coup, avec tes erreurs.`:'Finis une partie contre un bot, et elle apparaîtra ici.','<button class="back" data-go="jouer">‹ Jouer</button>','aK')+`</div></header><div class="g"><div class="in">${N.length>1?`<div class="chips" id="rbf" role="group" aria-label="Adversaire"><button data-o="" aria-pressed="${!f}">Tous</button>${N.map(n=>`<button data-o="${esc(n)}" aria-pressed="${n==f}">${esc(n)}</button>`).join('')}</div>`:''}${b&&scTxt(b)?`<p class="say o">Score total : ${scTxt(b)}.</p>`:''}<div class="gm cxo rlp">${V.map(e=>{const[t,c]=T[e.r]||['N','n'],q=emOf(e);return`<div><i class="${c}">${t}</i><span><b>${esc(e.o)}</b><small>${e.me=='w'?'Blancs':'Noirs'}, ${q.u}</small></span><button data-go="relire-${rbId(e)}" aria-label="Revoir : ${esc(q.t)}, ${q.u}">Revoir</button></div>`}).join('')}</div>${L.length?'<p class="foot">Tes 40 dernières parties d\\'au moins six coups.</p>':''}</div></div>`);
 if($('#rbf'))$('#rbf').onclick=e=>{const b=e.target.closest('[data-o]');if(b){A.rbf=b.dataset.o;pageParties()}}}
function pageE(){""")
r("ajRoute=(h,a)=>{const s=h.slice(a[0].length+1);","ajRoute=(h,a)=>{const s=h.slice(a[0].length+1);if(h=='parties'){pageParties();return 1}if(h=='mes-erreurs'){pageChoix();return 1}if(h=='objectif'){playObj();return 1}")
r("ajMn([['poser','Partir de ma position',","ajMn([...(rbL().length?[['parties','Mes parties contre les bots',`${rbL().length} partie${ajS(rbL().length)} à revoir`]]:[]),['poser','Partir de ma position',")

# ---- 2. le score contre chaque bot
r("ajCourt=b=>AJC[b.id]||b.n,","ajCourt=b=>AJC[b.id]||b.n,/* « Toi 1, Dia 3 » */scTxt=b=>{const x=(P.bt||{})[b.id];return!x||!(x.w+x.n+x.l)?'':`Toi ${x.w}, ${esc(ajCourt(b))} ${x.l}${x.n?`, ${x.n} nulle${ajS(x.n)}`:''}`},")
r("${R.s=='Revanche'?'Vous avez un compte à régler.'","${R.s=='Revanche'?`Vous avez un compte à régler.${scTxt(R.b)?` ${scTxt(R.b)}.`:''}`")
r("esc((over=='w'?ph('x'):over=='l'?ph('w'):'')||'Bonne partie.'))+ajPreuve(G,over)","esc((over=='w'?ph('x'):over=='l'?ph('w'):'')||'Bonne partie.'))+(!G.rp&&!OD(b)&&scTxt(b)?`<p class=\"say o sco\">${scTxt(b)}.</p>`:'')+ajPreuve(G,over)")
r("const leR=OD(b)?'':ajRappel(G),","const leR=OD(b)?'':ajRappel(G)+(!G.rp&&!G.f0&&G.m.length<2&&scTxt(b)?`<p class=\"say o sco\">${scTxt(b)}.</p>`:''),")

# ---- 3. la fleche : ce que mon coup vient d'ouvrir
r("if(D&&!T.includes(D.t))o.splice(","if(D&&!T.includes(D.t)&&typeof A=='object'&&A)A.exo={k:f+'|'+v.san,s:D.s,t:D.t};if(D&&!T.includes(D.t))o.splice(")
r("cj=null,czR=null,film=0,over=''","cj=null,czR=null,ouvr=null,film=0,over=''")
r("let w0=expl(f0,ls,true);const bn=","A.exo=null;let w0=expl(f0,ls,true);ouvr=A.exo?{...A.exo,n:G.m.length}:null;const bn=")
r("else{if(ht)B.arrow([ht.from,ht.to]);","else{if(ht)B.arrow([ht.from,ht.to]);else if(ouvr&&!bad&&!G.sf&&!OD(b)&&G.m.length-ouvr.n<2&&G.m.length>=ouvr.n&&(x=>x&&x.color==me)(g.get(ouvr.s))&&(x=>x&&x.color==op)(g.get(ouvr.t))&&hits(g,ouvr.s).includes(ouvr.t))B.arrow([ouvr.s,ouvr.t,'var(--zw)']);")

# ---- 4. en revision, le mat se joue jusqu'au bout
r("function playE(id){","""/* la suite d'un mat : il se defend du mieux qu'il peut, et chaque coup doit garder le mat. bts : les boutons de sortie */
function mtSuite(e,v,bts){const T1=++T,vif=()=>T==T1,pan=$('#panel'),me=v.color;let g=new Chess(e.f),last=g.move(v.san),n=0,ind=0,msg='';
 const fini=(h,t)=>{B.show(g,last,null);pan.innerHTML=`<h2 class="good">${h}</h2><p class="say" role="status">${t}</p>`;ctl(bts);$('#ctl .pri')?.focus({preventScroll:true})};
 const moi=()=>{B.show(g,last,joue);pan.innerHTML=`${msg}<p class="ask" role="status">${n>1?`Mat en ${n} coups. À toi.`:'Mate-le.'}</p>`;ctl([['Arrêter',()=>{T++;ctl(bts);pan.innerHTML='<p class="say">Le mat reste à trouver. Cette position reviendra.</p>'}],[ind?'Montrer le coup':'Indice',async()=>{const a=await sfPv(g.fen(),400,null,10).catch(()=>null);if(!vif()||!a)return;const m=new Chess(g.fen()).move(a.pv[0]);ind++;B.arrow(ind>1?[m.from,m.to]:[m.from])},'',ind>1]])};
 const lui=async()=>{B.show(g,last,null);pan.innerHTML='<p class="say" role="status">Il se défend…</p>';ctl([]);const a=await sfPv(g.fen(),350,null,10).catch(()=>null);if(!vif())return;if(!a||a.s>-28e3)return fini('Bon coup.','La partie est gagnée.');await new Promise(y=>setTimeout(y,calm()?0:450));if(!vif())return;last=g.move(a.pv[0]);n=Math.max(1,Math.ceil((3e4+a.s)/2));msg=`<p class="say">Il joue <b>${fr(last.san)}</b>.</p>`;ind=0;moi()};
 async function joue(m){const c=new Chess(g.fen()),w=c.move(m);if(c.in_checkmate()){g=c;last=w;snd('ok',.1);journal('mat_joue');return fini('Échec et mat !','Tu l\\'as joué jusqu\\'au bout.')}B.show(c,w,null);pan.innerHTML='<p class="say" role="status">Je vérifie…</p>';ctl([]);const a=c.game_over()?null:await sfPv(c.fen(),450,null,12).catch(()=>null);if(!vif())return;if(a&&a.s<=-28e3){g=c;last=w;return lui()}B.shake();msg=`<p class="say"><b>${fr(w.san)}</b> ${c.in_stalemate()?'fait pat : la partie serait nulle.':'laisse passer le mat.'} Cherche encore.</p>`;moi()}
 lui()}
function playE(id){""")
r("ctl(done&&enSea()?seBtn():done?[[A.rev?(A.rev.length?'Révision suivante':'Terminer'):'Mes gaffes',()=>A.rev?nextRev():go('reviser'),'pri']]:","const bE=done&&enSea()?seBtn():done?[[A.rev?(A.rev.length?'Révision suivante':'Terminer'):'Mes gaffes',()=>A.rev?nextRev():go('reviser'),'pri']]:0;ctl(bE&&e.mt>1&&ajx<30&&!g.in_checkmate()?[[bE[0][0],bE[0][1]],['Jouer le mat',()=>mtSuite(e,done,bE),'pri']]:bE?bE:")

# ---- 5. alerte de repetition quand je gagne
r("h+=ajR50(g.fen())+(mnO?","h+=(my&&!busy&&!G.sf&&!OD(b)&&d>1?ajRep(G,g):'')+ajR50(g.fen())+(mnO?")
r("function playB(){","""/* j'ai l'avantage, et la partie tourne en rond : la position revient pour la troisieme fois au prochain tour, ou un de mes coups la ramene */
const ajRep=(G,g)=>{const k=f=>f.split(' ').slice(0,3).join(' '),x=G.f0?new Chess(G.f0):new Chess(),N={};N[k(x.fen())]=1;for(const s of G.m){x.move(s);const q=k(x.fen());N[q]=(N[q]||0)+1}const L=g.moves().filter(s=>{const y=new Chess(g.fen());y.move(s);return N[k(y.fen())]>=2});return L.length?`<p class="say rpt" role="status">Attention : <b>${fr(L[0])}</b> ramène la même position pour la troisième fois, et la partie serait nulle. Tu as l'avantage, change de coup.</p>`:N[k(g.fen())]>=2?'<p class="say rpt" role="status">Cette position est déjà arrivée deux fois. Encore une fois, et la partie est nulle. Tu as l\\'avantage, change de plan.</p>':''};
function playB(){""")

# ---- 6. plan express, erreurs choisies, mini-partie
r("pjFais=()=>{const F=pjDeux(),","pjFais=(ex=0)=>{if(ex){/* trois minutes : une erreur, trois positions du point faible, une menace */const c=pjDeux()[0].c,P3=c=='enprise'?pjMen('cd').slice(0,3):pjBloc(c,3),D=[...pjErr().slice(0,1).map(e=>({t:'e',k:e.i})),...P3];return[...D,...pjMen('cdfm').filter(x=>!D.some(y=>y.t==x.t&&y.k==x.k)).slice(0,1)]}const F=pjDeux(),")
r("m:P.o[o.k]?'test':'learn'}]},\n/* la carte","m:P.o[o.k]?'test':'learn'},{t:'mp',k:'mp'}]},\n/* la carte")
r("const l=pjFais();if(!l.length)","const ex=A.sx?1:0,l=pjFais(ex);A.sx=0;if(!l.length)")
r("P.sea={d:jJour(),t:Date.now(),l,i:0,r:[],","P.sea={d:jJour(),t:Date.now(),l,i:0,r:[],...(ex?{ex:1}:{}),")
r("const seH=s=>{if(s.t=='ep')return'enprise';","const seH=s=>{if(s.t=='mp')return'objectif';if(s.t=='ep')return'enprise';")
r("if(nb('ep'))L.push(","if(nb('mp'))L.push(ok('mp')?'Mini-partie : <b>avantage gardé</b>':'Mini-partie jouée');if(nb('ep'))L.push(")
r("if(O)L.push([nomO,O.name,ok('ouv')==1])}","if(O)L.push([nomO,O.name,ok('ouv')==1]);if(nb('mp'))L.push(['Mini-partie','Garde ton avantage.',ok('mp')==1])}")
r("${o.p}`])}\n return`<section class=\"pj\"","${o.p}`]);L.push(['Une mini-partie','Tu as l\\'avantage : garde-le six coups.'])}\n return`<section class=\"pj\"")
r("Environ 10 minutes","Environ 12 minutes",3)
r("data-go=\"seance\">${cours?'Reprendre':'Commencer'}</button></section>`","data-go=\"seance\">${cours?'Reprendre':'Commencer'}</button>${cours?'':`<button class=\"act sec2\" id=\"seax\" data-go=\"seance\" data-sx>Version 3 minutes</button>${pjPeut().length>1?'<button class=\"chg\" data-go=\"mes-erreurs\">Choisir mes erreurs</button>':''}`}</section>`")
r("pjErr=()=>{const S=SR(),","/* celles que je peux choisir, la plus recente d'abord */pjPeut=()=>ERR().filter(e=>!e.dm&&!pjMort(e)).slice(-24).reverse(),pjMes=()=>P.pje&&P.pje.d==jJour()?P.pje.l.map(i=>ERR().find(e=>e.i==i)).filter(Boolean).slice(0,3):[],\npjErr=()=>{const mi=pjMes();if(mi.length)return mi;const S=SR(),")
r("E.some(e=>e.dm)?'Prises dans les parties de démonstration.'","pjMes().length?'Celles que tu as choisies.':E.some(e=>e.dm)?'Prises dans les parties de démonstration.'")
r("function seGo(){","""document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-go=seance]');if(b)A.sx=b.hasAttribute('data-sx')?1:0},{capture:true});
function pageChoix(){const L=pjPeut();if(!L.length||seOk())return go('ouvertures');const C=new Set((pjMes().length?pjMes():pjErr()).map(e=>e.i).filter(i=>L.some(e=>e.i==i)));
 const f=()=>{document.querySelectorAll('#pch button').forEach(b=>{const o=C.has(b.dataset.i);b.setAttribute('aria-pressed',o);b.querySelector('.st').textContent=o?'✓ Dans le plan':b.dataset.c});$('#pcn').textContent=C.size?`${C.size} sur 3 choisie${C.size>1?'s':''}.`:'Choisis au moins une erreur.';$('#pco').disabled=!C.size};
 list('ouvertures',top_('Mes erreurs du jour','Choisis jusqu\\'à trois positions à rejouer dans ton plan.','<button class="back" data-go="ouvertures">‹ Accueil</button>','aK')+`<button class="act" id="pco">Valider</button></div></header><div class="g"><div class="in"><p id="pcn" role="status"></p><div class="grid" id="pch">${L.map(e=>`<button class="it" data-i="${e.i}" data-c="${esc(e.c||'')}">${mini(e.f,e.f.split(' ')[1]=='b')}<h3>${esc(e.o)}</h3><p>Tu as joué ${fr(e.y)}</p><span class="st"></span></button>`).join('')}</div></div></div>`);f();
 $('#pch').onclick=x=>{const b=x.target.closest('[data-i]');if(!b)return;const i=b.dataset.i;if(C.has(i))C.delete(i);else if(C.size>2)return avis('Trois au plus. Retires-en une d\\'abord.');else C.add(i);f()};
 $('#pco').onclick=()=>{P.pje={d:jJour(),l:[...C]};save();journal('erreurs_choisies',{n:C.size});go('ouvertures')}}
/* ==== la mini-partie du plan ==== une position ou j'ai l'avantage, tiree de mes erreurs corrigees ou d'un probleme de mon point faible. Six coups a tenir, ou le mat */
const OBN=6;async function objPos(vif,deja){const c=pjDeux()[0].c,K=[];for(const s of P.sea.l)if(s.t=='e'){const e=ERR().find(e=>e.i==s.k);if(e)K.push([e.f,[e.b]])}
 const v=EL(),Q=PUZZLES.filter(p=>p.start&&p.mv&&!p.soft&&p.mv.length%2&&['fourchettes','clouages','enfilades','decouvertes','avantage','prise'].includes(p.c)&&Math.abs(prt(p)-v)<350);for(const p of[...Q.filter(p=>p.c==c).sort(()=>Math.random()-.5).slice(0,4),...Q.sort(()=>Math.random()-.5).slice(0,8)])K.push([p.start,p.mv.map(m=>m[0])]);
 for(const[f,M]of K){const g=new Chess(f),me=g.turn();if(!M.every(m=>g.move(m))||g.game_over()||g.turn()==me)continue;if((g.fen().split(' ')[0].match(/[nbrqNBRQ]/g)||[]).length<4)continue;const a=await sfPv(g.fen(),300,null,10).catch(()=>null);if(!vif())return null;if(a&&a.s<=-200&&a.s>=-900)return{f:g.fen(),me}}return null}
async function playObj(){if(!enSea())return go('ouvertures');const T1=T,vif=()=>T==T1,S=P.sea,st=S.l[S.i];shell('Mini-partie','Garde ton avantage','ouvertures');B.cr=false;B.init();$('#moves').innerHTML='';const pan=$('#panel');
 if(!st.f){B.show(new Chess(),null,null);pan.innerHTML='<p class="say" role="status">Je cherche une position…</p>';ctl([]);const p=await objPos(vif);if(!vif())return;if(!p){S.r[S.i]=null;save();return seSuite()}st.f=p.f;st.me=p.me;save()}
 const me=st.me,lv=LVL[EL()<700?1:EL()<1000?2:EL()<1300?3:EL()<1600?4:5];let g=new Chess(st.f),last=null,n=0,miss=0,av=null,txt='';B.flip=me=='b';B.init();
 const but=()=>`<p class="ask" role="status">${n?`Encore ${OBN-n} coup${ajS(OBN-n)}.`:`Tu as l'avantage. Garde-le ${OBN} coups, ou mate.`}</p>`;
 const fin=(ok,h,t)=>{B.show(g,last,null);seFait(ok);journal('mini_partie',{reussi:!!ok,coups:n});pan.innerHTML=`<h2 class="${ok?'good':''}" role="status">${h}</h2><p class="say">${t}</p>`;ctl(seBtn());$('#ctl .pri').focus({preventScroll:true})};
 const moi=()=>{B.show(g,last,joue);pan.innerHTML=txt+but();ctl([['Arrêter',()=>fin(0,'On s\\'arrête là.','Demain, une autre position.')]])};
 const lui=async()=>{B.show(g,last,null);pan.innerHTML='<p class="say" role="status">Il réfléchit…</p>';ctl([]);const a=await ask({fen:g.fen(),...lv});if(!vif())return;const m=a&&a.m&&g.move({...a.m,promotion:a.m.promotion||'q'});if(!m)return fin(1,'Avantage gardé.','Il n\\'a plus de coup.');last=m;if(g.game_over())return fin(0,g.in_checkmate()?'Il t\\'a maté.':'Partie nulle.','Ton avantage est parti. Demain, une autre position.');txt=`<p class="say">Il joue <b>${fr(m.san)}</b>.</p>`;moi()};
 async function joue(m){const f0=g.fen(),c=new Chess(f0),w=c.move(m);if(c.in_checkmate()){g=c;last=w;n++;return fin(!miss,'Échec et mat !','Encore mieux que l\\'objectif.')}B.show(c,w,null);pan.innerHTML='<p class="say" role="status">Je vérifie…</p>';ctl([]);const a=c.game_over()?null:await sfPv(c.fen(),450,null,12).catch(()=>null);if(!vif())return;
  /* le moteur n'a pas repondu : on ne reproche rien */
  if(c.game_over()||a&&-a.s<100){miss=1;B.shake();const k=a?cause(f0,w.san,mk(new Chess(c.fen()),a.pv[0]),a.s,'',{grave:1,pv:a.pv,l:300}).t:'La partie serait nulle.';pan.innerHTML=`<h2>Ton avantage s'en va.</h2><p class="say"><b>${fr(w.san)}</b> ${k||`Il répond <b>${fr(a.pv[0])}</b>.`}</p>`;return ctl([['Arrêter',()=>fin(0,'On s\\'arrête là.','Demain, une autre position.')],['Reprendre ce coup',()=>{txt='';moi()},'pri']])}
  g=c;last=w;n++;if(n>=OBN)return fin(!miss,miss?'Objectif atteint, avec de l\\'aide.':'Avantage gardé !',miss?'Tu as repris ton coup, puis tenu jusqu\\'au bout.':`${OBN} coups sans le lâcher.`);lui()}
 if(g.turn()==me)moi();else lui()}
function seGo(){""")

r('.pj{margin-top:18px;','#pch [aria-pressed=true]{outline:3px solid var(--za);outline-offset:2px}.pj{margin-top:18px;')

# ---- 7. petits restes du tour 11
r("bkDe('sets',{profil:'Profil'},","bkDe('sets',{profil:'Profil',...(A.fbi&&!P.game?{partie:'Ma partie'}:{})},")
r("else A.ul=0},calm()?0:600)}","else A.ul=0},calm()?0:150)}")
r("<div><b>${c('p')}</b>problème${c('p')>1?'s':''} raté${c('p')>1?'s':''}</div>","${(q=>{const n=c('p')||q;return`<div><b>${n}</b>problème${ajS(n)} raté${ajS(n)}${c('p')||!q?'':', pour demain'}</div>`})(Object.keys(SR()).filter(k=>k[0]=='p'&&SR()[k].d>Date.now()&&SR()[k].d<Date.now()+DAY&&!SR()[k].b).length)}")
# le tournant : un coup qui change vraiment les chances de gagner
r("return r&&r.l>=120?r:null}\n/* ==== duel express","return r&&r.l>=120&&r.d>=.05?r:null}\n/* ==== duel express")

open('studio/app.html','w').write(h)
