/* ==== le gros bouton de l'accueil suit la derniere action ==== partie en cours, puis Non-stop en cours, puis revanche, puis la suite logique.
   P.rv {b: bot, c: ma couleur la prochaine fois, r: resultat, p: 1 contre Pepin avec les aides, s: lecon a voir avant} : la derniere partie, tant que rien d'autre n'a ete fait */
const rvSuit=b=>BOTS.find(x=>x.l>b.l&&!OD(x)&&!(P.bw||{})[x.id]),
/* anciennes sauvegardes : la derniere partie contre Pepin se devine */
rvV=()=>P.rv===undefined&&(P.last||{}).h=='pas'&&PG().n&&!PG().g?{b:'pepin',p:1,r:PG().l?'l':'w'}:P.rv,
rvO=()=>{const v=rvV(),b=v&&bots().find(x=>x.id==v.b);if(!b)return null;if(v.r!='w')return{s:'Revanche',t:`Contre ${b.n}`,b:v.p?null:b};if(v.p&&!(P.bw||{}).pepin)return{s:'La suite',t:'Pépin, avec toutes ses pièces',b:null};const x=!OD(b)&&rvSuit(b);return x?{s:'Prochain adversaire',t:x.n,b:x}:null},
rvGo=()=>{const v=rvV(),o=rvO();if(!o)return go('jouer');journal('accueil_revanche');if(!o.b){PG().g={h:prH(),m:[]};save();return go('premiere-jeu')}btQuitte(P.game);P.game={b:o.b.id,me:v.c||'w',m:[]};save();go('partie')},
grosO=()=>{const R=P.game||xOk()?jbRep():null;if(R&&/^(partie|express-duel)$/.test(R.go))return{go:R.go,s:'Reprendre',t:R.t,rep:1};const g=PG().g;if(g&&g.m&&g.m.length)return{go:'premiere-jeu',s:'Reprendre',t:'Ta partie contre Pépin',rep:1};
 const S=P.ns;if(S&&S.d==jJour()&&!S.z&&S.k&&(S.n||S.t>1))return{go:'nonstop',s:'Reprendre',t:'Non-stop'};const v=rvO();return v&&{rv:1,...v}},
grosB=o=>o.rv?`<button class="act rcg" id="rvb"><small>${o.s}</small><b>${esc(o.t)}</b></button>`:rcG(o.go,o.s,esc(o.t),o.rep?' data-rep="1"':'');
