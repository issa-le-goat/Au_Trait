/* ==== Menaces adverses ==== #menaces, #menace-<id>. MEN : [id, position apres le dernier coup, dernier coup, menaces, pieces visees par la fourchette, parades, niveau, genre].
   genre m mat, c prise, d prise ouverte par le dernier coup, f fourchette. Positions de parties Lichess entre 800 et 1500 Elo, controlees par Stockfish 19 (outils/menaces.js)
   P.mna {id: 1 trouvee du premier coup | 0 avec de l'aide}. Une position ratee revient dans les revisions, cle 'm:'+id */
const mnDe=id=>MEN.find(x=>x[0]==id),mnUci=(g,u)=>g.moves({verbose:true}).find(m=>m.from+m.to+(m.promotion||'')==u),
/* la position si l'autre pouvait rejouer tout de suite */
mnVue=f=>{const p=f.split(' ');p[1]=p[1]=='w'?'b':'w';p[3]='-';return new Chess(p.join(' '))},
/* la position avant son dernier coup : ce coup n'est jamais une prise */
mnAvant=(f,l)=>{const g=new Chess(f),p=g.remove(l.slice(2,4));g.put(p,l.slice(0,2));return g},
mnNom=(g,s)=>`${PM[g.get(s).type]} ${s}`,
mnSa=k=>({p:'son pion',n:'son cavalier',b:'son fou',r:'sa tour',q:'sa dame',k:'son roi'})[k],
/* une phrase vraie sur la menace, calculee sur l'echiquier */
mnTxt=([id,f,l,T,ci,,,k])=>{const n=mnVue(f),m=mnUci(n,T[0]),S=`<b>${fr(m.san)}</b>`,sa=mnSa(m.piece);if(k=='m')return`Il menace de te mater avec ${S}`;
 if(k=='f')return`Il menace ${S} : ${sa} attaquerait ${enSuite(ci.map(s=>mnNom(n,s)))} en même temps.`;
 const moi=n.get(m.to).color,D=by(n,m.to,moi),A1=by(n,m.to,moi=='w'?'b':'w'),v=PVV[m.piece]<PVV[m.captured];
 return`${k=='d'?'Son dernier coup a ouvert la route. ':''}Il menace de prendre ${mnNom(n,m.to)} avec ${sa}. ${!D.length?'Rien ne défend cette case.':v?`${sa[0].toUpperCase()+sa.slice(1)} vaut moins : même si tu reprends, tu perds plus que lui.`:A1.length>D.length?'Il a plus de pièces qui l\'attaquent que tu n\'en as pour la protéger.':'Même si tu reprends, tu perds plus que lui.'}${(M=>M?` Il menace aussi de prendre ${mnNom(n,M.to)}, avec ${mnSa(M.piece)}.`:'')(T.slice(1).map(u=>mnUci(n,u)).find(y=>y&&y.captured&&y.to!=m.to&&/[nbrq]/.test(y.captured)))}`},
/* les cases acceptees quand on designe la menace */
mnCases=([,f,,T,ci,,,k])=>{const n=mnVue(f),o=new Set(T.map(u=>u.slice(2,4)));ci.forEach(s=>o.add(s));if(k=='m')ALL.forEach(s=>{const p=n.get(s);if(p&&p.type=='k'&&p.color!=n.turn())o.add(s)});return[...o]},
/* les pieces qu'une fourchette touche vraiment : le roi, une piece plus chere, ou une piece que rien ne defend */
mnVise=(d,s)=>{const p=d.get(s);return hits(d,s).filter(q=>{const o=d.get(q);return o&&o.color!=p.color&&(o.type=='k'||PVV[o.type]>PVV[p.type]||o.type!='p'&&!by(d,q,o.color).length)})},
/* la menace marche-t-elle encore apres ce coup ? c : position apres mon coup */
mnReste=([,,,T,,,,k],c)=>{for(const u of T){const m=mnUci(c,u);if(!m)continue;const d=new Chess(c.fen());d.move(m);if(k=='m'?d.in_checkmate():k=='f'?echange(d,m.to)[0]<=0&&mnVise(d,m.to).length>1:m.captured&&PVV[m.captured]-echange(d,m.to)[0]>=2)return m}return null},
/* comment le coup pare, seulement si l'echiquier le montre */
mnPare=(x,v,c)=>{const[,f,,T,ci,,,k]=x,u=T[0],de=u.slice(0,2),a=u.slice(2,4),op=c.turn(),m=mnUci(c,u);if(c.in_checkmate())return'Échec et mat : la meilleure des réponses.';if(v.to==de)return'Tu prends la pièce qui menaçait.';
 if('cd'.includes(k)&&v.from==a)return by(c,v.to,op).length?'Ta pièce quitte la case attaquée.':'Ta pièce se met à l\'abri.';
 if(!m&&hits(new Chess(f),de).includes(a)&&!hits(c,de).includes(a)&&c.get(de))return'Tu coupes la route de sa pièce.';
 if(k=='m'&&!mnReste(x,c))return'Le mat n\'est plus possible.';
 if(k=='f'&&m&&by(c,a,v.color).length>by(new Chess(f),a,v.color).length)return`La case ${a} est maintenant gardée.`;
 if(k=='f'&&ci.includes(v.from))return'Une des deux pièces visées est déjà partie.';if(k=='f'&&v.to==a)return'Tu occupes la case dont il avait besoin.';
 if('cd'.includes(k)&&m&&!mnReste(x,c)&&by(c,a,v.color).length)return'Maintenant, s\'il prend, tu peux reprendre.';
 if(c.in_check())return'L\'échec d\'abord : il doit y répondre avant de mettre sa menace à exécution.';return'Ce coup répond à la menace. Stockfish l\'a contrôlé.'};
