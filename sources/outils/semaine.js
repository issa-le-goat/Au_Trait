/* Mon habitude de la semaine : le choix et la comparaison. node outils/semaine.js (depuis sources/) */
const h=require('fs').readFileSync('studio/app.html','utf8'),i=h.indexOf('const HBMIN='),X=eval('(()=>{'+h.slice(i,h.indexOf('/*FINHB*/'))+';return{hbChoix,hbApres,hbDit}})()');
let ko=0;const ok=(n,c,x='')=>{if(!c)ko++;console.log(c?'OK  ':'RATE',n,x)},P=(t,...c)=>({t,bl:c.map(([c,l=200])=>({c,l}))}),A='Pièce laissée en prise',B='Menace non vue';
ok('quatre parties : rien',X.hbChoix([1,2,3,4].map(t=>P(t,[A],[A])))===null);
ok('deux fois seulement : rien',X.hbChoix([1,2,3,4,5].map(t=>t<3?P(t,[A]):P(t)))===null);
ok('la plus fréquente',X.hbChoix([1,2,3,4,5].map(t=>P(t,[A],...(t<5?[[B,900]]:[])))).c==A);
ok('à égalité, la plus chère',X.hbChoix([1,2,3,4,5].map(t=>P(t,[A],[B,900]))).c==B);
ok('les 20 dernières parties seulement',X.hbChoix([...Array(40)].map((_,t)=>P(t+1,[t<20?A:B]))).c==B);
ok('après : seulement les parties jouées depuis',(a=>a.g==2&&a.n==1)(X.hbApres([P(5,[A]),P(11,[A]),P(12,[B])],{t:10,c:A})));
ok('sept parties : aucun progrès annoncé',X.hbDit({n:30,g:20},{n:0,g:7})=='peu');ok('départ trop court : aucun progrès annoncé',X.hbDit({n:10,g:6},{n:0,g:20})=='peu');
ok('baisse nette',X.hbDit({n:30,g:20},{n:4,g:8})=='moins');ok('petite baisse : rien d\'annoncé',X.hbDit({n:30,g:20},{n:10,g:8})=='pareil');ok('hausse nette',X.hbDit({n:10,g:20},{n:14,g:10})=='plus');ok('zéro partout',X.hbDit({n:0,g:20},{n:0,g:9})=='pareil');
/* au hasard, sans vrai progres : on ne doit presque jamais se tromper */
{let s=5,f=0;const al=()=>(s=s*16807%2147483647)/2147483647,po=m=>{let k=0,p=al();const L=Math.exp(-m);while(p>L){k++;p*=al()}return k};for(let k=0;k<4000;k++){let b=0,a=0;for(let i=0;i<20;i++)b+=po(1.2);for(let i=0;i<8;i++)a+=po(1.2);if(X.hbDit({n:b,g:20},{n:a,g:8})=='moins')f++}ok('faux progrès rares',f/4000<.05,(f/40).toFixed(1)+' %')}
process.exit(ko?1:0);
