/* node outils/importe.js */
const fs=require('fs'),R=eval('(()=>{'+fs.readFileSync('studio/importe-regles.js','utf8')+';return{cxNeuves,cxCher,cxSorties,cxMieux}})()');let ko=0;const ok=(n,c,x='')=>{if(!c)ko++;console.log(c?'OK  ':'RATE',n,x)};
const j=i=>new Date(Date.UTC(2026,0,1+i)).toISOString().slice(0,10),P=(i,n,c='Mat non vu')=>({id:'c'+i,d:j(i),o:'x'+i,me:'w',r:'g',L:{k:4,mine:1,o:'a',i:0,n:'A',x:'d4'},bl:Array(n).fill({c,l:400,k:9,ph:0})});
ok('déjà vues, même sans identifiant',R.cxNeuves([P(1),P(2),P(3)],['c1'],[{d:j(2),o:'x2'},{id:'c9'}]).map(x=>x.id)=='c3');
ok('19 parties : pas de progrès annoncé',R.cxMieux([...Array(19)].map((_,i)=>P(i,i<10?4:0)))===null);ok('net progrès vu',R.cxMieux([...Array(24)].map((_,i)=>P(i,i<12?3:1))).c==='');ok('sans progrès, rien',R.cxMieux([...Array(24)].map((_,i)=>P(i,2)))===null);ok('recul, rien',R.cxMieux([...Array(24)].map((_,i)=>P(i,i<12?1:3)))===null);
let s=3,f=0;const rnd=()=>(s=(s*16807)%2147483647)/2147483647;for(let k=0;k<1000;k++)if(R.cxMieux([...Array(24)].map((_,i)=>P(i,[rnd(),rnd(),rnd()].filter(x=>x<.5).length))))f++;ok('faux progrès au hasard, sur 1000',f<30,f);
ok('ce qui coûte le plus : en points, pas en nombre',R.cxCher([P(1,3),{bl:[{c:'Fourchette subie',l:2000}]}]).c=='Fourchette subie');ok('sortie la plus fréquente',R.cxSorties([P(1,0),P(2,0),{...P(3,0),L:{...P(3,0).L,k:8}}])[0].coup==3);process.exit(ko?1:0);
