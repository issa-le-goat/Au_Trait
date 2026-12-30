/* ==== pourquoi ce coup ne marche pas ==== dans tous les problemes, a chaque erreur. Stockfish joue la reponse et la suite, on les montre sur l'echiquier, et on dit ce qu'elles changent.
   Chaque phrase se verifie sur l'echiquier ou vient de Stockfish. Le bon coup n'est jamais nomme : seulement ce qu'il rapporte */
const pnS={p:'son pion',n:'son cavalier',b:'son fou',r:'sa tour',q:'sa dame',k:'son roi'},pnF=t=>/[rq]/.test(t),
/* le materiel qui change de main dans une suite, une fois les echanges finis. n : au bout de combien de coups. pr : un pion est arrive au bout */
pnBilan=(f,L,me)=>{const g=new Chess(f),o='qrbnp',P=[],C=[],J=[];let pr=null;for(let i=0;i<L.length;i++){const m=g.move(L[i]);if(!m)break;if(m.captured)(m.color==me?C:P).push(m.captured);if(m.promotion){pr={c:m.color,t:m.promotion,n:i+1};break}
  const y=i<L.length-1,calme=y?!/[x=]/.test(L[i+1])&&!g.in_check():!m.captured||!echange(g,m.to)[0];if(!calme&&!g.game_over())continue;
  const p=P.slice(),c=[];for(const x of C){const j=p.indexOf(x);j<0?c.push(x):p.splice(j,1)}const t=(a,b)=>o.indexOf(a)-o.indexOf(b),v=(a,x)=>a+PVV[x];J.push({p:p.sort(t),c:c.sort(t),b:c.reduce(v,0)-p.reduce(v,0),n:i+1})}
 /* le premier moment ou le compte est fait : la suite n'y change plus grand-chose */
 const z=J[J.length-1]||{p:[],c:[],b:0,n:0},k=x=>x.p+'/'+x.c,pres=x=>Math.abs(z.b)>=3?x.b/z.b>=.6&&x.b/z.b<=1.2&&(z.b<0?x.p[0]==z.p[0]:x.c[0]==z.c[0]):k(x)==k(z);return{...(J.find(pres)||z),pr}},
pnRace=(p,ms)=>Promise.race([p.catch(()=>null),new Promise(y=>setTimeout(()=>y(null),ms))]),
pnMat=g=>{for(const m of g.moves({verbose:true})){const d=new Chess(g.fen());d.move(m);if(d.in_checkmate())return m}return null},
/* ce que le coup rate avait de tentant */
pnTente=(g,w,x)=>{if(x.in_check())return'Tu donnes échec, c\'est tentant, mais ton adversaire a une bonne réponse.';if(w.captured)return`Prendre ${pnS[w.captured]} est tentant, mais ton adversaire a une bonne réponse.`;const z=csTour(x,w.color);if(!z)return'';if(pnMat(z)&&!(csTour(g,w.color)&&pnMat(new Chess(g.fen()))))return'Tu menaces de le mater, mais il a le temps de l\'empêcher.';
 const T=hits(x,w.to).filter(s=>{const p=x.get(s);return p&&p.color!=w.color&&/[nbrq]/.test(p.type)&&echange(z,s)[0]>1});return T.length?`Tu attaques ${enSuite(T.slice(0,2).map(s=>pnS[x.get(s).type]))}, mais il a le temps de réagir.`:''},
