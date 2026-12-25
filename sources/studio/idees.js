/* ==== l'idee en images : le raisonnement, pas a pas ====
   une ligne par scene : demi-coups joues (ou +, la position finale) | type | texte | coups montres | cases | fleches
   types : Q question, D donc, S si (essai qui perd pour celui qui le tente, verifie par Stockfish), s si (essai sans perte), P plan, R resultat, vide : on regarde
   '!' devant un coup ou une fleche : c'est l'adversaire. Controle : outils/idees.js */
const IDEES=(()=>{const o={};let k;for(const l of `@@`.split('\n')){if(!l)continue;if(l[0]=='#'){o[k=l.slice(1)]=[];continue}const[n,t,x,m='',c='',f='']=l.split('|');o[k].push({n:n=='+'?'+':+n,t,x,m,c,f})}return o})(),IDT={Q:'Question',D:'Idée',S:'Essai',s:'Essai',P:'Le plan',R:'Résultat','':'Regarde'};
/* position du plan : un camp joue, l'autre attend */
const idTour=(g,c)=>{const f=g.fen().split(' ');f[1]=c;f[3]='-';return new Chess(f.join(' '))};
const idMv=x=>x.split(' ').filter(Boolean).map(m=>({a:m[0]=='!',f:m.slice(-4,-2),t:m.slice(-2)}));
function idScene(o,v,s){const n=s.n=='+'?v.mv.length:s.n;return{n,av:v.mv.slice(0,n).map(m=>m[0]),plan:idMv(s.m),fl:idMv(s.f),ca:s.c.split(' ').filter(Boolean)}}
function jouerIdee(key,o,v,fini){const S=IDEES[key],me=o.side,adv=me=='w'?'b':'w',N=S.length;let i=0,g=new Chess(),fait=0,dit='',pause=false,susp=null,pret=false,fin=0;B.flip=me=='b';journal('idee_vue',{id:key});$('#moves').innerHTML='';
 /* la pause fige tout, meme au milieu des coups */
 const att=(f,ms)=>wait(()=>{if(pause)susp=f;else f()},ms);
 const pts=()=>`<div class="idp" role="img" aria-label="Scène ${i+1} sur ${N}">${S.map((_,k)=>`<i class="${k<=i?'f':''}"></i>`).join('')}</div>`;
 const pan=()=>{$('#panel').innerHTML=pts()+`<p class="say"><b class="id${S[i].t}">${IDT[S[i].t]}</b> ${S[i].x}</p>`;$('#panel').scrollTop=0;btn()};
 const btn=()=>{const d=i==N-1;ctl([['Précédent',()=>va(i-1),'',!i],...(calm()||d&&pret?[]:[[pause?'Lire':'Pause',()=>{pause=!pause;const f=susp;susp=null;btn();if(!pause&&f)f()}]]),d&&pret?['Revoir',()=>va(0)]:['Suivant',()=>va(i+1),'pri',d],...(d&&pret?[['Terminer',()=>{T++;fini()},'pri']]:[['Arrêter',()=>{T++;fini()}]])])};
 /* rejoue vite les coups jusqu'a la scene, puis allume cases et fleches */
 function va(n){const av0=i;T++;susp=null;pause=false;i=n;pret=false;const s=S[i],c=idScene(o,v,s),L=c.av.length,suit=n>av0&&L==fait&&s.m.startsWith(dit),k0=suit?L:n>av0&&L>=fait?fait:n?L:0,p0=suit?idMv(dit).length:0;
  /* on repart d'ou l'on est quand c'est possible, sinon on revient a la position de la scene */
  if(!suit){g=new Chess();for(let k=0;k<k0;k++)g.move(c.av[k])}B.cells=[];B.arr=[];pan();const vite=calm(),pas=Math.max(190,Math.min(480,2600/Math.max(1,L-k0)));fait=L;dit=s.m;
  const montre=()=>{B.last=null;B.cells=c.ca.map(n8);B.paint();if(c.fl.length)B.arrow(...c.fl.map(a=>a.a?[a.f,a.t,'#c22a1c']:[a.f,a.t]));pret=true;$('#board').classList.add('idc');btn();if(!vite)suite()};
  const plan=k=>{if(k>=c.plan.length)return vite?montre():att(montre,250);const m=c.plan[k],jeu=()=>{g=idTour(g,m.a?adv:me);const l=g.move({from:m.f,to:m.t,promotion:'q'});B.show(g,l,null);plan(k+1)};if(vite)return jeu();B.arrow(m.a?[m.f,m.t,'#c22a1c']:[m.f,m.t]);att(jeu,620)};
  const joue=k=>{if(k>=L)return c.plan.length>p0?(vite?plan(p0):att(()=>plan(p0),700)):vite?montre():att(montre,250);const l=g.move(c.av[k]);if(!vite||k==L-1)B.show(g,l,null);if(vite)joue(k+1);else att(()=>joue(k+1),pas)};
  $('#board').classList.remove('idc');B.show(g,null,null);if(vite)joue(k0);else att(()=>joue(k0),k0?200:450)}
 /* la scene suivante arrive toute seule, apres le temps de lire */
 const suite=()=>{if(i>=N-1)return;const j=i,t=++fin;att(()=>{if(i==j&&t==fin)va(i+1)},(S[i].t=='Q'?2900:1700)+S[i].x.length*55)};
 va(0)}

