/* ==== le rythme des rappels : regles pures, sans ecran ni reseau ====
   Le meme fichier peut servir plus tard a un serveur. Rien n'est envoye d'ici.
   R {on, h: '17:30', jours: [1 lundi … 7 dimanche], ign: rappels ignores de suite, mod: [[modele, jour]…], fin: dernier jour prevu} */
const RAPH=['12:30','17:30','19:30'],
rapJ=t=>t.getFullYear()+'-'+String(t.getMonth()+1).padStart(2,'0')+'-'+String(t.getDate()).padStart(2,'0'),
rapD=(j,h='12:00')=>{const[y,m,d]=j.split('-').map(Number),[a,b]=h.split(':').map(Number);return new Date(y,m-1,d,a,b)},
rapPlus=(j,n)=>{const t=rapD(j);return rapJ(new Date(t.getFullYear(),t.getMonth(),t.getDate()+n,12))},
rapEcart=(a,b)=>Math.round((rapD(b)-rapD(a))/864e5),
/* rien entre 21 h et 8 h */
rapHok=h=>/^\d\d:[03]0$/.test(h)&&h>='08:00'&&h<'21:00',
/* 3 ignores de suite : 1 par semaine. Encore 3 : arret */
rapJours=R=>(R.ign||0)>=6?[]:(R.ign||0)>=3?[...R.jours].sort().slice(0,1):[...R.jours].sort(),
/* le prochain message, a partir du jour j. joue(j) : a-t-il deja joue ce jour-la ? modeles(j) : [{m, txt, go}] dont le contenu existe */
rapProchain=(R,j,maint,joue,modeles)=>{if(!R.on||!rapHok(R.h))return null;const J=rapJours(R);if(!J.length)return null;const M=R.mod||[];
 for(let i=0;i<15;i++){const k=rapPlus(j,i);if(!J.includes((rapD(k).getDay()+6)%7+1)||M.some(x=>x[1]==k)||rapD(k,R.h)<=maint||joue(k))continue;
  const vu=m=>M.filter(x=>x[0]==m).map(x=>x[1]).sort().pop(),L=modeles(k).filter(x=>!vu(x.m)||rapEcart(vu(x.m),k)>=15);if(!L.length)continue;
  L.sort((a,b)=>(vu(a.m)||'').localeCompare(vu(b.m)||''));return{j:k,h:R.h,...L[0]}}return null},
rapNote=(R,x)=>{R.mod=[...(R.mod||[]),[x.m,x.j]].slice(-30);return R},
/* ce qui s'est passe depuis la derniere visite : un jour prevu sans jouer compte comme ignore */
rapBilan=(R,j,joue)=>{let n=0;for(const[,k]of(R.mod||[])){if(k>=j||k<=(R.vu||''))continue;if(joue(k))R.ign=0;else{R.ign=(R.ign||0)+1;n++}}R.vu=rapPlus(j,-1);return n};
/*FIN*/