/* un coup qui attaque le roi et une piece plus chere, sans pouvoir etre pris */
pnFourche=(z,me)=>{if(z.turn()!=me)return null;for(const y of z.moves({verbose:true})){const d=new Chess(z.fen());d.move(y);if(!d.in_check()||d.moves({verbose:true}).some(k=>k.to==y.to&&k.captured))continue;if(hits(d,y.to).some(s=>{const p=d.get(s);return p&&p.color!=me&&p.type!='k'&&PVV[p.type]>PVV[y.piece]}))return y}return null},
/* un coup calme : ce qu'il attaque, protege ou empeche. Rien que ce qui se verifie en comparant avant et apres. x : avant sa reponse, z : comme s'il passait son tour, h : apres */
pnCalme=(x,z,r,h,me,pv)=>{const e=r.color,A=ALL,c=(s,t)=>{const p=h.get(s);return p&&p.color==me&&(!t||t.test(p.type))},rg=s=>me=='w'?+s[1]:9-s[1],libre=s=>{for(let i=+s[1]+(me=='w'?1:-1);i>0&&i<9;i+=me=='w'?1:-1)if(h.get(s[0]+i))return false;return true},men=h.in_check()?null:qnMenace(h.fen()),neuf=hits(h,r.to).filter(s=>!hits(x,r.from).includes(s));
 if(z&&!h.in_check()){const[a,v]=csGagne(z);if(a&&v>=1&&a.to!=r.from&&echange(new Chess(h.fen()),a.to)[0]<v&&z.get(a.to))return` et t'empêche de gagner ${pnS[a.captured]} en ${a.to}`;
  const pr=g=>g.moves({verbose:true}).filter(y=>y.promotion=='q'&&(d=>{d.move(y);return!d.moves({verbose:true}).some(k=>k.to==y.to&&k.captured)})(new Chess(g.fen()))),P0=pr(z);if(P0.length&&!pr(new Chess(h.fen())).length)return` et empêche ton pion en ${P0[0].from} de devenir une dame`}
 if(!men){const pp=neuf.find(s=>c(s,/p/)&&(rg(s)==7||rg(s)>=5&&libre(s)));if(pp)return` et attaque ton pion en ${pp}, qui avançait vers la dame`;
  const T=neuf.filter(s=>c(s,/[pnbrq]/)&&(!by(h,s,me).length||PVV[h.get(s).type]>PVV[r.piece])).sort((a,b)=>PVV[h.get(b).type]-PVV[h.get(a).type]);if(T[0])return` et attaque ${PM[h.get(T[0]).type]} en ${T[0]}${by(h,T[0],me).length?'':', que rien ne protège'}`}
 const G=neuf.filter(s=>{const p=h.get(s);return p&&p.color==e&&p.type!='k'&&by(h,s,me).length&&by(x,s,e).length<=by(x,s,me).length}).sort((a,b)=>PVV[h.get(b).type]-PVV[h.get(a).type]);if(G[0])return` et protège ${pnS[h.get(G[0]).type]} en ${G[0]}`;
 const D=(a,b)=>Math.max(Math.abs(a.charCodeAt(0)-b.charCodeAt(0)),Math.abs(a[1]-b[1]));if(r.piece=='k'){const L=A.filter(s=>c(s,/p/)&&libre(s)&&D(r.to,s)<4&&D(r.to,s)<D(r.from,s)).sort((a,b)=>rg(b)-rg(a)||D(r.to,a)-D(r.to,b));if(L[0])return` et se rapproche de ton pion en ${L[0]}`}
 if(r.piece=='p'){const n=e=='w'?8-r.to[1]:r.to[1]-1;let k=+r.to[1],l=true;const d=e=='w'?1:-1;for(k+=d;k>0&&k<9;k+=d)if(h.get(r.to[0]+k))l=false;if(l&&(n<=2||n<=3&&!/[nbrq]/i.test(h.fen().split(' ')[0])))return`, à ${n} case${n>1?'s':''} de devenir une dame`}
 const g=new Chess(x.fen());let i=0;for(const u of(pv||[]).slice(0,7)){const m=g.move(u);if(!m)break;if(i>1&&m.captured&&m.color==e&&!echange(g,m.to)[0])return`. Un peu plus tard, il prend ${PM[m.captured]} en ${m.to}`;if(m.captured&&m.color==me)break;i++}
 return''},
