/* ==== niveau de jeu et adversaire proche : regles pures, testees par outils/adversaire.js ====
   BR : force de chaque niveau de bot, sur l'echelle annoncee (1700, 1900, 2000 et plus). En dessous, ecarts mesures en faisant jouer les bots entre eux, puis resserres. null = inconnue
   log : [[bot, 1 | 0.5 | 0, 1 si aide, minute]…] */
const BR=[700,900,1200,1370,1630,1700,1900,2000,2300,2500,2800,null,3100],attendu=(moi,lui)=>1/(1+10**((lui-moi)/400));
/* le niveau le plus vraisemblable, avec un point de depart prudent ; une partie d'il y a 25 parties compte moitie moins */
function jeuNiveau(log,force,m0=1000){const L=log.filter(x=>!x[2]&&force(x[0])).slice(-60);let b=m0,bs=-1e9;for(let R=300;R<=3300;R+=20){let s=-((R-m0)**2)/(2*400**2);L.forEach((x,i)=>{const p=Math.min(.999,Math.max(.001,attendu(R,force(x[0]))));s+=.5**((L.length-1-i)/25)*(x[1]*Math.log(p)+(1-x[1])*Math.log(1-p))});if(s>bs){bs=s;b=R}}return{n:L.length,R:b}}
/* bots : [[id, force]…]. Rend le bot, la part de victoires attendue et la raison */
function jeuPropose(log,bots,m0){const f=id=>(bots.find(b=>b[0]==id)||[])[1],{n,R}=jeuNiveau(log,f,m0),B=bots.filter(b=>b[1]).sort((a,b)=>a[1]-b[1]);let c=B.slice().sort((a,b)=>Math.abs(attendu(R,a[1])-.5)-Math.abs(attendu(R,b[1])-.5))[0],w='';const D=log.slice(-3);if(D.length==3&&D.every(x=>x[1]==1&&!x[2])){const h=Math.max(...D.map(x=>f(x[0])||0)),s=B.find(b=>b[1]>h);if(s&&s[1]>=c[1]&&attendu(R,s[1])>.15){c=s;w='serie'}}const p=attendu(R,c[1]);return{id:c[0],p,n,R,w:n<5&&!w?'estime':w||(Math.abs(p-.5)<=.1?'serre':'proche')}}
