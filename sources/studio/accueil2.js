/* ==== l'accueil : une action, puis les raccourcis choisis ====
   P.rac : liste ordonnee des raccourcis, six au plus. Absente : ceux de rcDef */
const rcV=(n,un,pl=un+'s')=>`${n} ${n>1?pl:un}`,rcSu=()=>OPENINGS.reduce((a,o)=>a+o.vars.filter((v,i)=>P.o[o.id+'-'+i]==2).length,0),rcTo=OPENINGS.reduce((a,o)=>a+o.vars.length,0);
const RAC={
nonstop:['Non-stop','<path d="M13 2 5 13.500h6L10 22l9-12h-6.500z"/>',()=>P.hid?'À ton niveau':EL().toLocaleString('fr-FR')+' Elo'],
jouer:['Jouer','<path d="M7 4l13 8-13 8z"/>',()=>P.game?'Partie en cours':'Contre un bot'],
jour:['Position du jour','<path d="M4 20h16M7 20c.5-6 2-8 2-10M17 20c-.5-6-2-8-2-10M7 10h10l1-5H6zM12 5V1.500M10.300 3h3.400"/>',()=>P.jbf==jJour()?'Faite':'À toi de jouer'],
importer:['Mes parties','<circle cx="10.500" cy="10.500" r="7"/><path d="M15.800 15.800 21.500 21.500M7.500 10.500l2.200 2.200 3.800-4"/>',()=>{const n=cxErr().length;return n?rcV(n,'erreur')+' à revoir':P.imp&&P.imp.g&&!P.imp.demo?rcV(P.imp.g.length,'partie lue','parties lues'):'Chess.com, Lichess'}],
express:['Duel express','<circle cx="12" cy="13.500" r="8"/><path d="M12 9v4.500l3 2M9.500 2h5"/>',()=>xOk()?'Duel en cours':'Trois minutes'],
serie10:['Série de 10','<path d="M4 6h16M4 12h16M4 18h9"/>',()=>s10Rep()?'À reprendre':'À ton niveau'],
repertoire:['Ouvertures','<path d="M12 6C10 4 7 3.500 3 3.500V18c4 0 7 .5 9 2.500 2-2 5-2.500 9-2.500V3.500c-4 0-7 .5-9 2.500zM12 6v14.500"/>',()=>`${rcSu()} sur ${rcTo} par cœur`],
seance:['Ma séance','<rect x="4" y="5" width="16" height="16" rx="3"/><path d="M4 10h16M8.500 2.500v5M15.500 2.500v5M9 15.500l2.200 2.200 4-4.400"/>',()=>{const S=seOk()&&P.sea;return S&&S.f?'Finie pour aujourd\'hui':S&&S.r.length?'À reprendre':'Pas encore faite'}],
reviser:['Mes révisions','<path d="M20 11.500A8 8 0 1 0 17.500 18M20 5v6.500h-6.500"/>',()=>due().length?due().length+' à revoir':'Rien à revoir'],
mats:['Leçons','<path d="M12 4 2 9l10 5 10-5zM6 11.500V17c3.500 3 8.500 3 12 0v-5.500"/>',()=>'Stratégie et mats'],
course:['Course','<path d="M5 22V3h14l-3 5 3 5H5"/>',()=>'Trois erreurs, et stop'],
potes:['Défi du jour','<circle cx="9" cy="8" r="4"/><path d="M2 21c0-4 3-6.500 7-6.500s7 2.500 7 6.500M16 4.300a4 4 0 0 1 0 7.400M18.500 15.300c2.200.9 3.500 3 3.500 5.700"/>',()=>(P.df||{})[dkey()]?'Déjà fait':'Cinq problèmes'],
positions:['Mes positions','<path d="M6 3h12v18l-6-4.500L6 21z"/>',()=>favN()?rcV(favN(),'gardée'):'Aucune gardée']};
const rcDef=()=>P.lvl===0?['mats','repertoire','jouer','jour','serie10','nonstop']:['repertoire','jouer','nonstop','importer','jour','serie10'],
rcL=()=>{const L=Array.isArray(P.rac)?[...new Set(P.rac)].filter(k=>typeof k=='string'&&Object.hasOwn(RAC,k)).slice(0,6):[];return L.length?L:rcDef()},
rcI=k=>`<svg viewBox="0 0 24 24" aria-hidden="true">${RAC[k][1]}</svg>`;
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('.rct>button');if(b)journal('raccourci',{vers:b.dataset.go})},true);
/* une seule carte en plus, la plus utile */
function rcCarte(){const n=due().length;return rapCarte()||bkCarte()||(n?`<button class="rv" data-go="reviser"><b>${n}</b><span>${n>1?'choses à revoir':'chose à revoir'} aujourd'hui<small>Tes gaffes et ce que tu risques d'oublier</small></span></button>`:'')||moisCarte()||veCarte(1)||cuCarte()}
function kcBind(){const k=$('#kc'),J=jbOk();if(!k)return;k.onclick=e=>{const b=e.target.closest('[data-lvl]');if(b){P.lvl=+b.dataset.lvl;save()}else if(e.target.id=='chg')P.lvl=null;else if(e.target.id=='chm'){A.chm=!A.chm;$('#plm').hidden=!A.chm;e.target.setAttribute('aria-expanded',A.chm);return}else return;if(jbOk()!=J||$('.home'))return route();k.innerHTML=coachCard()}}
function homeO(){const c=last(),J=jbOk(),R=J&&jbRep(),l=lvOf(P.xp),D=cvS(P.xp).D,ps=P.ps?' '+esc(P.ps):'',h=new Date().getHours(),bj=h>=18||h<5?'Bonsoir':'Bonjour',nv=neuf()&&!J;
 list('ouvertures',top_('Au trait',`${bj}${ps}.<br>${cvMaj(cvTon(D))} t'attend.`,`<button class="lvb" data-go="sets">Niveau ${l}<span class="xpb"><i style="display:block;transform:scaleX(${l<SETS.length?(P.xp-need(l))/(need(l+1)-need(l)):1})"></i></span></button>${serPuce()}`,'aM','home').replace(/<div class="fl"><\/div><svg class="art".*?<\/svg>/s,cvHome)+`</div></header><div class="g"><div class="in hq"><div class="hl">
 <button class="act rcg" data-go="${R?R.go:c.go}"${R?' data-rep="1"':''}><small>${R?'Reprendre':c.s}</small><b>${R?R.t:c.t}</b></button>
 ${P.lvl==null?`<div id="kc">${coachCard()}</div>`:nv?`<div id="kc"><div class="co big0">${kavi('ok','in')}<p class="bul"><b>Salut, moi c'est Kavi${txC()?'.':', ton coach.'}</b> ${P.lvl===0?txC()?'On commence par les pièces.':'On commence par les pièces : quelques minutes, et tu sais faire échec et mat.':txC()?'Cinq minutes, et tu sais quoi jouer.':'On commence par là : cinq minutes, et tu sais quoi jouer dès le premier coup.'}</p></div></div>`:''}
 <div class="rct" role="group" aria-label="Mes raccourcis">${rcL().map(k=>`<button data-go="${k}">${rcI(k)}<span><b>${RAC[k][0]}</b><small>${RAC[k][2]()}</small></span></button>`).join('')}</div>
 <button class="chg" data-go="raccourcis">Choisir mes raccourcis</button>
 ${nv||P.lvl==null?'':`<div id="une">${rcCarte()}</div>`}
 <div class="mn"><button data-go="repertoire"><span><b>Toutes les ouvertures</b><small>${rcSu()} variante${rcSu()>1?'s':''} par cœur, sur ${rcTo}</small></span><i aria-hidden="true">›</i></button><button data-go="jour"><span><b>Ma journée</b><small>La position du jour, ta séance et tes chiffres</small></span><i aria-hidden="true">›</i></button></div></div></div></div>`);
 cqGuette();bkCBind();cuBind();rapBind();kcBind();A.th=(P.last||{}).c||null}
/* la journee : la position a jouer, la seance, le rythme, les chiffres */
function pageJour(){const J=jbOk(),n=o=>Object.keys(o).length,s=x=>x>1?'s':'',a=rcSu(),b=n(P.p),m=n(P.m);
 list('ouvertures',top_('Ma journée','Une position, ta séance, et tu peux t\'arrêter là.','<button class="back" data-go="ouvertures">‹ Accueil</button>','aQ')+`</div></header><div class="g"><div class="in h2c"><div class="hl">${J?jbHtml():''}<div id="kc">${coachCard()}</div>${smCarte()}<div class="nums"><div><b>${a}</b>variante${s(a)} par cœur, sur ${rcTo}</div><div><b>${b}</b>problème${s(b)} résolu${s(b)}</div><div><b>${m}</b>mat${s(m)} réussi${s(m)}, sur ${MATES.length}</div></div><div id="moz">${moisCarte()}</div>${veCarte(1)||veCarte()}</div></div></div>`);
 jbBind();smBind();kcBind()}
/* le repertoire */
function pageRep(){const all=OPENINGS.flatMap(o=>o.vars.map((v,i)=>o.id+'-'+i));P.seg=P.seg||'w';
 const sec=s=>OPENINGS.filter(o=>s=='x'?o.vs:!o.vs&&o.side==s).map(o=>{const st=o.vars.map((v,i)=>P.o[o.id+'-'+i]||0),d=st.filter(x=>x==2).length;return`<button class="it" data-go="o-${o.id}">${mini(fenOf(o.vars[0].mv,parse(o.trunk).length),o.side=='b')}<h3>${o.name}</h3><span class="pips" aria-hidden="true">${st.map(x=>`<i class="${['','v','s'][x]}"></i>`).join('')}</span><span class="st ${d==st.length?'done':''}">${d} sur ${st.length} par cœur</span></button>`}).join('');
 list('ouvertures',top_('Ouvertures',`${rcSu()} variante${rcSu()>1?'s':''} par cœur, sur ${rcTo}.`,'<button class="back" data-go="ouvertures">‹ Accueil</button>','aN')+`</div></header><div class="g"><div class="in"><div class="seg" role="group" aria-label="Choisir un camp">${SG.map(([v,t])=>`<button data-v="${v}">${t}</button>`).join('')}<span class="thumb" style="--n:3"></span></div><p class="foot" id="sgt"></p><div class="grid" id="og"></div>${neuf()?'':'<button class="act sec2" id="rnd">Réviser au hasard</button>'}</div></div>`);
 const sg=()=>{$('#og').innerHTML=sec(P.seg);document.querySelectorAll('.seg button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v==P.seg));$('#sgt').textContent={w:'Tu joues les blancs.',b:'Tu joues les noirs.',x:"Ton adversaire joue une de ces ouvertures : voici quoi répondre."}[P.seg]};sg();
 const si=()=>SG.findIndex(s=>s[0]==P.seg),th=$('.seg .thumb');th.style.setProperty('--i',si());const sw=(b,p)=>{const a=p??si();P.seg=SG[b][0];save();sg();slide(th,a,b)};drag($('.seg'),th,3,si,sw);
 $('.seg').onclick=e=>{const b=e.target.closest('button');if(b&&!$('.seg').dataset.mv)sw(SG.findIndex(s=>s[0]==b.dataset.v))};
 if($('#rnd'))$('#rnd').onclick=()=>{const s=all.filter(x=>P.o[x]),q=s.length?s:all;A.next=s.length?'test':'learn';go('o-'+q[Math.random()*q.length|0])}}
/* choisir ses raccourcis : on touche dans l'ordre voulu */
function pageRac(){list('ouvertures',top_('Raccourcis','Touche ce que tu veux garder sur l\'accueil, dans l\'ordre que tu préfères. Six au plus.','<button class="back" data-go="ouvertures">‹ Accueil</button>','aR')+`</div></header><div class="g"><div class="in"><p id="rcs" role="status"></p><div class="rcc" id="rcc">${Object.keys(RAC).map(k=>`<button data-k="${k}">${rcI(k)}<b>${RAC[k][0]}</b><em aria-hidden="true"></em></button>`).join('')}</div><button class="act" data-go="ouvertures">C'est bon</button><button class="chg" id="rcr">Remettre ceux du début</button></div></div>`);
 const maj=t=>{const L=rcL();document.querySelectorAll('#rcc button').forEach(b=>{const i=L.indexOf(b.dataset.k);b.setAttribute('aria-pressed',i>=0);b.lastChild.textContent=i<0?'':i+1});$('#rcs').textContent=t||`${L.length} sur 6`};maj();
 $('#rcc').onclick=e=>{const b=e.target.closest('[data-k]');if(!b)return;const k=b.dataset.k,L=[...rcL()],i=L.indexOf(k);if(i>=0){if(L.length<2)return maj('Garde au moins un raccourci.');L.splice(i,1)}else{if(L.length>5)return maj('Déjà six. Enlèves-en un d\'abord.');L.push(k)}P.rac=L;save();maj(`${L.length} sur 6. « ${RAC[k][0]} » ${i>=0?'n\'est plus':'est'} sur l'accueil.`)};
 $('#rcr').onclick=()=>{delete P.rac;save();maj('Les raccourcis du début sont revenus.')}}
/* en bas du profil : revoir le debut, et les credits */
const rcPied=()=>`<h2 class="sec">À propos</h2><p class="foot"><button id="re" style="text-decoration:underline;min-height:44px">Revoir l'animation d'ouverture</button><br><button id="rob" style="text-decoration:underline;min-height:44px">Revoir la présentation</button><br>Pièces du set Atelier : dessinées pour l'appli. Pièces classiques : Colin M.L. Burnett (licence BSD). Règles du jeu : chess.js (Jeff Hlywa). Problèmes : base ouverte de Lichess (CC0). Ta progression reste sur cet appareil.</p>`,
rcPiedB=()=>{const f=g=>()=>{go('ouvertures');setTimeout(()=>{scrollTo(0,0);g()},80)};$('#re').onclick=f(()=>intro());$('#rob').onclick=f(()=>onboard(1))};