/* sa reponse, en toutes lettres : quelle piece va ou, et ce que ca change. Tout se lit sur l'echiquier */
pnRep=(x,w,r,h,pv)=>{const me=w.color,e=r.color,z=csTour(x,me),P=pnS[r.piece],q=pnF(r.piece),T=PM[r.captured];let t='';
 if(r.captured){const nu=!by(h,r.to,me).length;t=(w.captured&&r.to==w.to?`${P} reprend et prend ${T}`:`${P} prend ${T} en ${r.to}`)+(nu?', et tu ne peux pas reprendre':(R=>R&&!(w.captured&&r.to==w.to)&&!echange(new Chess(h.fen()),r.to)[0]?`. Si tu reprends avec ${PM[R.piece]}, il ${pnF(R.piece)?'la':'le'} prend à son tour`:'')(h.moves({verbose:true}).filter(y=>y.to==r.to&&y.captured).sort((a,b)=>PVV[a.piece]-PVV[b.piece])[0]))}
 else if(x.in_check())t=r.piece=='k'?`son roi va en ${r.to} et n'est plus en échec`:`${P} se met en ${r.to}, entre ta pièce et son roi`;
 else if(/[kq]/.test(r.flags))t='son roi roque et se met à l\'abri';
 else if(r.promotion)t=`son pion arrive au bout et devient ${PUNE[r.promotion]}`;
 else if(z){const H=new Chess(h.fen()),M=pnMat(z);if(M&&!pnMat(H))t=`${P} va en ${r.to} et empêche ton mat`;
  else if(/[nbrq]/.test(r.piece)&&echange(z,r.from)[0]>1&&!echange(H,r.to)[0])t=`${P} s'en va en ${r.to}, et tu ne peux plus ${q?'la':'le'} prendre`;
  else if((()=>{const y=pnFourche(z,me);if(!y||pnFourche(H,me))return false;t=`${P} va en ${r.to} et évite ta fourchette en ${y.to}`;return true})());
  else{const v=csPrend(x,me);if(v[0]>1&&v[1]!=r.from&&x.get(v[1])&&!echange(H,v[1])[0]&&by(h,v[1],e).length>by(x,v[1],e).length)t=`${P} va en ${r.to} et protège ${pnS[x.get(v[1]).type]} en ${v[1]}`}}
 if(!t)t=`${P} va en ${r.to}${pnCalme(x,z,r,h,me,pv)}`;if(!r.captured){const m=h.in_check()?null:qnMenace(h.fen());t+=h.in_check()?'. Ton roi est en échec':m?m.m?'. Au prochain coup, il menace de te mater':`. Au prochain coup, il menace de prendre ${PM[h.get(m.s[0]).type]} en ${m.s[0]}`:''}
 return`Il répond <b>${fr(r.san)}</b>\u00a0: ${t}.`},
