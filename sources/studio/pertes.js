/* ==== ce qu'un coup perd vraiment ==== regles pures, testees par outils/coach.js
   echange(g, case) : la suite de prises sur une case, au mieux pour chacun. Rend [gain du camp au trait, pieces prises par lui, pieces prises par l'autre] */
function echange(g,s){const m=g.moves({verbose:true}).filter(m=>m.to==s&&m.captured).sort((a,b)=>PVV[a.piece]-PVV[b.piece])[0];if(!m)return[0,[],[]];g.move(m);const[r,a,b]=echange(g,s);g.undo();const v=PVV[m.captured]-r;return v>0?[v,[m.captured,...b],a]:[0,[],[]]}
/* apres mon coup san en position f, la reponse rep du moteur ({from, to}) me coute-t-elle au moins une piece ? {p : ce que je perds, c : ce que j'ai eu contre} */
function perdu(f,san,rep){const g=new Chess(f),m=g.move(san);if(!m||g.game_over())return null;const s=rep&&g.get(rep.to)?rep.to:rep?null:m.to;if(!s)return null;const[v,p,c]=echange(g,s),w=v-(m.captured?PVV[m.captured]:0)-(m.promotion?PVV[m.promotion]-1:0);if(w<2||!p.length)return null;return{p,c:[...(m.captured?[m.captured]:[]),...c]}}
const PUNE={p:'un pion',n:'un cavalier',b:'un fou',r:'une tour',q:'une dame'},enSuite=L=>L.length<2?L[0]||'':L.slice(0,-1).join(', ')+' et '+L[L.length-1],
perduTxt=x=>`Tu perds ${enSuite(x.p.map((k,i)=>k=='p'&&x.p.indexOf('p')!=i?PUNE.p:PM[k]))}${x.c.length?` contre ${enSuite(x.c.map(k=>PUNE[k]))}`:''}.`;
/*FIN*/
