/* Controle des lecons. node outils/lecons.js [nombre de lecons a lire] (depuis sources/)
   1. legalite : positions, coups attendus, reponse montree, cases et fleches
   2. evaluation : chaque coup accepte perd moins d'un pion sur le meilleur, selon Stockfish
   3. materiel annonce : « un cavalier de plus » se compte, « echange » rend autant qu'il prend
   5. gain ou nulle annonces : l'evaluation profonde doit le confirmer apres le coup attendu, ou dans la position montree. « La partie serait nulle » se verifie sur tous les autres coups.
      SF19=/chemin/vers/stockfish-19.js utilise Stockfish 19 ; sinon, le Stockfish 10 de l'appli, plus longtemps. GN=1 ne lance que cette partie
   4. ce que le texte nomme : « le cavalier b1 » doit y etre ; pion passe, colonne ouverte, avant-poste, pion isole se verifient */
const fs=require('fs'),{Chess}=(m=>m.Chess?m:{Chess:m})(require('chess.js')),k=require('../../stockfish.asm.js')();let on=()=>{};k.onmessage=m=>on(String(m&&m.data!=null?m.data:m));
const base=require('../lessons.js'),LESS=base.slice(),lire=n=>fs.readFileSync('studio/'+n,'utf8'),f=lire('finales.js');const FIN0=LESS.length;eval(f.slice(f.indexOf('LESS.push('),f.indexOf('/* la position a jouer')));for(const n of['lecons2.js','lecons3.js','lecons4.js'])eval(lire(n));
/* forteresse : Stockfish 10 la croit perdue, Stockfish 19 (14 secondes) donne 0,00 */
const VU19=[...['Kf1','Kh1','Kh2'].map(k=>k+' 6k1/8/8/8/3q4/7R/6P1/6K1'),
/* plusieurs coups gagnent, et la note de Stockfish 10 varie d'une fois a l'autre. Stockfish 19, 25 millions de positions : +6,4 et +6,0. Le gain est controle a part (gainNulle) */
'Rd2 1r6/8/8/1P2k3/1K6/8/7R/8','Re2 6r1/8/8/3k2P1/6K1/8/R7/8',
/* Stockfish 10 hesite avec Rd7. Stockfish 19, profondeur 25 : Rd4 est le meilleur coup (-0,09), Rd7 perd (-2,50) */
'Rd4 8/5pk1/6p1/7p/p6P/r5P1/3R1PK1/8'];
const go=(f,c)=>new Promise(r=>{let s=0,pv='';on=l=>{const m=/ score (cp|mate) (-?\d+)\b(?! (?:upper|lower)bound).* pv (.+)/.exec(l);if(m){s=m[1]=='cp'?+m[2]:3e4*Math.sign(+m[2]||-1);pv=m[3]}if(l.startsWith('bestmove'))r({s,pv})};k.postMessage('position fen '+f);k.postMessage('go '+c)});
const B=x=>Math.max(-1e3,Math.min(1e3,x));let ko=0,n=0;const ok=(t,c,x='')=>{n++;if(!c){ko++;console.log('RATE',t,x)}};
const F='abcdefgh',CASES=[...F].flatMap(c=>[1,2,3,4,5,6,7,8].map(r=>c+r)),V={p:1,n:3,b:3,r:5,q:9,k:0},NOM={roi:'k',dame:'q',tour:'r',fou:'b',cavalier:'n',pion:'p'},pcs=(g,q)=>CASES.map(s=>({s,...g.get(s)})).filter(p=>p.type&&q(p));
const compte=(g,c,t)=>pcs(g,p=>p.type==t&&p.color==c).length,mat=(g,c)=>pcs(g,p=>p.color==c).reduce((a,p)=>a+V[p.type],0),autre=c=>c=='w'?'b':'w';
/* pions de camp c capables d'attaquer un jour la case s sans changer de colonne */
const chasse=(g,s,c)=>pcs(g,p=>p.type=='p'&&p.color==c&&Math.abs(F.indexOf(p.s[0])-F.indexOf(s[0]))==1&&(c=='b'?p.s[1]>s[1]:p.s[1]<s[1])).length;
/* verite d'un texte sur les positions g (avant, apres, apres la reponse) ; moi : le camp du joueur */
function dit(t,x,G,moi){for(const m of x.matchAll(/\b(roi|dame|tour|fou|cavalier|pion)s?(?: (?:noire?|blanche?|passé|arrière))? (?:en )?([a-h][1-8])\b/g)){if(/(il faut une?|plus de|mets ta) $/i.test(x.slice(0,m.index)))continue;ok(`${t} : « ${m[0]} »`,G.some(g=>(g.get(m[2])||{}).type==NOM[m[1]]));}
 for(const m of x.matchAll(/(?:pions) ([a-h][1-8]) et ([a-h][1-8])/g))ok(`${t} : « ${m[0]} »`,G.some(g=>[m[1],m[2]].every(s=>(g.get(s)||{}).type=='p')));
 for(const m of x.matchAll(/\b(cavalier|fou|tour|dame|pion)s? de plus\b/g)){const p=NOM[m[1]],av=x.slice(0,m.index),qui=/(noirs|blancs) ont [^.]*$/.exec(av),c=qui?qui[1][0]=='n'?'b':'w':/\bIl a [^.]*$/.test(av)?autre(moi):moi,N=/deux $/.test(av)?2:1;ok(`${t} : « ${m[0]} »`,G.some(g=>compte(g,c,p)-compte(g,autre(c),p)==N&&mat(g,c)-mat(g,autre(c))==N*V[p]),G.map(g=>mat(g,moi)-mat(g,autre(moi))).join(' puis '))}
 const g=G[0];for(const m of x.matchAll(/colonne ([a-h]) n'a plus de pion/g))ok(`${t} : colonne ${m[1]} ouverte`,!pcs(g,p=>p.type=='p'&&p.s[0]==m[1]).length);
 for(const m of x.matchAll(/pion ([a-h][1-8]) est passé/g)){const c=g.get(m[1])?.color;ok(`${t} : ${m[1]} passé`,c&&!pcs(g,p=>p.type=='p'&&p.color!=c&&Math.abs(F.indexOf(p.s[0])-F.indexOf(m[1][0]))<2&&(c=='w'?p.s[1]>m[1][1]:p.s[1]<m[1][1])).length)}
 for(const m of x.matchAll(/pion ([a-h][1-8]) n'a plus de voisin/g)){const c=g.get(m[1])?.color;ok(`${t} : ${m[1]} isolé`,c&&!pcs(g,p=>p.type=='p'&&p.color==c&&Math.abs(F.indexOf(p.s[0])-F.indexOf(m[1][0]))==1).length)}
 if(/trois pions contre trois/.test(x))ok(t+' : trois pions contre trois',compte(g,'w','p')==3&&compte(g,'b','p')==3);
 if(/plus que son roi et ses pions/.test(x)){const z=G[G.length-1];ok(t+' : plus que roi et pions',!pcs(z,p=>p.color!=moi&&!'kp'.includes(p.type)).length)}
 if(/aucun pion noir ne peut le chasser|plus de pion pour le chasser|aucun pion ne peut le chasser/.test(x)){const z=G[G.length-1],s=(x.match(/en ([a-h][1-8])/)||[])[1]||G.d;ok(t+' : avant-poste',s&&z.get(s)&&!chasse(z,s,'b'))}}
/* un message precis, verifie a part */
const DIT=[[/juste devant : le pion d5/,(g,m)=>m.to=='d4'&&g.get('d5')],[/deux pions d'un coup : b7 et f7/,(g,m)=>{const p=g.fen().split(' ');p[1]='w';p[3]='-';const h=new Chess(p.join(' '));return['b7','f7'].every(c=>h.moves({verbose:true}).some(x=>x.from==m.to&&x.to==c))}],[/ne peut plus passer la colonne e/,g=>!g.moves({verbose:true}).some(m=>m.piece=='k'&&m.to[0]<='e')&&pcs(g,p=>p.type=='k'&&p.color==g.turn())[0].s[0]>'e'],[/regarde maintenant jusqu'en d8/,(g,m)=>['d2','d3','d4','d5','d6','d7'].every(s=>!g.get(s))&&m.to=='d1'],[/tour en jeu/,(g,m)=>/[kq]/.test(m.flags)]];
/* ---- 5. gain et nulle ---- */
let gx=null;if(process.env.SF19){const c=require('child_process').spawn('node',[process.env.SF19],{stdio:['pipe','pipe','ignore']});let b='';gx={f:()=>{},p:c,say:t=>c.stdin.write(t+'\n')};c.stdout.on('data',d=>{b+=d;let i;while((i=b.indexOf('\n'))>=0){gx.f(b.slice(0,i).trim());b=b.slice(i+1)}});gx.say('uci')}
/* note profonde, vue du camp c */
const loin=(f,c)=>new Promise(r=>{const z=new Chess(f);if(z.in_checkmate())return r(z.turn()==c?-3e4:3e4);if(z.game_over())return r(0);let s=0;const l=l=>{const m=/ score (cp|mate) (-?\d+)\b(?! (?:upper|lower)bound)/.exec(l);if(m)s=m[1]=='cp'?+m[2]:3e4*Math.sign(+m[2]||-1);if(l.startsWith('bestmove'))r(f.split(' ')[1]==c?s:-s)};if(gx){gx.f=l;gx.say('position fen '+f);gx.say('go nodes '+(process.env.NOEUDS||6e6))}else{on=l;k.postMessage('position fen '+f);k.postMessage('go movetime 9000')}});
const nbP=f=>f.split(' ')[0].replace(/[^a-z]/gi,'').length,GAGNE=(s,f)=>s>=(nbP(f)<8?300:150),/* peu de pieces : le moteur garde un petit avantage affiche dans des positions nulles. Les finales gagnees sont au-dessus de 300 */
NULLE=(s,f)=>Math.abs(s)<=(nbP(f)<8?150:80);
/* des forteresses que Stockfish 10 croit perdues. Stockfish 19, 25 millions de positions : 0,00 */
const NUL19=['8/8/8/3k4/3q4/5R2/5PK1/8'];
async function gainNulle(max){const apres=(f,m)=>{const g=new Chess(f);return g.move(m)?g.fen():null},dire=(t,c,s,f,x)=>ok(`${t} : ${c}`,c=='gain'?GAGNE(s,f):c=='pion'?s>=80:NULLE(s,f)||NUL19.includes(f.split(' ')[0])&&!gx,`« ${x.slice(0,90)} » note ${s} ${f}`);
 /* temoins : deux anciennes positions, nulles, ou la lecon annoncait un gain. Le controle doit les refuser */
 for(const[f,m]of[['r7/8/8/4k3/1P6/2K5/7R/8 w - - 0 1','Rd2'],['7r/8/8/3k4/6P1/5K2/R7/8 w - - 0 1','Re2']]){const a=apres(f,m),s=await loin(a,'w');ok('témoin '+m+' : reconnu nul',!GAGNE(s,a),s)}
 /* les lecons retouchees gardent leur position et leur coup */
 const pos=(n,i,f,q)=>{const x=LESS[n].s[i-1];ok(`leçon ${n}, étape ${i} : position et coup`,x.f==f&&(!q||x.q.join()==q),x.f+' '+(x.q||''))};
 pos(19,3,'1r6/8/8/1P2k3/1K6/8/7R/8 w - - 0 1','Rd2');pos(19,6,'1r6/8/8/1P2k3/1K6/8/3R4/8 b - - 0 1');
 pos(22,2,'6r1/8/8/3k2P1/6K1/8/R7/8 w - - 0 1','Re2');ok('leçon 22 : les échecs de face',/peu avancé.*nulle par des échecs de face/.test(LESS[22].s.map(s=>s.x).join(' ')));
 {const g=new Chess(LESS[26].s[2].f),m=g.move('Re3');ok('leçon 26, étape 3 : en e3, la dame prend la tour',/en e3, la dame la prendrait/.test(LESS[26].s[2].x)&&m&&g.moves().some(x=>/^Qxe3/.test(x)))}
 /* 4...d5 5.d3 : partout ou va le cavalier, Cc6+ est un echec a la decouverte qui attaque la dame */
 {const x=LESS[20].s[4];ok('leçon 20, étape 5 : seulement De7',x.q.join()=='Qe7'&&!/pion qui défend/.test(x.no)&&/d3 l'attaque encore/.test(x.nd.d5));const b=new Chess();(x.m+' d5 d3').split(' ').forEach(m=>b.move(m));const L=b.moves({verbose:true}).filter(m=>m.from=='e4'),mal=[];for(const m of L){const h=new Chess(b.fen());h.move(m);if(m.to[1]<'5'){if(!h.moves({verbose:true}).some(y=>y.to==m.to&&y.captured))mal.push(m.san);continue}const w=h.moves({verbose:true}).find(y=>y.from=='e5'&&y.to=='c6');if(!w){mal.push(m.san);continue}h.move(w);if(!h.in_check()||h.get('d8').type!='q'||h.moves({verbose:true}).some(y=>y.captured=='q'))mal.push(m.san)}ok('leçon 20 : si le cavalier recule, Cc6 donne échec et attaque la dame ; ailleurs, il est pris',!mal.length,mal.join(' '));
  const f=apres(new Chess((()=>{const g=new Chess();x.m.split(' ').forEach(m=>g.move(m));return g.fen()})()).fen(),'d5'),g=new Chess(f);g.move('d3');ok('leçon 20 : après d5 et d3, du matériel tombe',(await loin(g.fen(),'w'))>=120)}
 for(const[n,l]of LESS.slice(0,max).entries())for(const[i,s]of l.s.entries()){const t=`leçon ${n}, ${l.t}, étape ${i+1}`,g=new Chess();if(s.m)s.m.split(' ').forEach(m=>g.move(m));else g.load(s.f);const f=g.fen(),me=g.turn();
  if(!s.q){if(/partie nulle|c'est nulle|rien à gagner/.test(s.x))dire(t,'nulle',await loin(f,me),f,s.x);if(/noirs ont de grandes chances de gagner/.test(s.x))dire(t,'gain',await loin(f,'b'),f,s.x);continue}
  const autres=g.moves({verbose:true}).filter(m=>!s.q.includes(m.san));
  for(const q of s.q){const a=apres(f,q);if(/coup gagne|coup qui gagne/.test(s.x)||/est gagnée|Elle est perdue/.test(s.ok)||/coups (peuvent gagner|gagnent)|gagne encore|plus simple à gagner/.test(s.no))dire(t+' '+q,'gain',await loin(a,me),a,s.x+' / '+s.ok);if(/gagne le pion/.test(s.x))dire(t+' '+q,'pion',await loin(a,me),a,s.x);if(/La partie est nulle|mais nulle/.test(s.ok))dire(t+' '+q,'nulle',await loin(a,me),a,s.ok)}
  /* ce que la lecon dit des autres coups */
  const c=/(serait|est) nulle/.test(s.no)?'nulle':/est perdue/.test(s.no)?'perdue':'';if(c||/seul coup gagne/.test(s.x)){const faux=[];for(const m of autres){const a=apres(f,m.san),e=await loin(a,me);if(c=='perdue'?!GAGNE(-e,a):GAGNE(e,a))faux.push(m.san+' '+e)}ok(`${t} : les autres coups, « ${(c?s.no:s.x).slice(0,60)} »`,!faux.length,faux.join(', ')+' '+f)}
  if(/D'autres coups (peuvent gagner|gagnent)/.test(s.no)){let b=0;for(const m of autres){const a=apres(f,m.san);if(GAGNE(await loin(a,me),a)){b=1;break}}ok(t+' : un autre coup gagne vraiment',b,f)}
  const p=/Pousser le pion tout de suite aurait donné la nulle/.test(s.ok);if(p)for(const m of autres.filter(m=>m.piece=='p')){const a=apres(f,m.san);dire(t+' '+m.san,'nulle',await loin(a,me),a,s.ok)}}
 if(gx)gx.p.kill()}
(async()=>{k.postMessage('uci');k.postMessage('setoption name Contempt value 0');const max=+process.argv[2]||99;if(!process.env.GN)for(const l of LESS.slice(0,max))for(const[i,s]of l.s.entries()){const t=l.t+', étape '+(i+1),g=new Chess();if(s.m)for(const m of s.m.split(' '))ok(t+' coup '+m,!!g.move(m));else ok(t+' position',g.load(s.f)!==false&&new Chess(s.f).fen().split(' ')[0]==s.f.split(' ')[0]);const moi=g.turn(),av=()=>new Chess(g.fen());
 {const p=g.fen().split(' ');p[1]=autre(moi);p[3]='-';ok(t+' : l\'autre roi n\'est pas déjà en échec',!new Chess(p.join(' ')).in_check())}
 for(const c of[...(s.h||[]),...(s.a||[]).flatMap(a=>a.slice(0,2)).filter(Boolean)])ok(t+' case '+c,/^[a-h][1-8]$/.test(c));dit(t+' (texte)',s.x,[av()],moi);if(!s.q)continue;ok(t+' : messages',s.ok&&s.no);dit(t+' (erreur)',s.no,[av()],moi);for(const x in s.nd||{}){const h=av();ok(t+' erreur '+x+' jouable',!!h.move(x)&&!s.q.includes(x));dit(t+' (erreur '+x+')',s.nd[x],[av(),h],moi)}const a=await go(g.fen(),'movetime 700');
 for(const q of s.q){const h=av(),m=h.move(q);ok(t+' '+q+' jouable',!!m);if(!m)continue;const G=[new Chess(h.fen())];G.d=m.to;
  if(s.r){const w=h.move(s.r);ok(t+' réponse '+s.r+' jouable',!!w);if(w)G.push(new Chess(h.fen()))}
  /* la suite montree : jouable, et mes coups y restent bons */
  const S=s.su&&(Array.isArray(s.su)?s.su:s.su[q]);if(S){let mx=0;for(const w of S){if(h.turn()==moi&&!h.game_over()){const z=await go(h.fen(),'movetime 400'),v=new Chess(h.fen()).move(w);if(v){const c=await go(h.fen(),'movetime 400 searchmoves '+v.from+v.to+(v.promotion||''));mx=Math.max(mx,B(z.s)-B(c.s))}}const x=h.move(w);ok(t+' '+q+' suite '+w+' jouable',!!x&&x.san==w,x&&x.san);if(!x)break;G.push(new Chess(h.fen()))}ok(t+' '+q+' : mes coups de la suite sont bons',mx<120,mx)}
  if(m.captured&&/échang/i.test(l.t+s.x+s.ok)&&G[1]){const d=mat(G[1],moi)-mat(G[1],autre(moi))-mat(g,moi)+mat(g,autre(moi));ok(t+' '+q+' : vrai échange, rien de gagné ni perdu',d==0,'écart '+d)}
  dit(t+' '+q+' (réussi)',s.ok,G,moi);const mu=m.from+m.to+(m.promotion||''),b=await go(g.fen(),'movetime 500 searchmoves '+mu);let p=mu==a.pv.split(' ')[0]?0:Math.max(0,B(a.s)-B(b.s));if(p>=80){const a2=await go(g.fen(),'depth 19 movetime 9000'),b2=await go(g.fen(),'depth 19 movetime 9000 searchmoves '+mu);p=a2.pv.split(' ')[0]==mu?0:Math.max(0,B(a2.s)-B(b2.s))}if(VU19.includes(q+' '+g.fen().split(' ')[0]))p=0;ok(t+' '+q+' sans perte',p<100,p+' meilleur '+a.pv.split(' ')[0]);for(const[re,fn]of DIT)if(re.test(s.ok))ok(t+' '+q+' : « '+s.ok.slice(0,50)+' »',fn(new Chess(G[0].fen()),m))}}
await gainNulle(max);
console.log(Math.min(max,LESS.length),'leçons,',n,'contrôles,',ko,'ratés');process.exit(ko?1:0)})().catch(e=>{console.log(String(e).slice(0,300));process.exit(1)});