pnGagne=x=>`${csDes(x.c)}${x.p.length?`, en donnant ${csDes(x.p)}`:''}`;
/* g : la position, w : le coup rate, sol : le bon coup, o {nul : il fallait sauver la nulle}. Rend {t : le texte, mv : la suite a montrer, egal : le coup valait autant} */
async function pourquoiNon(g0,w,sol,o={}){const f=g0.fen(),g=new Chess(f),x=new Chess(f);w=x.move(w);if(typeof sol=='string')sol=mk(new Chess(f),sol);const me=w.color,f1=x.fen();if(x.in_checkmate())return{egal:1,t:'',mv:[]};
 if(x.in_stalemate())return{t:'C\'est pat : ton adversaire n\'a plus aucun coup possible, et son roi n\'est pas en échec. La partie s\'arrête, et personne ne gagne.',mv:[]};
 if(x.game_over())return{t:'Il ne reste plus assez de pièces pour mater. La partie s\'arrête, et personne ne gagne.',mv:[]};
 const lire=async(F,t,m)=>{const a=A.rlk?null:await /* une reflexion trop courte change d'avis d'une fois a l'autre : au moins 12 coups de profondeur */pnRace(sfPv(F,t,m,12),6e3);if(a){for(let k=0;k<2&&a.pv.length<5;k++){const h=new Chess(F);a.pv.forEach(s=>h.move(s));if(h.game_over())break;const b=await pnRace(sfPv(h.fen(),150),3e3);if(!b)break;a.pv.push(...b.pv)}}return a};
 let a=await lire(f1,450),b=sol&&a?await lire(f,350,sol):null;
 if(!a){const q=await biAsk({fen:f1,t:300}),m=q&&q.m&&new Chess(f1).move({...q.m,promotion:q.m.promotion||'q'});if(!m)return{t:'',mv:[]};a={s:q.s,m,pv:[m.san]}}
 const eg=()=>{if(!b)return false;const v=-a.s,s=b.s;/* une ouverture : un coup qui ne perd rien se joue, meme si le moteur prefere un peu l'autre */if((o.ouv||o.jeu)&&v>(o.jeu?-110:-60)&&s-v<(o.jeu?150:130)&&pnBilan(f,[w.san,...a.pv],me).b>=0)return true;return o.nul?v>-40&&s<150:s>29e3&&!o.large?v-1>=s:o.large?s-v<o.large||v>1e3||v>=500&&s<28e3&&s-v<v*.35:v>=150&&s-v<50};
 if(eg()||(o.ouv||o.jeu)&&b&&b.s+a.s<220){const a2=await lire(f1,900),b2=await lire(f,900,sol);if(a2&&b2){a=a2;b=b2}if(eg())return{egal:1,t:'',mv:[]}}
 const v=-a.s,pv=a.pv,h=new Chess(f1),r=h.move(pv[0]),N=pnBilan(f,[w.san,...pv],me),S=b?pnBilan(f,b.pv,me):null,bon=!b?'':w.promotion&&sol.from==w.from&&sol.to==w.to?'Le pion devait se transformer en une autre pièce.':b.s>29e3?'Avec le bon coup, tu pouvais le mater.':o.nul?'Avec le bon coup, tu sauvais la partie nulle.':S.pr&&S.pr.c==me&&S.pr.n<8?'Avec le bon coup, ton pion arrivait au bout et devenait une dame.':/* le gain annonce doit se voir dans la note : un pion rendu en echange de rien n'en est pas un */S.b>0&&S.c.length&&S.b>N.b&&(S.b>1||!S.p.length&&!o.ouv)&&b.s-100*pqMat(g,me)>=60*S.b&&b.s-v>=60*S.b?`Avec le bon coup, tu gagnais ${pnGagne(S)}.`:b.s-v>150?`Avec le bon coup, ${b.s>300?'tu gardais un gros avantage':b.s>(o.large?200:120)?'tu gardais l\'avantage':b.s>-120?'tu restais à égalité':'tu perdais moins'}.`:'';
 const T=[];let n=1;
 const kM=v<-29e3?Math.ceil((3e4+v)/2):0;if(kM&&kM<5){const k=kM;if(k<2)T.push(`Il répond <b>${fr(r.san)}</b>\u00a0: ton roi est échec et mat, la partie est perdue.`);else{T.push(`Il répond <b>${fr(r.san)}</b>, et tu ne peux plus empêcher le mat en ${k} coups.`);const q=new Chess(f1);let i=0;for(;i<pv.length&&!q.in_checkmate();i++)q.move(pv[i]);n=q.in_checkmate()&&i<8?i:Math.min(3,pv.length)}if(b&&b.s>-29e3)T.push(bon||'Il fallait d\'abord penser à ton roi.');return{t:T.join(' '),mv:pv.slice(0,n),r}}
 if(v>29e3){const k=Math.ceil((3e4-v)/2)+1;return{t:`Ce coup mate aussi, mais en ${k} coups. Il y a plus rapide.`,mv:pv.slice(0,1),r}}
 const direct=r.captured&&N.n==2&&N.p.length==1&&!N.c.length,te=direct?'':pnTente(g,w,x),au=N.n>2?'À la fin, tu':'Tu';if(te)T.push(te);T.push(pnRep(x,w,r,h,pv));
 if(N.pr&&N.pr.c!=me&&N.pr.n<9&&v<-120){if(N.pr.n>2)T.push('Ensuite, son pion arrive au bout et se transforme en dame.'.replace('dame',PUNE[N.pr.t].split(' ')[1]));n=N.pr.n-1}
 else if(N.b<0&&N.p.length){if(!direct)T.push(`${au} perds ${csDes(N.p)}${N.c.length?`, et tu prends seulement ${csDes(N.c)}`:''}.`);if(v>120&&!direct)T[T.length-1]=T[T.length-1].replace(/\.$/,', mais tu gardes l\'avantage.');n=N.n-1}
 else if(N.b>0&&N.c.length&&N.n<6){T.push(v>=150?`Tu gagnes seulement ${pnGagne(N)}.`:`Tu gagnes ${pnGagne(N)}, mais ${v<=-180?'c\'est lui qui a l\'avantage':v<=60?'ça ne suffit pas pour gagner la partie':'il y avait beaucoup mieux'}.`);n=N.n-1}
 else T.push(v>=150?'Tu gardes l\'avantage, mais ce coup ne t\'a rien fait gagner.':v<=-400?'Maintenant, c\'est lui qui peut gagner la partie.':v<=-180?'Maintenant, c\'est lui qui a l\'avantage.':'Ce coup ne te fait rien gagner.');
 if(bon)T.push(bon);return{t:T.join(' '),mv:pv.slice(0,Math.max(1,Math.min(7,n))),r}}
