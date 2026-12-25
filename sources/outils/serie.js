/* Verifie les regles de la serie de jours. Lancer depuis sources/ : node outils/serie.js */
const fs=require('fs'),R=eval('(()=>{'+fs.readFileSync('studio/serie-regles.js','utf8')+';return{serJoue,serEtat,serP,serL}})()');
let ko=0;const ok=(n,c,x='')=>{if(!c)ko++;console.log(c?'OK  ':'RATE',n,x)},joue=(L,r)=>{const S={};L.forEach(j=>R.serJoue(S,j,()=>r));return S};
const D='2026-03-02',J=(...a)=>a.map(i=>R.serP(D,i)); // un lundi
ok('sept jours de suite',joue(J(0,1,2,3,4,5,6),1).n==7);
ok('deux fois le meme jour compte une fois',joue(J(0,0,1),1).n==2);
ok('un repos par semaine ne casse rien',joue(J(0,1,3,4,5,6,7,8,10,11),1).n==10);
ok('deux jours vides la meme semaine : on repart a 1, le record reste',(S=>S.n==1&&S.m==2)(joue(J(0,1,4),1)));
ok('dimanche et lundi vides : une semaine chacun, la serie tient',joue(J(3,4,5,8),1).n==4);
ok('rythme 3 par semaine : lundi, mercredi, vendredi tiennent',joue(J(0,2,4,7,9,11,14),4).n==7);
ok('semaine de pause',(()=>{const S={};[0,1,2,3,4,5,6,14].forEach(i=>R.serJoue(S,R.serP(D,i),l=>l==R.serP(D,7)?7:1));return S.n==8})());
ok('affichage : hier joue, pas encore aujourd\'hui',(e=>e.n==3&&!e.fait&&e.reste==1)(R.serEtat(joue(J(0,1,2),1),R.serP(D,3),()=>1)));
ok('affichage : serie finie = 0',R.serEtat(joue(J(0,1),1),R.serP(D,4),()=>1).n==0);
ok('changement d\'heure et fin d\'annee',joue(Array.from({length:400},(_,i)=>R.serP('2026-01-01',i)),1).n==400);
ok('longue absence',R.serEtat(joue(J(0,1),7),R.serP(D,200),()=>7).n==0);
ok('horloge en arriere : rien ne bouge',(S=>S.n==3)(joue([...J(0,1,2),...J(1)],1)));
process.exit(ko?1:0);