/*FIN*/
const mnN=()=>MEN.filter(x=>(P.mna||{})[x[0]]!==undefined).length,mnSuite=id=>{const i=MEN.findIndex(x=>x[0]==id),L=[...MEN.slice(i+1),...MEN.slice(0,i+1)];return L.find(x=>(P.mna||{})[x[0]]===undefined)||L[0]},MNL=['Pour commencer','Un cran au-dessus','Plus cachées'];
function pageMen(){const n=mnN(),nx=mnSuite(MEN[MEN.length-1][0]);A.mix=false;list('problemes',top_('Menaces adverses',`Il vient de jouer. Que veut-il faire ? ${n} vue${n>1?'s':''} sur ${MEN.length}.`,'<button class="back" data-go="problemes">‹ Problèmes</button>','aQ')+`<button class="act" data-go="menace-${nx[0]}">${n?'Continuer':'Commencer'}</button><button class="act sec2" data-go="l-${LMEN}">La leçon, 4 questions à se poser</button></div></header><div class="g"><div class="in">${MNL.map((t,v)=>`<h2 class="sec">${t}</h2><div class="grid">${MEN.map((x,i)=>x[6]!=v?'':item('menace-'+x[0],mini(x[1],x[1].split(' ')[1]=='b'),'Position '+(i+1),`Tu as les ${x[1].split(' ')[1]=='b'?'noirs':'blancs'}.`,(P.mna||{})[x[0]]===1?'Trouvée':(P.mna||{})[x[0]]===0?'Vue avec de l\'aide':'À faire',(P.mna||{})[x[0]]===1)).join('')}</div>`).join('')}<p class="foot">Des positions de vraies parties jouées sur Lichess, contrôlées par Stockfish.</p></div></div>`)}
function playMen(id){const x=mnDe(id);if(!x)return go('menaces');const[,f,l,T0]=x,T1=T,g=new Chess(f),me=g.turn(),L={from:l.slice(0,2),to:l.slice(2,4)},OK=mnCases(x),N=mnVue(f),mt=mnUci(N,T0[0]),Q=A.rev,nom=mnSa(g.get(L.to).type);let ph=0,miss=0,t2=0;
 shell(Q?'Révision':'Menaces adverses',`Position ${MEN.indexOf(x)+1} sur ${MEN.length}`,Q?'reviser':'menaces');B.flip=me=='b';B.cr=false;B.init();const pan=$('#panel'),vif=()=>T==T1;
 const dern=`<p class="foot">Son dernier coup : ${nom} va en ${L.to}.</p>`;
 function un(t=''){ph=0;B.show(g,L,null);pan.innerHTML=(t||'<p class="s10t">Que menace son dernier coup ? Touche la case qu\'il vise.</p>')+dern;B.tp=s=>{if(ph)return;if(OK.includes(s))return vu(1);t2++;const p=g.get(s);buzz(10);B.arr=[[s,null,'#8a919c']];B.paint();if(t2>=2)miss=1;
   pan.innerHTML=`<p class="say" role="status">${s==L.to||mt.from==s?`Oui, la menace vient de cette pièce. Mais que vise-t-elle ?`:p&&p.color!=me?'C\'est une de ses pièces. Touche ce qu\'elle vise.':`Pas ${s}. Si c'était encore à lui de jouer, quel coup te ferait mal ?`}</p>`+dern;ctl([['Montrer la menace',()=>vu(0)]])};
  ctl([['Montrer la menace',()=>vu(0)]])}
 function vu(ok){ph=1;B.tp=null;if(!ok)miss=1;else snd('ok',.1);deux(`<p class="say" role="status">${ok?'<b>Bien vu.</b> ':''}${mnTxt(x)}</p>`)}
 function deux(t){B.show(g,null,joue);B.arr=[[mt.from,mt.to,'#c22a1c']];B.paint();pan.innerHTML=(t+'<p class="s10t">À toi : joue un coup qui arrête cette menace.</p>').replace(/ ([:;?!»])/g,'\u00a0$1');pan.scrollTop=0;ctl(miss?[['Montrer un bon coup',()=>{const u=x[5][0];miss=1;fin(mnUci(g,u),1)}]]:[])}
 async function joue(m){const c=new Chess(f),v=c.move(m);if(x[5].includes(v.from+v.to+(v.promotion||''))||c.in_checkmate())return fin(v,0);miss=1;B.shake();const r=mnReste(x,c);let t='',a=null;B.show(c,v,null);
  if(r){t=`La menace est toujours là : <b>${fr(r.san)}</b>`;a=r}else{pan.innerHTML='<p class="say">Je regarde ce que l\'autre peut faire…</p>';ctl([]);const z=await refute(c,v).catch(()=>null);if(!vif())return;t=z?`Cette menace est parée, mais ce coup en permet une autre. ${z.t}`:'Cette menace est parée, mais il y a mieux.';a=z&&z.m}
  if(a){B.arr=[[a.from,a.to,'#c22a1c']];B.paint()}pan.innerHTML=`<p class="say" role="status"><b>${fr(v.san)}</b> ${t}</p>`;ctl([['Montrer un bon coup',()=>fin(mnUci(new Chess(f),x[5][0]),1)],['Reprendre mon coup',()=>deux(`<p class="say">${mnTxt(x)}</p>`),'pri']]);$('#ctl .pri').focus({preventScroll:true})}
 function fin(m,vue){const c=new Chess(f),v=c.move(m),ok=!miss&&!vue,M=P.mna=P.mna||{},neuf=M[id]===undefined;M[id]=ok?1:M[id]||0;if(ok){if(SR()['m:'+id])srOk('m:'+id)}else srKo('m:'+id);gain(ok?neuf?8:3:2,'p');seFait(ok);save();journal('menace_finie',{ok,genre:x[7]});B.show(c,v,null);const aut=x[5].filter(u=>u!=v.from+v.to+(v.promotion||'')).slice(0,3).map(u=>fr(mnUci(g,u).san));
  pan.innerHTML=`<h2 class="good" role="status">${vue?'Un bon coup':ok?'Menace vue, menace parée.':'Menace parée.'}</h2><p class="say"><b>${fr(v.san)}</b> ${mnPare(x,v,c)}</p>${aut.length?`<p class="foot">Aussi bon : ${enSuite(aut)}.</p>`:''}${ok?'':'<p class="foot">Cette position reviendra dans tes révisions.</p>'}`;pan.scrollTop=0;
  ctl(enSea()?seBtn():Q?[[Q.length?'Révision suivante':'Terminer',nextRev,'pri']]:[['Toutes',()=>go('menaces')],['Suivante',()=>go('menace-'+mnSuite(id)[0]),'pri']]);$('#ctl .pri').focus({preventScroll:true})}
 /* on voit d'abord son coup se jouer */
 if(calm())un();else{B.show(mnAvant(f,l),null,null);pan.innerHTML='<p class="say">Regarde son coup…</p>';ctl([]);wait(()=>un(),650)}}
/* ==== contre les bots : la question avant une gaffe ==== P.qm 1 oui, 0 non. Sans choix : oui pour « Je débute » et « Je joue souvent » */
const qmOn=()=>P.qm===undefined?(P.lvl||0)<2:!!P.qm,qmSet=()=>`<h2 class="sec">Une question avant une gaffe</h2><p class="foot">Contre les bots, si ton coup perd beaucoup, Kavi t'arrête une fois et te demande ce que l'autre menace. Il ne donne pas le coup.</p><div class="chips" id="qmc" role="group" aria-label="Une question avant une gaffe">${[[1,'Oui'],[0,'Non']].map(([v,t])=>`<button data-v="${v}" aria-pressed="${!!v==qmOn()}">${t}</button>`).join('')}</div>`,
qmBind=()=>{$('#qmc').onclick=e=>{const b=e.target.closest('[data-v]');if(!b)return;P.qm=+b.dataset.v;save();document.querySelectorAll('#qmc button').forEach(x=>x.setAttribute('aria-pressed',x==b))}};
