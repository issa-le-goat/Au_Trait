/* ==== mon habitude de la semaine ==== une seule, tiree de mes vraies parties importees.
   P.hb {c : type d'erreur, t : debut, n : fois, g : parties lues, b : {n, g} avant, j : [jours ou l'exercice est fait]}. Regles pures, testees par outils/semaine.js */
const HBMIN=5,HBN=8,HBJ=7,
hbT=g=>g.t||Date.parse(g.d+'T12:00:00Z')||0,hbNb=(G,c)=>G.reduce((a,g)=>a+g.bl.filter(b=>b.c==c).length,0),
/* l'erreur qui revient le plus dans les 20 dernieres parties. A egalite, la plus chere. Rien sous 5 parties ou 3 fois */
hbChoix=(G,sauf)=>{const L=G.slice().sort((a,b)=>hbT(b)-hbT(a)).slice(0,20);if(L.length<HBMIN)return null;const o={};L.forEach(g=>g.bl.forEach(b=>{const x=o[b.c]=o[b.c]||{c:b.c,n:0,l:0};x.n++;x.l+=b.l}));const T=Object.values(o).filter(x=>x.n>2).sort((a,b)=>b.n-a.n||b.l-a.l),r=T.find(x=>x.c!=sauf)||T[0];return r?{c:r.c,n:r.n,g:L.length}:null},
/* les parties jouees depuis le debut */
hbApres=(G,H)=>{const L=G.filter(g=>hbT(g)>H.t);return{n:hbNb(L,H.c),g:L.length}},
/* 'peu' : pas assez de parties, 'moins' : baisse nette (au moins 30 %, et peu de chances que ce soit le hasard), 'plus' : hausse nette, 'pareil' sinon */
hbDit=(b,a)=>{if(b.g<HBN||a.g<HBN)return'peu';const x=b.n/b.g,y=a.n/a.g,z=(x-y)/Math.sqrt(b.n/b.g**2+a.n/a.g**2||1);return z>=2&&y<=.7*x?'moins':z<=-2&&x<=.7*y?'plus':'pareil'};
/*FINHB*/
const hbG=()=>P.imp&&!P.imp.demo?P.imp.g:[],hbNeuf=sauf=>{const x=hbChoix(hbG(),sauf);if(!x)return null;P.hb={c:x.c,t:Date.now(),n:x.n,g:x.g,b:{n:x.n,g:x.g},j:[]};save();journal('habitude_debut',{type:x.c});return P.hb},
hbFinie=H=>Date.now()-H.t>=HBJ*DAY,hbV=x=>(Math.round(x.n/x.g*10)/10+'').replace('.',','),
hbFait=()=>{const H=P.hb,j=jJour();if(H&&!H.j.includes(j)){H.j.push(j);save();journal('habitude_exercice')}},
/* la carte de Ma journee */
hbCarte=()=>{const tete='<h2>Mon habitude de la semaine</h2>',G=hbG();if(!P.hb&&!hbNeuf())return`<section class="pj hbc" aria-label="Mon habitude de la semaine">${tete}<p>${G.length?G.length<HBMIN?`Il faut ${HBMIN} parties pour la choisir. Tu en as ${G.length}.`:'Aucune erreur ne revient dans tes parties. Continue comme ça.':'Elle vient de tes vraies parties. Ajoute-les pour la trouver.'}</p><button class="act sec2" data-go="importer">Mes parties</button></section>`;
 const H=P.hb,a=hbApres(G,H),d=hbDit(H.b,a),f=H.j.includes(jJour()),fin=hbFinie(H),m=Math.max(0,HBN-a.g);
 return`<section class="pj hbc" aria-label="Mon habitude de la semaine">${tete}<p class="hbt"><b>${DPP[H.c][1]}</b></p><p>${H.c} : ${H.n} fois dans tes ${H.g} dernières parties.</p>
<dl><div><dt>Avant</dt><dd><b>${hbV(H.b)}</b> par partie</dd></div><div><dt>Depuis</dt><dd>${a.g?`<b>${hbV(a)}</b> par partie, sur ${a.g}`:'pas encore de partie'}</dd></div></dl>
<p role="status">${d=='moins'?'Tu fais nettement moins cette erreur.':d=='pareil'?'Pas de différence nette pour l\'instant.':d=='plus'?'Elle revient plus souvent. L\'exercice reste le même.':H.b.g<HBN?'Trop peu de parties au départ pour comparer.':`Encore ${m} partie${m>1?'s':''} avant de comparer.`}</p>
${fin?`<button class="act sec2" id="hbs">Choisir l'habitude suivante</button>`:f?'<p class="hbf">Exercice du jour : fait.</p>':`<button class="act sec2" id="hbx">Exercice du jour, 3 positions</button>`}</section>`},
hbLance=()=>{const c=P.hb.c,p=TH[c][0];if(p=='enprise'){A.hbx={ep:1};const z=P.epz=P.epz||{n:0,d:0,v:[]};if(!(z.c&&z.c.l.length==3)){const o=epEn();epNeuve();z.c.l=z.c.l.slice(0,3);if(o)z.o=o}save();return go('enprise')}
 A.hbx={l:pjMen(p.slice(8)).slice(0,3).map(s=>s.k),i:0};go('menace-'+A.hbx.l[0])},
hbBind=()=>{if($('#hbx'))$('#hbx').onclick=hbLance;if($('#hbs'))$('#hbs').onclick=()=>{const c=P.hb.c;P.hb=null;hbNeuf(c)||save();pageJour()}},
/* les boutons de fin d'une menace, pendant l'exercice du jour */
hbMn=id=>{const X=A.hbx;if(!X||!X.l||X.l[X.i]!=id)return null;const der=X.i+1>=X.l.length;if(der)hbFait();return[[der?'C\'est fait pour aujourd\'hui':`Suivante, ${X.i+2} sur ${X.l.length}`,()=>{X.i++;if(der){A.hbx=null;go('jour')}else go('menace-'+X.l[X.i])},'pri']]};
