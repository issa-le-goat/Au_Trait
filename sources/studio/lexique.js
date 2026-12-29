/* ==== les mots et les coups, expliques au toucher ==== P.mo : 0 = coupe, sinon le nombre de fois ou l'astuce a ete montree (3 : plus jamais). Rien ne sort du telephone */
const LX=[
['échec et mat|\\bmats?\\b|mater','Mat','Le roi est attaqué et ne peut plus être sauvé : la partie est gagnée.'],
['pat','Pat','Celui qui doit jouer n\'a plus aucun coup possible, mais son roi n\'est pas en échec. La partie est nulle.'],
['partie nulle|nulles?','Partie nulle','Personne ne gagne.'],
['échecs? doubles?','Échec double','Deux pièces attaquent le roi en même temps. Le roi est obligé de bouger.'],
['en échec|échecs?','Échec','Le roi est attaqué. Il faut répondre tout de suite : bouger le roi, bloquer l\'attaque ou prendre la pièce.'],
['fourchettes?','Fourchette','Une seule pièce en attaque deux en même temps. L\'autre ne peut en sauver qu\'une.'],
['clouages?|clouée?s?|clouent|cloues?|clouerait','Clouage','Une pièce ne peut plus bouger, parce qu\'une pièce plus importante est derrière elle sur la même ligne.'],
['enfilades?','Enfilade','Deux pièces sont sur la même ligne. La première est attaquée, elle part, et on prend celle de derrière.'],
['à la découverte|découvertes?','Découverte','Une pièce s\'en va, et celle qui était derrière elle se met à attaquer.'],
['en passant','Prise en passant','Un pion qui avance de deux cases peut être pris par le pion d\'à côté, comme s\'il n\'avait avancé que d\'une.'],
['petit roque|grand roque|roques?|roquée?s?|roquer|roquent','Roque','Un coup spécial : le roi bouge de deux cases vers une tour, et la tour passe de l\'autre côté. Le roi est à l\'abri.'],
['promotions?|promue?s?|promeus|promouvoir','Promotion','Un pion qui arrive au bout de l\'échiquier se transforme, presque toujours en dame.'],
['pions? passés?','Pion passé','Aucun pion adverse ne peut plus l\'arrêter dans sa course vers le bout.'],
['pions? isolés?','Pion isolé','Il n\'a plus de pion ami à côté de lui : aucun pion ne peut le défendre.'],
['pions doublés?','Pions doublés','Deux pions de la même couleur, l\'un derrière l\'autre. Ils se gênent.'],
['opposition','Opposition','Les deux rois sont face à face, avec une case entre eux. Celui qui doit jouer est obligé de céder le passage.'],
['zugzwang','Zugzwang','On est obligé de jouer, et tous les coups possibles sont mauvais.'],
['gambits?','Gambit','Laisser prendre un pion au début de la partie, pour avoir plus de place ou d\'avance.'],
['sacrifices?|sacrifie[srnt]*|sacrifiée?s?','Sacrifice','Laisser prendre une pièce exprès, pour gagner plus ensuite.'],
['colonnes? (?:[a-h] )?ouvertes?','Colonne ouverte','Une colonne sans aucun pion. Les tours y sont fortes.'],
['colonnes?','Colonne','Une ligne de cases de bas en haut. Elles vont de a, à gauche, à h.'],
['rangées?','Rangée','Une ligne de cases de gauche à droite. Elles vont de 1 à 8.'],
['diagonales?','Diagonale','Une ligne de cases en biais, toutes de la même couleur. C\'est le chemin des fous.'],
['avant-postes?','Avant-poste','Une bonne case pour une pièce : aucun pion adverse ne peut l\'en chasser.'],
['développement|développée?s?|développer|développes?','Développer','Sortir ses pièces de leur case de départ pour qu\'elles participent.'],
['centre','Centre','Les quatre cases du milieu : d4, e4, d5 et e5. Une pièce au centre peut aller presque partout.'],
['aile roi|aile dame|côté dame|côté du roi|côté de la dame','Aile','L\'échiquier est coupé en deux moitiés : celle où commence le roi, et celle où commence la dame.'],
['finales?','Finale','La fin de la partie, quand il reste peu de pièces.'],
['ouvertures?','Ouverture','Les premiers coups de la partie.'],
['en prise','En prise','Une pièce que l\'autre peut prendre sans rien perdre.'],
['matériel','Matériel','Les pièces que chacun a encore. Un pion vaut 1, un cavalier ou un fou 3, une tour 5, une dame 9.'],
['parades?|pare[srnt]*','Parer','Empêcher ce que l\'autre voulait faire.'],
['s\'interposent|s\'interposer?|interposer?','S\'interposer','Mettre une pièce entre le roi et celle qui l\'attaque.'],
['variantes?','Variante','Une suite de coups possible.'],
['gain de temps|un temps|perdre du temps|gagn\\S+ du temps','Un temps','Un coup. Gagner un temps, c\'est obliger l\'autre à jouer un coup qui ne lui sert à rien.'],
['initiative','Initiative','C\'est toi qui menaces, et l\'autre passe son temps à répondre.'],
['chaîne(?: de pions)?','Chaîne de pions','Des pions en diagonale : chacun protège celui de devant.'],
['paire de fous|deux fous','Les deux fous','Garder ses deux fous est un petit avantage : ensemble, ils couvrent toutes les cases.'],
['petites? pièces?|pièces? légères?','Petites pièces','Les cavaliers et les fous.'],
['Stockfish','Stockfish','Le programme d\'échecs qui calcule les explications. Il tourne dans ton téléphone.'],
],LXR=LX.map(x=>new RegExp(`(?<![\\p{L}\\d'’-])(?:${x[0]})(?![\\p{L}\\d-])`,'iu')),
LXC=/(?<![\p{L}\d.])(?:O-O(?:-O)?[+#]?|(?:[RDTFC][a-h]?[1-8]?x?|[a-h]x)[a-h][1-8](?:=[DTFC])?[+#]?|[a-h][18]=[DTFC][+#]?)(?![\p{L}\d])/u,
LXP={R:'le roi',D:'la dame',T:'la tour',F:'le fou',C:'le cavalier'},
/* « Cxe5+ » devient une phrase */
lxCoup=t=>{const m=/^(O-O(?:-O)?)?([RDTFC])?([a-h])?([1-8])?(x)?([a-h][1-8])?(?:=([DTFC]))?([+#])?$/.exec(t);if(!m)return'';const fin=m[8]=='+'?', et c\'est échec':m[8]=='#'?', et c\'est échec et mat':'';let s;
 if(m[1])s=m[1]=='O-O'?'le petit roque : le roi va vers la tour la plus proche':'le grand roque : le roi va vers la tour la plus loin';
 else{const d=m[6]||m[3]+m[4],q=m[2]?LXP[m[2]]:'le pion';s=m[2]||m[5]?`${q}${m[6]&&(m[3]||m[4])&&(m[2]||m[5])?m[3]?` de la colonne ${m[3]}`:` de la rangée ${m[4]}`:''} ${m[5]?'prend':'va'} en ${d}`:`un pion avance en ${d}`;if(m[7])s+=`, et il devient ${{D:'une dame',T:'une tour',F:'un fou',C:'un cavalier'}[m[7]]}`}
 return s[0].toUpperCase()+s.slice(1)+fin+'.'},
lxOn=()=>P.mo!==0,
/* souligne une fois chaque mot par paragraphe. Ce qui se touche deja n'est pas repris */
lxMarque=el=>{if(el.lxT===el.textContent||el.closest('button,summary,a,#pnl,.ppq,#ctl,label'))return 0;el.lxT=el.textContent;const vu=new Set([...el.querySelectorAll('.mot')].map(x=>+x.dataset.m)),W=document.createTreeWalker(el,4),L=[];while(W.nextNode()){const n=W.currentNode;if(!n.parentElement.closest('button,summary,a,#pnl,.mot,.vh,label,h2,h3,p p'))L.push(n)}let k=0;
 for(let n of L){for(let garde=0;garde<12&&n;garde++){const t=n.data;let b=null;LXR.forEach((r,i)=>{if(vu.has(i)||vu.size>3)return;const m=r.exec(t);if(m&&(!b||m.index<b.j||m.index==b.j&&m[0].length>b.t.length))b={j:m.index,t:m[0],i}});const c=LXC.exec(t);if(c&&(!b||c.index<=b.j)&&lxCoup(c[0]))b={j:c.index,t:c[0],i:-1};if(!b)break;if(b.i>=0)vu.add(b.i);
  const w=n.splitText(b.j),s=w.splitText(b.t.length),u=document.createElement('span');u.className='mot';u.tabIndex=0;u.setAttribute('role','button');u.dataset.m=b.i;w.replaceWith(u);u.append(w);k++;n=s}}return k},
lxFerme=()=>{const d=$('#lx');if(!d)return;d.remove();const o=lxFerme.o;lxFerme.o=null;if(o&&o.isConnected)o.focus({preventScroll:true})},
lxOuvre=u=>{const i=+u.dataset.m,t=u.textContent,[a,b]=i<0?[t,lxCoup(t)]:[LX[i][1],LX[i][2]];lxFerme();const d=document.createElement('div');d.id='lx';d.setAttribute('role','dialog');d.setAttribute('aria-label',a);d.innerHTML=`<div><b></b><p></p></div><button aria-label="Fermer">OK</button>`;d.querySelector('b').textContent=a;d.querySelector('p').textContent=b;document.body.append(d);lxFerme.o=u;d.querySelector('button').onclick=lxFerme;d.querySelector('button').focus({preventScroll:true});if(P.mo!==3){P.mo=3;save();const h=$('.lxa');if(h)h.remove()}},
lxPasse=()=>{const p=$('#panel');if(!p||!lxOn())return;let n=0;p.querySelectorAll('p,li,.ppt').forEach(e=>{n+=lxMarque(e)});if(n&&(P.mo||0)<3&&!p.querySelector('.lxa')&&lxPasse.h!=location.hash){lxPasse.h=location.hash;P.mo=(P.mo||0)+1;save();const e=document.createElement('p');e.className='foot lxa';e.textContent='Touche un mot souligné pour savoir ce qu\'il veut dire.';p.append(e)}},
lxSet=()=>`<h2 class="sec">Mots expliqués</h2><p class="foot">Souligne les mots et les coups d'échecs. Touche-les pour savoir ce qu'ils veulent dire.</p><div class="chips" id="lxc" role="group" aria-label="Mots expliqués">${[[1,'Oui'],[0,'Non']].map(([v,t])=>`<button data-v="${v}" aria-pressed="${!!v==lxOn()}">${t}</button>`).join('')}</div>`,
lxBind=()=>{const c=$('#lxc');if(c)c.onclick=e=>{const b=e.target.closest('[data-v]');if(!b)return;P.mo=+b.dataset.v?3:0;save();c.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x==b))}};
{let r=0;new MutationObserver(()=>{if(!r)r=requestAnimationFrame(()=>{r=0;try{lxPasse()}catch(e){}})}).observe(document.body,{childList:true,subtree:true});
 document.addEventListener('click',e=>{const u=e.target.closest&&e.target.closest('.mot');if(u){e.stopPropagation();e.preventDefault();return lxOuvre(u)}if($('#lx')&&!e.target.closest('#lx'))lxFerme()},true);
 document.addEventListener('keydown',e=>{if(e.key=='Escape'&&$('#lx')){e.stopPropagation();lxFerme()}else if((e.key=='Enter'||e.key==' ')&&e.target.classList&&e.target.classList.contains('mot')){e.preventDefault();lxOuvre(e.target)}},true);
 addEventListener('hashchange',()=>{lxFerme.o=null;lxFerme()})}
