/* ==== finales ==== quatre lecons, chacune finie par une position a jouer contre le moteur (#finale-<i>). Positions et coups verifies avec Stockfish 19 (outils/finales.js) */
const FIN0=LESS.length;
LESS.push(
{fi:1,t:'L\'opposition',d:'Deux rois face à face : celui qui doit bouger cède le passage.',s:[
{f:'8/4k3/8/4K3/4P3/8/8/8 b - - 0 1',x:'Les deux rois sont face à face, avec une case entre eux. C\'est aux noirs de jouer : ils doivent s\'écarter. On dit que les blancs ont l\'opposition.',h:['e6'],a:[['e5'],['e7',null,'#c22a1c']]},
{f:'8/4k3/8/4K3/4P3/8/8/8 w - - 0 1',x:'La même position, mais c\'est à toi. Cette fois, c\'est toi qui dois céder : partie nulle si les noirs jouent bien. Un seul temps change tout.',h:['e6']},
{f:'4k3/8/8/4K3/4P3/8/8/8 w - - 0 1',x:'À toi : prends l\'opposition.',q:['Ke6'],ok:'Le roi noir doit s\'écarter, et ton pion a la route ouverte.',no:'Place ton roi juste en face du sien, avec une case entre les deux.'},
{f:'8/8/4k3/8/3K4/8/4P3/8 w - - 0 1',x:'Encore. Un seul coup gagne ici.',q:['Ke4'],ok:'Face à face, une case entre les rois, et c\'est à lui de bouger. Pousser le pion tout de suite aurait donné la nulle.',no:'La partie serait nulle. Cherche la case en face du roi noir.'},
{f:'8/8/4k3/8/4K3/8/4P3/8 w - - 0 1',x:'La règle : le roi marche devant, le pion suit. Et le pion qui avance d\'une case peut servir à passer ton tour, pour garder l\'opposition.',a:[['e2','e3']]}],
jeu:{f:'8/8/4k3/8/4K3/8/4P3/8 w - - 0 1',b:'dame',c:'Amène ton pion à dame.'}},
{fi:1,t:'Le carré du pion',d:'Savoir d\'un coup d\'œil si le roi rattrape le pion.',s:[
{f:'8/8/8/1P3k2/8/8/8/6K1 b - - 0 1',x:'Dessine un carré qui part du pion et va jusqu\'à la dernière rangée. Si le roi noir entre dedans, il rattrape le pion.',h:['b5','c5','d5','e5','b6','e6','b7','e7','b8','c8','d8','e8']},
{f:'8/8/8/1P3k2/8/8/8/6K1 b - - 0 1',x:'À toi, avec les noirs. Entre dans le carré.',q:['Ke6','Ke5'],ok:'Ton roi est dans le carré : il arrivera à temps.',no:'Ton roi reste hors du carré, et le pion passe. Le carré va de b5 à e8.',h:['b5','c5','d5','e5','b6','e6','b7','e7','b8','c8','d8','e8']},
{f:'8/8/8/1P3k2/8/8/8/6K1 w - - 0 1',x:'Même position, mais c\'est aux blancs de jouer. Trouve le coup qui gagne.',q:['b6'],ok:'Le carré rétrécit à chaque pas : le roi noir est resté dehors.',no:'Le roi noir entre dans le carré et la partie est nulle. Pousse !'},
{f:'8/8/8/8/6k1/8/1P6/7K w - - 0 1',x:'Attention au pion qui n\'a pas bougé : il peut avancer de deux cases. Compte le carré à partir de la troisième rangée.',h:['b3','c3','d3','e3','f3','g3','b8','g8'],a:[['b2','b4']]}],
jeu:{f:'8/8/8/6k1/1P6/8/8/7K b - - 0 1',b:'prend',c:'Rattrape le pion avant qu\'il devienne une dame.'}},
{fi:1,t:'La position de Lucena',d:'Tour et pion contre tour : le pont qui fait gagner.',s:[
{f:'6K1/4k1P1/8/8/8/8/7r/5R2 w - - 0 1',x:'Ton pion n\'a plus qu\'une case à faire, mais ton propre roi lui bouche la route. S\'il sort, la tour noire donne échec sans arrêt. Il faut un abri.',h:['g8'],a:[['g7','g8']]},
{f:'6K1/4k1P1/8/8/8/8/7r/5R2 w - - 0 1',x:'D\'abord, éloigne le roi noir avec un échec.',q:['Re1+'],ok:'Le roi noir s\'éloigne, et ton roi pourra sortir par f7.',no:'D\'autres coups gagnent peut-être aussi. Ici, cherche l\'échec qui chasse le roi noir.'},
{f:'6K1/3k2P1/8/8/8/8/7r/4R3 w - - 0 1',x:'Maintenant, le coup du pont : place ta tour sur la quatrième rangée.',q:['Re4'],ok:'Elle attend là pour servir de bouclier à ton roi.',no:'Cherche la case e4. La tour y protégera ton roi plus tard.'},
{f:'8/3k2P1/8/6K1/4R3/8/8/6r1 w - - 0 1',x:'Quelques coups plus tard, la tour noire te donne encore échec. Ferme la route.',q:['Rg4'],ok:'Le pont est fini : plus d\'échec possible, et le pion devient une dame.',no:'Utilise ta tour comme bouclier, entre ton roi et la tour noire.'}],
jeu:{f:'6K1/4k1P1/8/8/8/8/7r/5R2 w - - 0 1',b:'dame',c:'Construis le pont, et amène ton pion à dame.'}},
{fi:1,t:'La défense de Philidor',d:'Tour contre tour et pion : comment tenir la nulle.',s:[
{f:'4k3/7R/r7/3KP3/8/8/8/8 b - - 0 1',x:'Tu as les noirs, et un pion de moins. Ta tour garde la sixième rangée : le roi blanc ne peut pas y monter. Attends, en faisant glisser ta tour sur cette rangée.',h:['a6','b6','c6','d6','e6','f6','g6','h6']},
{f:'4k3/7R/r7/3KP3/8/8/8/8 b - - 0 1',x:'À toi : trouve un coup d\'attente sûr, sur la sixième rangée.',q:['Rb6','Rg6'],ok:'La barrière tient toujours.',no:'Reste sur la sixième rangée, sur une case où rien ne peut prendre ta tour.'},
{f:'4k3/7R/r3P3/3K4/8/8/8/8 b - - 0 1',x:'Le pion a avancé en e6 : son roi ne peut plus s\'y cacher. C\'est le signal. Descends ta tour tout en bas.',q:['Ra1','Ra2','Ra3'],ok:'De loin, elle va donner échec par derrière, et le roi blanc n\'a plus d\'abri.',no:'Descends la tour sur la colonne a, le plus loin possible.'},
{f:'4k3/7R/3KP3/8/8/8/8/r7 b - - 0 1',x:'Le roi blanc menace mat. Donne échec par derrière.',q:['Rd1+'],ok:'Il s\'écarte, et tu recommences. La partie est nulle.',no:'Il faut donner échec tout de suite, depuis la première rangée.'}],
jeu:{f:'4k3/7R/r7/3KP3/8/8/8/8 b - - 0 1',b:'tient',n:15,c:'Tiens quinze coups sans perdre.'}});
/* la position a jouer : le moteur defend ou attaque de son mieux. P.fle {i: 1} */
function pageFi(i){const l=LESS[FIN0+i],J=l&&l.jeu;if(!J)return go('mats');const T1=T;let g=new Chess(J.f),ls=null,busy=0,fini='',n=0,hs=[],txt='',ht=null,aide=0;const me=g.turn(),san=[];
 shell(l.t,'Contre le moteur','mats');B.flip=me=='b';B.cr=false;B.init();
 const pion=()=>ALL.some(s=>{const p=g.get(s);return p&&p.type=='p'}),dame=()=>ALL.some(s=>{const p=g.get(s);return p&&p.type=='q'&&p.color=='w'});
 /* ton objectif est-il atteint, ou manque ? m : le dernier coup */
 function juge(m){const moi=m.color==me;if(g.in_checkmate())return moi?'w':'l';
  if(J.b=='dame'){if(moi&&/[qr]/.test(m.promotion||'')&&!g.moves({verbose:true}).some(x=>x.to==m.to))return g.in_stalemate()?'p':'w';if(g.in_stalemate())return'p';if(!pion()&&!dame()){const t=c=>ALL.some(s=>{const p=g.get(s);return p&&p.type=='r'&&p.color==c});if(t('w')&&!t('b'))return't';if(!(g.turn()==me&&g.moves({verbose:true}).some(x=>x.captured=='r')))return'x'}}
  if(J.b=='prend'){if(!pion()&&!dame())return'w';if(!moi&&m.promotion&&!g.moves({verbose:true}).some(x=>x.to==m.to))return'l';if(g.in_stalemate())return'w'}
  if(J.b=='tient'){if(g.in_stalemate()||g.in_threefold_repetition()||!pion()&&!dame())return'w';if(!moi&&m.promotion&&!g.moves({verbose:true}).some(x=>x.to==m.to))return'l';if(!moi&&n>=J.n)return'w'}
  else if(g.in_threefold_repetition())return'r';return n>=60?'r':''}
 const bon=()=>fini=='w'||fini=='t',DIT={w:J.b=='dame'?'Ton pion est devenu une dame.':J.b=='prend'?'Le pion est arrêté : partie nulle.':'Tu as tenu : c\'est nulle.',l:J.b=='dame'?'Perdu.':J.b=='prend'?'Le pion est passé.':'La défense a cédé.',t:'Tu as pris sa tour. Tu gardes une tour de plus, c\'est gagné.',p:'Pat : partie nulle.',x:'Ton pion est tombé : partie nulle.',r:'Trois fois la même position : partie nulle.'};
 function draw(){B.show(g,ls,busy||fini?null:joue);strip(me,san,san.length);if(ht)B.arrow([ht.from,ht.to]);
  $('#panel').innerHTML=fini?`<h2 class="${bon()?'good':''}" role="status">${bon()?'Réussi !':'Pas cette fois.'}</h2><p class="say">${DIT[fini]}</p>${bon()?'':'<p>Relis la leçon, ou recommence tout de suite.</p>'}`:`<p class="s10t">${J.c}</p>${J.b=='tient'?`<p class="foot">Coup ${Math.min(J.n,n+1)} sur ${J.n}.</p>`:''}${txt}${busy?'<p class="say o" role="status">Le moteur réfléchit…</p>':''}`;
  const sv=LESS[FIN0+i+1];ctl(fini?[['La leçon',()=>go('l-'+(FIN0+i))],...(bon()?[['Rejouer',()=>{T++;pageFi(i)}],[sv?'Finale suivante':'Toutes les leçons',()=>go(sv?'l-'+(FIN0+i+1):'mats'),'pri']]:[['Recommencer',()=>{T++;pageFi(i)},'pri']])]:[['La leçon',()=>go('l-'+(FIN0+i))],['Reprendre',recule,'',!!busy||hs.length<1],['Indice',indice,'',!!busy]]);if(fini)$('#ctl .pri').focus({preventScroll:true})}
 function recule(){const h=hs.pop();g=new Chess();g.load(J.f);san.length=h;const L=san.splice(0);ls=null;for(const s of L){ls=g.move(s);san.push(s)}n--;ht=null;txt='';draw()}
 async function indice(){busy=1;draw();try{const a=await rlAsk(g.fen(),900);if(T!=T1)return;aide=1;busy=0;ht=new Chess(g.fen()).move(a.san);txt=`<p class="say"><b>${fr(ht.san)}</b> ${expl(g.fen(),ht,true)}</p>`}catch(e){if(T!=T1)return;busy=0}draw()}
 function finit(r){fini=r;busy=0;ht=null;if(bon()){const F1=P.fle=P.fle||{},neuf=!F1[i];F1[i]=1;gain(neuf?aide?15:30:5,'m');snd('ok',.1);if(ls)B.bits(ls.to,16)}save();journal('finale_jouee',{id:i,resultat:r});draw()}
 async function joue(m){hs.push(san.length);ls=g.move(m);san.push(ls.san);n++;ht=null;txt='';const r=juge(ls);if(r)return finit(r);busy=1;draw();const t0=performance.now();let a=null;try{a=await rlAsk(g.fen(),700)}catch(e){}if(T!=T1)return;const v=a&&g.moves().includes(a.san)?a.san:g.moves()[0];wait(()=>{ls=g.move(v);san.push(ls.san);busy=0;const q=juge(ls);q?finit(q):draw()},Math.max(0,500-(performance.now()-t0)))}
 draw()}