/* la suite jouee sur l'echiquier : ses coups en rouge, les miens dans la couleur du theme. vif : faut-il continuer ? */
function pnFilm(x,w,R,vif,fin=()=>{}){let h=new Chess(x.fen()),l=w,i=0;const c=calm(),pas=()=>{if(!vif())return;if(i>=R.mv.length){if(l&&i)B.arrow([l.from,l.to,...(l.color==w.color?[]:['#c22a1c'])]);$('#pnl')&&$('#pnl').querySelectorAll('b').forEach(e=>e.className='');return fin()}const m=new Chess(h.fen()).move(R.mv[i]);B.show(h,l,null);if(!m)return fin();B.arrow([m.from,m.to,...(m.color==w.color?[]:['#c22a1c'])]);setTimeout(()=>{if(!vif())return;l=h.move(R.mv[i]);i++;B.show(h,l,null);$('#pnl')&&$('#pnl').querySelectorAll('b').forEach((e,k)=>e.className=k==i-1?'on':'');setTimeout(pas,i<R.mv.length?c?1100:620:c?0:260)},c?300:480)};pas()}
/* la suite ecrite, et le bouton pour la revoir */
const pnSuite=R=>R.mv&&R.mv.length?`<div class="pnr"><span id="pnl" aria-label="La suite">${R.mv.map(s=>`<b>${fr(s)}</b>`).join(' ')}</span><button class="pnv">Revoir</button></div>`:'',
pbNul=p=>p.c=='pat'||/nulle|Réti|deux tableaux/.test(p.th||'');
/* pas de petite phrase toute faite a cote de l'explication */
const pnSeul=()=>{const e=document.querySelector('#panel .bul .pnt');if(e)e.closest('.co')?.classList.add('pnc'),e.parentNode.querySelectorAll(':scope>p:not(.pnt)').forEach(x=>x.remove())};
/* rejouer sa gaffe ou le moment cle : la meme explication, puis « Reessayer » */
const pnRejoue=(e,v,c,R,encore)=>{const t=T;$('#panel').innerHTML=`<p><b>${fr(v.san)}</b> ${v.san==e.y?'C\'est le coup que tu avais joué.':'Pas celui-là.'}</p><p class="say pnt" role="status">${R&&R.t||'Il y a mieux.'}</p>${R?pnSuite(R):''}`;ctl([['Réessayer',encore,'pri']]);pnSeul();if(!R)return;const f=()=>pnFilm(c,v,R,()=>T==t&&!!$('#panel .pnr')),b=$('#panel .pnv');if(b)b.onclick=f;f()};
