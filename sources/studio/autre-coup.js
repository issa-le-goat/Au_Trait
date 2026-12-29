/* ==== et s'il joue autre chose ? ==== dans une ouverture, je joue un coup pour l'autre. Stockfish le juge, dit quoi repondre, et montre la suite. Rien n'est compte ni enregistre.
   Les seuils, en centiemes de pion, vus de l'adversaire : sous 40 « Bon coup », sous 120 « Jouable », au-dela « Mauvais coup ». Un coup qui donne du materiel est mauvais des 80 */
const acAvis=(e,perd)=>e<40?'bon':e<(perd?80:120)?'moyen':'mauvais',
ACT={bon:'bon coup.',moyen:'jouable.',mauvais:'mauvais coup.'},
/* ce que son coup m'apporte ou menace, en une phrase. f : avant son coup, san : son coup, s : ma note apres, pv : la suite, en commencant par ma reponse */
acRaison=(f,san,s,pv,av)=>{const g=new Chess(f),e=g.turn(),me=e=='w'?'b':'w';g.move(san);const f1=g.fen(),r=new Chess(f1).move(pv[0]);
 if(s>29000){const n=Math.ceil((3e4-s)/2);return n<2?'Tu peux le mater tout de suite.':`Tu peux le mater en ${n} coups.`}
 if(s<-29000)return'Attention, il te mate de force.';
 const x=av=='bon'?null:csPerte(new Chess(f1),pv,e,1);if(x)return`Tu gagnes ${csDes(x.p)}${x.c.length?` contre ${csDes(x.c)}`:''}.`;
 const y=s<-80?csPerte(new Chess(f1),pv,me):null;if(y)return`Tu ne peux pas tout garder : il gagne ${csDes(y.p)}${y.c.length?` contre ${csDes(y.c)}`:''}.`;
 const M=qnMenace(f1);if(M)return M.m?'Attention, il menace mat.':`Attention, il menace ${PM[new Chess(f1).get(M.s[0]).type]} en ${M.s[0]}.`;
 return av=='bon'?'Il ne perd rien.':av=='moyen'?'Il ne perd rien tout de suite, mais ta position devient un peu meilleure.':'Il ne perd rien tout de suite, mais ta position devient nettement meilleure.'},
/* ma reponse, puis deux coups, puis la phrase a retenir */
acFilm=(f1,pv,me,dit)=>{const g=new Chess(f1),d0=pqMat(g,me),mv=[],sc=[];pv.slice(0,3).forEach((s,i)=>{const f=g.fen(),m=g.move(s);if(!m)return;mv.push([m.san,'']);const moi=i%2==0,d=pqMat(g,me)-d0,x=g.in_checkmate()?'Échec et mat.':expl(f,m,moi,'sac')||(d>0?'Tu as plus de matériel que lui.':d<0?'Il a plus de matériel que toi.':'Le matériel est égal.');sc.push({n:i+1,t:moi?'D':'S',x:x.replace(/<[^>]*>/g,''),s:m.san})});sc.push({n:mv.length,t:'R',x:dit});return{start:f1,side:me,mv,sc}};
/*FINAC*/
/* l'avis sur le coup san, joue apres H. veut : la reponse de ma lecon, ok : faut-il continuer ? */
const acJuge=async(o,H,san,veut,ok=()=>true)=>{const p=L=>{const g=new Chess();L.forEach(x=>g.move(x));return g},f=p(H).fen(),L=[...H,san],f1=p(L).fen(),me=f1.split(' ')[1],e=me=='w'?'b':'w';let a=await sfPv(f,700);if(!ok())return;let b=await sfPv(f1,800);if(!ok())return;
 const perte=()=>a.m.san==san?0:coPerte(a.s,-b.s);let d=perte();if([40,80,120].some(x=>Math.abs(d-x)<30)&&a.m.san!=san){a=await sfPv(f,1300);if(!ok())return;b=await sfPv(f1,1500);if(!ok())return;d=perte()}
 const deja=ecDe(o).find(x=>ecK(o,x.i,x.e)==L.join(' '));let rep=b.m,s=b.s,pv=b.pv;
 /* a peu pres aussi bon : la reponse deja ecrite, sinon celle de ma lecon */
 const v=deja?deja.e[2]:veut;if(v&&v!=rep.san){const m=new Chess(f1).move(v);if(m){const z=await sfPv(f1,600,m);if(!ok())return;if(deja||b.s-z.s<30){rep=m;s=z.s;pv=z.pv}}}
 for(let k=0;k<2&&pv.length<4;k++){const h=new Chess(f1);pv.forEach(x=>h.move(x));if(h.game_over())break;const z=await sfPv(h.fen(),300);if(!ok())return;pv=[...pv,...z.pv]}
 const av=acAvis(d,!!csPerte(new Chess(f1),pv,e,1)),i=o.vars.findIndex(w=>w.mv.slice(0,L.length).map(x=>x[0]).join(' ')==L.join(' '));
 return{san,L,f1,av,rep,pv,d,dit:deja?deja.e[4]:'',r:(x=>deja&&/^Il ne perd rien/.test(x)?'':x)(acRaison(f,san,s,pv,av)),x:deja?deja.e[4]:expl(f1,rep,true),v:i,meme:!deja&&!!veut&&rep.san==veut}};
