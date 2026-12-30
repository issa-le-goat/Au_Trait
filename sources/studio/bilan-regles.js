/* ==== le bilan de partie : regles pures, testees par outils/bilan.js ====
   E : une note par position (voir lirePartie), notes vues des blancs. 100 = un pion. */
const biB=x=>Math.max(-1e3,Math.min(1e3,x)),biN=k=>(k>>1)+1,biBON=80,biBEAU=150,biOUV=10;
/* ce que chaque coup du joueur a coute */
const biCouts=(E,me)=>{const v=me=='w'?1:-1,o=[];for(let k=0;k<E.length-1;k++)if(E[k].c==me)o.push({k,p:E[k].m==E[k].b?0:Math.max(0,biB(E[k].s*v)-biB(E[k+1].s*v))});return o},
/* une simple reprise : on reprend sur la case ou l'autre vient de prendre */
biReprise=(E,k)=>{const c=s=>(s.match(/[a-h][1-8]/g)||[]).pop();return k>0&&/x/.test(E[k].m)&&/x/.test(E[k-1].m)&&c(E[k].m)==c(E[k-1].m)},
/* second : note du meilleur autre coup, vue du joueur (null s'il n'y en a pas) */
biEcart=(s,second)=>biB(s)-biB(second),
biBeau=(E,k,s,second)=>second!==null&&biEcart(s,second)>=biBEAU&&second<300&&s>-100&&!biReprise(E,k)&&!/#/.test(E[k].m),
biTient=(E,k,v,m)=>E.slice(k).every(x=>x.s*v>=m);
/* hab : l'habitude tiree de l'erreur principale (voir biHab). fort : {k, s, second, beau} ou null. bas : bascule du joueur. basA : bascule de l'autre. nom : le bot */
function biPhrase(E,me,r,fin,fort,bas,basA,nom,fr,piece,hab){const v=me=='w'?1:-1,L=E.length-1,der=E[L-1],C=biCouts(E,me);
 if(r=='w'){if(fort&&fort.second<150&&biTient(E,fort.k+1,v,150))return`${piece(E[fort.k].m)} a tout décidé.`;
  if(basA&&biTient(E,basA.i+1,v,100))return`L'erreur de ${nom} au coup ${biN(basA.i)} t'a donné l'avantage, et tu l'as gardé.`;
  if(fin=='mat'&&der.c==me)return`${piece(der.m)} a conclu : échec et mat.`;return`Tu as gagné en ${biN(L-1)} coups.`}
 if(r=='l'){const ou=C.slice(0,biOUV),n=ou.length;
  const su=n>5&&ou.every(x=>x.p<biBON)?`Tu as bien joué l'ouverture : ${n} bons coups.`:fort?`Bien vu au coup ${biN(fort.k)} : ${fr(E[fort.k].m)} était le meilleur coup.`:'';
  const ba=bas?su?`Ça a basculé au coup ${biN(bas.i)}.${hab?` Ce que cette partie apprend : ${hab}`:''}`:hab?`Ce que cette partie apprend : ${hab} Au coup ${biN(bas.i)}, ${fr(bas.b)} était plus fort.`:`Au coup ${biN(bas.i)}, ${fr(bas.b)} était plus fort.`:fin=='abandon'&&E[L].s*v>-150?'La position était encore jouable.':C.every(x=>x.p<120)?'La partie s\'est jouée petit à petit, sans grosse erreur.':'';
  return[su,ba].filter(Boolean).join(' ')||`La partie a duré ${biN(L-1)} coups.`}
 const S=E.map(x=>x.s*v),a=Math.max(...S),b=Math.min(...S),ap=hab?` Ce que cette partie apprend : ${hab}`:'';
 /* le pat : le mot, ce qu'il veut dire, et quoi faire la prochaine fois */
 if(E[L].f&&typeof Chess!='undefined'&&new Chess(E[L].f).in_stalemate())return der.c==me&&S[L-1]>=300?`Après ${fr(der.m)}, son roi n'est pas en échec mais il n'a plus aucun coup : c'est un pat, donc partie nulle. Quand tu gagnes, laisse-lui toujours une case, ou donne échec.`:`Pat : celui qui doit jouer n'a plus aucun coup, et son roi n'est pas en échec. La partie est nulle.${S[L-1]<=-300?' Tu étais perdu, tu as sauvé la partie.':''}`;
 const dv=S[L]||S[L-1];if(dv>=300)return`Tu gagnais encore quand la partie s'est arrêtée à égalité. La prochaine fois, continue : cherche l'échec et mat ou une dame de plus.${ap}`;
 if(a>=300)return`Tu étais devant au coup ${biN(S.indexOf(a))}, puis la partie s'est équilibrée.${ap}`;if(b<=-300)return`Tu étais en difficulté au coup ${biN(S.indexOf(b))}, et tu as tenu la nulle.`;return a<200&&b>-200?'Personne n\'a pris l\'avantage : partie très équilibrée.':'Une partie disputée, qui finit à égalité.'}
/* trois moments au plus. Apres une defaite : une seule erreur */
function biMoments(E,me,r,fort,bas,basA){const v=me=='w'?1:-1,o=[],pris=k=>o.some(x=>Math.abs(x.k-k)<1);if(fort)o.push({k:fort.k,t:fort.beau?'beau':'meilleur'});const t=r=='l'?bas:[bas,basA].filter(Boolean).sort((a,b)=>b.l-a.l)[0];if(t&&!pris(t.i))o.push({k:t.i,t:'tournant'});
 if(r!='l'){let m=null;for(const x of biCouts(E,me)){const{k,p}=x;if(!k||p<biBEAU||pris(k)||E[k].s*v>900||E[k-1].m==E[k-1].b)continue;const don=biB(E[k].s*v)-biB(E[k-1].s*v);if(don>=biBEAU&&(!m||p>m.p))m={k,p}}if(m)o.push({k:m.k,t:'manque'})}
 return o.sort((a,b)=>a.k-b.k)}
/*FIN*/
