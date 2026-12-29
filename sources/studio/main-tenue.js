/* ==== apres une partie de debutant : la lecon qui repond a l'erreur la plus couteuse ====
   Tout se lit dans les coups joues, sans moteur. Une seule lecon, celle du concept qui a manque.
   cpErr rend {k: lecon, f: position juste avant, m: coups a rejouer, d: ce qui s'est passe, n: numero du coup} ou null */
const CPN={p:'un pion',n:'un cavalier',b:'un fou',r:'une tour',q:'une dame'},
cpErr=(M,me,dep,quit)=>{const V=prVal,g=dep?new Chess(dep):new Chess(),H=[];for(const s of M){const f=g.fen(),m=g.move(s);if(!m)return null;H.push({f,m})}
 const F=g.fen(),num=i=>Math.floor(i/2)+1,ma=q=>PM[q],L=[],lui=me=='w'?'b':'w';
 /* pat alors que je gagnais */
 if(g.in_stalemate()&&g.turn()==lui){const b=F.split(' ')[0],v=c=>[...b].reduce((a,x)=>/[a-z]/i.test(x)&&(x<'a')==(c=='w')?a+V[x.toLowerCase()]:a,0);if(v(me)-v(lui)>=5){const h=H[H.length-1];return{k:'pat',f:h.f,m:[h.m.san],n:num(H.length-1),d:'Tu gagnais largement, mais son roi n\'a plus eu de case : c\'est un pat, match nul.'}}}
 H.forEach((h,i)=>{if(h.m.color!=lui||!h.m.captured||!i)return;const av=H[i-1].m,ap=H[i+1]&&H[i+1].m,re=ap&&ap.captured&&ap.to==h.m.to?V[h.m.promotion||h.m.piece]:0,don=av.captured?V[av.captured]:0,net=V[h.m.captured]-re-don;
  /* un echange commence plus tot n'est pas une piece donnee */
  if(net<2)return;const q=h.m.captured,ech=av.captured&&av.to==h.m.to;L.push({net,i,f:h.f,m:[h.m.san],n:num(i),k:ech?'valeur':h.m.piece=='p'?'pion':h.m.piece=='n'?'cavalier':'danger',
   d:ech?`Tu as pris ${CPN[av.captured]}, mais il était protégé : ${CPN[h.m.piece]} a repris ${ma(q)}.`.replace(/^(Tu as pris (?:une tour|une dame), mais) il était protégé/,'$1 elle était protégée'):`${CPN[h.m.piece][0].toUpperCase()+CPN[h.m.piece].slice(1)} a pris ${ma(q)}, ${re+don?`contre ${CPN[re?H[i+1].m.captured:av.captured]} seulement`:`et tu n'as rien eu en échange`}.`})});
 L.sort((a,b)=>b.net-a.net);const P0=L[0],mat=g.in_checkmate()&&g.turn()==me,h=H[H.length-1];
 if(P0&&P0.net>=5&&!(mat&&H.length<24))return P0;
 if(mat){const k=ALL.find(s=>{const p=g.get(s);return p&&p.type=='k'&&p.color==me}),fond=k[1]==(me=='w'?'1':'8')&&/[rq]/.test(h.m.piece)&&h.m.to[1]==k[1];return{k:'mats',f:h.f,m:[h.m.san],n:num(H.length-1),d:fond?'Ton roi était coincé derrière tes pions, et il a attaqué par la dernière ligne : échec et mat.':'Ton roi était attaqué, sans aucune case pour fuir : échec et mat.'}}
 if(P0)return P0;
 /* un mat en un coup pas vu, dans une partie pas gagnee */
 if(!(g.in_checkmate()&&g.turn()==lui))for(let i=H.length-1;i>=0;i--)if(H[i].m.color==me){const c=new Chess(H[i].f),z=c.moves().find(s=>/#$/.test(s));if(z)return{k:'mats',f:H[i].f,m:[z],n:num(i),d:`Tu pouvais faire échec et mat en un coup, avec ${fr(z)}.`,ok:1}}
 return null},
/* la suggestion, au meme endroit et au meme format que les autres. Seulement pour qui debute */
sgCours=(M,me,dep,quit)=>{if(P.lvl!==0)return null;const e=cpErr(M,me,dep,quit),p=e&&PAS.find(p=>p.k==e.k);if(!p)return null;
 return{k:'cours',f:e.f,me,t:`Coup ${e.n}. ${e.d}`,b:`${ppF(p.k)?'Revoir':'Comprendre'} : ${p.N[0].toLowerCase()+p.N.slice(1)}`,go:()=>{A.ppz={k:p.k,f:e.f,m:e.m,x:`${e.d}<br>${e.ok?'Regarde le coup.':'Regarde ce qui s\'est passé.'} Ensuite, on reprend l'idée depuis le début.`,b:me=='b'};if(location.hash=='#pas-'+p.k)route();else go('pas-'+p.k)}}},
/* la toute premiere partie : on montre les premiers coups, puis on lache la main */
PRG=[['e2','e4','Commence par avancer le pion devant ton roi, de deux cases. Il prend le milieu de l\'échiquier.'],['g1','f3','Sors un cavalier vers le milieu.'],['f1','c4','Sors ton fou, il a la route libre.'],['e1','g1','Mets ton roi à l\'abri : c\'est le roque. Avance ton roi de deux cases vers la tour.'],['d2','d3','Avance ce pion d\'une case : il ouvre la route à ton autre fou.'],['b1','c3','Sors ton autre cavalier.']],
prGuide=(g,n)=>{if(n>10)return null;const L=g.moves({verbose:true});
 /* il vient de laisser quelque chose : on le prend avant de suivre la liste */
 const[v,s]=csPrend(g,g.turn());if(v>=1){const m=L.filter(m=>m.to==s&&m.captured).sort((a,b)=>PVV[a.piece]-PVV[b.piece])[0];if(m)return{a:m.from,b:m.to,t:`Tu peux prendre ${PN[m.captured]} en ${s}, et tu y gagnes.`,f:n<4?2:1}}
for(const[a,b,t]of PRG){const m=L.find(m=>m.from==a&&m.to==b);if(!m)continue;const c=new Chess(g.fen());c.move(m);const q=c.fen().split(' ');q[1]='w';q[3]='-';if(c.in_check()||csPrend(c,c.turn())[0]>=1||Object.keys(prDanger(new Chess(q.join(' ')))).length)continue;return{a,b,t,f:n<4?2:1}}return null},
bnm=b=>`<b class="bnm">${esc(b.n)} :</b>`,knm='<b class="bnm">Kavi :</b>';