/* c : {o, vi, me, pre : les coups avant le sien, prevu : le sien dans la lecon, mien : ma reponse dans la lecon, fin} */
function autreCoup(c){T++;const T0=T,{o,me}=c;let H=c.pre.slice(),R=null,n0=0;const vif=()=>T==T0,pan=()=>$('#panel'),lecon=()=>H.join(' ')==c.pre.join(' '),
 pos=L=>{const g=new Chess();let l=null;for(const s of L)l=g.move(s);return[g,l]},retour=['Retour à la leçon',()=>{T++;B.arr=[];B.cells=[];$('#play').classList.remove('qz');c.fin()}],
 mont=(L,cb)=>{const[g,l]=pos(L);B.cells=[];B.arr=[];B.show(g,l,cb);strip('w',L,L.length);return g};
 /* echiquier un peu reduit sur un petit ecran, comme pour la question avant de jouer */
 $('#play').classList.add('qz');journal('autre_coup',{id:o.id});
 function choix(msg=''){R=null;n0++;const g=mont(H,m=>juge(m.san));if(g.game_over()){pan().innerHTML='<p class="say">La partie est finie ici.</p>';return ctl([['Autre coup',()=>{H=c.pre.slice();choix()}],[...retour,'pri']])}
  pan().innerHTML=`${msg?`<p class="say" role="status">${msg}</p>`:''}<p class="s10t">Joue un coup pour lui</p><p class="say">${lecon()?`Dans ta leçon, il joue <b>${fr(c.prevu)}</b>. Essaie autre chose : je te dis si c'est bon, et quoi répondre.`:'Continue : que pourrait-il jouer maintenant ?'}</p>`;pan().scrollTop=0;ctl([...(lecon()?[]:[['Reculer',()=>{H.splice(-2);choix()}]]),[...retour]])}
 async function juge(san){if(lecon()&&san==c.prevu)return choix(`<b>${fr(san)}</b>, c'est le coup de ta leçon.`);const n=++n0,ok=()=>vif()&&n==n0,g=mont([...H,san],null);
  if(g.in_checkmate()){pan().innerHTML=`<p class="say" role="status"><b>${fr(san)}</b> : échec et mat. Reviens en arrière et cherche ce qui l'aurait empêché.</p>`;return ctl([['Autre coup',()=>choix()],[...retour,'pri']])}if(g.game_over())return choix('Partie nulle. Essaie un autre coup.');
  pan().innerHTML=`<p class="say" role="status">Je regarde <b>${fr(san)}</b>…</p>`;ctl([['Autre coup',()=>choix()],retour]);
  try{const r=await acJuge(o,H,san,lecon()?c.mien:'',ok);if(!r||!ok())return;R=r;if(R.v==c.vi)R.v=-1;journal('autre_coup_juge',{avis:R.av,ecrit:!!R.dit});avis()}
  catch(e){if(!ok())return;pan().innerHTML='<p class="say" role="status">Stockfish ne répond pas. Réessaie dans un instant.</p>';ctl([['Réessayer',()=>juge(san)],['Autre coup',()=>choix()],retour])}}
 function avis(msg=''){const w=R;mont(w.L,m=>{if(m.san==w.rep.san){H=[...w.L,m.san];snd('pas',.05,1);return choix(`Oui, <b>${fr(m.san)}</b>.`)}B.shake();avis(`<b>${fr(m.san)}</b> se discute. Ici, joue plutôt <b>${fr(w.rep.san)}</b>.`)});B.arrow([w.rep.from,w.rep.to]);
  pan().innerHTML=`${msg?`<p class="say" role="status">${msg}</p>`:`<p class="s10t ac${w.av}" role="status"><b>${fr(w.san)}</b> : ${ACT[w.av]}</p>`}${w.r||w.v>=0?'<p class="say">':''}${w.r}${w.v>=0?` C'est la variante « ${o.vars[w.v].name} » : elle a sa leçon.`:''}${w.r||w.v>=0?'</p>':''}<p class="say"><b>Réponds ${fr(w.rep.san)}.</b> ${w.meme?'C\'est le même coup que dans ta leçon. ':''}${w.x}</p><button class="act sec2 acb" id="acv">Voir la suite</button>`;pan().scrollTop=0;
  $('#acv').onclick=()=>{const f=()=>{B.cells=[];B.arr=[];avis()};pbMontre(acFilm(w.f1,w.pv,me,w.dit||`Contre ${fr(w.san)}, réponds ${fr(w.rep.san)}.`),{nom:'Terminer',suite:f,fin:f})};
  ctl([['Autre coup',()=>choix()],[...retour]])}
 choix()}
