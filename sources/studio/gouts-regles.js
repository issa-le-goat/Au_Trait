/* ==== le choix des problemes : regles pures, testees par outils/gouts.js ====
   Journal G : [[minute, idee, signal, cle]…]. Signaux : r reussi du premier coup, i avec un indice, e avec des erreurs, p passe, + plus, - moins. Rien sur le temps passe. */
const GDEM=14*1440,GPART=[['f',.5],['a',.3],['d',.2]];
/* par idee, entre 0 et 1 : f = a renforcer, a = aimee ; n = nombre de resultats, v = avec les passes, r = part de reussite. Un resultat de 14 jours compte moitie moins */
function gouScores(G,now,ids){const S={};for(const c of ids)S[c]={n:0,k:0,w:0,b:0,g:0,gw:0};
 for(const[t,c,s]of G){const x=S[c];if(!x)continue;const w=.5**(Math.max(0,now-t)/GDEM);if(s=='+'||s=='-'){x.g+=s=='+'?w:-w;x.gw+=w;continue}if(s=='p'){x.q=(x.q||0)+1;x.g-=w*.34;x.gw+=w*.34;continue}x.n++;x.w+=w;x.b+=w*(s=='e'?1:s=='i'?.7:0);if(s=='r')x.k++}
 const o={};for(const c of ids){const x=S[c];o[c]={n:x.n,v:x.n+(x.q||0),f:(x.b+.3)/(x.w+1),a:Math.min(1,Math.max(0,.5+x.g/(2*(x.gw+.5)))),r:x.w?1-x.b/x.w:0}}return o}
/* les trois paniers. Une idee n'y entre que si la raison affichee est vraie */
const gouRate=x=>x.n>=2&&x.f>=.42,gouAime=x=>x.a>=.65,gouBien=x=>x.n>=3&&x.r>=.7&&x.a>=.4;
function gouPaniers(O,ids){const f=ids.filter(c=>gouRate(O[c])).map(c=>[c,O[c].f**2*(O[c].a<.35?.4:1)]);let a=ids.filter(c=>gouAime(O[c])).map(c=>[c,O[c].a]);if(!a.length)a=ids.filter(c=>gouBien(O[c])).map(c=>[c,O[c].r]);return{f,a,d:ids.map(c=>[c,(O[c].a<.35?.4:1)/(1+Math.min(12,O[c].v))+.05])}}
const gouTir=(L,u)=>{let s=L.reduce((a,x)=>a+x[1],0)*u;for(const x of L)if((s-=x[1])<0)return x[0];return L.length?L[L.length-1][0]:null};
/* tire une idee et sa raison. suite : les idees qui viennent d'etre jouees ; jamais trois fois la meme */
function gouChoix(G,now,ids,{suite=[],ada=1,rnd=Math.random}={}){const n=suite.length,bl=n>1&&suite[n-1]==suite[n-2]?suite[n-1]:null,L=ids.filter(c=>c!=bl);
 if(!ada)return{c:L[rnd()*L.length|0],r:'x'};if(G.filter(x=>'riep'.includes(x[2])).length<5)return{c:L[rnd()*L.length|0],r:'n'};
 const O=gouScores(G,now,ids),P=gouPaniers(O,ids),V=GPART.filter(([k])=>P[k].some(x=>x[0]!=bl)),k=gouTir(V,rnd()),c=gouTir(P[k].filter(x=>x[0]!=bl),rnd());return{c,r:k=='f'?'f':k=='a'?(gouAime(O[c])?'a':'b'):O[c].v<3?'d':'v'}}
/* la raison est-elle encore vraie au moment de l'afficher ? */
function gouVrai(r,c,G,now,ids){if(r=='x'||r=='v')return r;const nb=G.filter(x=>'riep'.includes(x[2])).length;if(r=='n')return nb<5?'n':'v';const x=gouScores(G,now,ids)[c];if(!x)return'v';return r=='f'?gouRate(x)?r:'v':r=='a'?gouAime(x)?r:'v':r=='b'?gouBien(x)?r:'v':r=='d'?x.v<4?r:'v':'v'}
/* part attendue de chaque idee, pour la page d'explication */
function gouParts(G,now,ids,ada){const o={};ids.forEach(c=>o[c]=0);if(!ada||G.filter(x=>'riep'.includes(x[2])).length<5){ids.forEach(c=>o[c]=1/ids.length);return o}const P=gouPaniers(gouScores(G,now,ids),ids),V=GPART.filter(([k])=>P[k].length),t=V.reduce((a,x)=>a+x[1],0);for(const[k,p]of V){const s=P[k].reduce((a,x)=>a+x[1],0);for(const[c,w]of P[k])o[c]+=p/t*w/s}return o}
