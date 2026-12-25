/* Verifie les regles des rappels sur 60 jours. Lancer depuis sources/ : TZ=Europe/Paris node outils/rappels.js */
const fs=require('fs'),R=eval('(()=>{'+fs.readFileSync('studio/rappels-regles.js','utf8')+';return{rapProchain,rapNote,rapBilan,rapJ,rapD,rapPlus,rapEcart,rapHok,rapJours}})()');
let ko=0;const ok=(n,c,x='')=>{if(!c)ko++;console.log(c?'OK  ':'RATE',n,x)};
const M=['a','b','c','d','e','f','g','h','i','k'],mod=()=>M.map(m=>({m,txt:m}));
/* un serveur imaginaire regarde l'heure toutes les demi-heures ; reponse(j) : le joueur joue-t-il ce jour-la, et a quelle heure ? */
function simule(jours,h,reponse,debut='2026-03-10',n=60){const r={on:1,h,jours,ign:0,mod:[]},env=[];let vu='';
 for(let i=0;i<n;i++){const j=R.rapPlus(debut,i),d=R.rapD(j,'00:00');for(let q=0;q<48;q++){const t=new Date(d.getFullYear(),d.getMonth(),d.getDate(),0,q*30),rep=reponse(j),joue=k=>k==j?rep!==false&&rep<=q/2:k<j&&reponse(k)!==false;
  if(q==0)R.rapBilan(r,j,joue);const x=R.rapProchain(r,j,new Date(+t-1),joue,mod);if(x&&x.j==j&&+R.rapD(j,x.h)==+t){env.push({...x,t,joue:joue(j),ign:r.ign});R.rapNote(r,x)}}}return{env,r}}
const un=L=>new Set(L.map(x=>x.j)).size==L.length,sem=L=>{const o={};for(const x of L){const d=R.rapD(x.j),k=R.rapPlus(x.j,-(d.getDay()+6)%7);o[k]=(o[k]||0)+1}return o};
{const{env}=simule([1,3,5],'17:30',()=>20);ok('60 jours, joue le soir : 3 par semaine au plus, 1 par jour',un(env)&&Object.values(sem(env)).every(x=>x<=3)&&env.length>=24,env.length);
 ok('aucun la nuit',env.every(x=>x.t.getHours()>=8&&x.t.getHours()<21));ok("heure locale respectee malgre le changement d'heure",env.every(x=>x.t.getHours()==17&&x.t.getMinutes()==30));
 const v={};ok('jamais le meme modele avant 15 jours',env.every(x=>{const a=v[x.m];v[x.m]=x.j;return!a||R.rapEcart(a,x.j)>=15}))}
{const{env}=simule([1,2,3,4,5],'19:30',()=>10);ok('a deja joue le matin : aucun rappel',env.length==0,env.length)}
{let k=0;const{env}=simule([1,3,5],'12:30',j=>(R.rapEcart('2026-03-10',j)%3?18:9));ok('jamais apres une partie jouee',env.every(x=>!x.joue),env.length)}
{const{env,r}=simule([1,3,5],'17:30',()=>false);const s=Object.values(sem(env));ok('trois ignores, puis 1 par semaine, puis arret a six',env.length==6&&r.ign==6&&env.slice(3).every((x,i)=>!i||R.rapEcart(env[2+i].j,x.j)==7),env.map(x=>x.j).join(' '))}
{const r={on:1,h:'17:30',jours:[1,3,5],ign:4,mod:[]};ok('un retour ne relance pas le rythme tout seul',R.rapJours(r).length==1)}
ok('heures refusees',!R.rapHok('21:00')&&!R.rapHok('07:30')&&!R.rapHok('23:00')&&R.rapHok('08:00')&&R.rapHok('20:30'));
process.exit(ko?1:0);
