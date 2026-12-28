/* Controle des lecons. node outils/lecons.js [nombre de lecons a lire] (depuis sources/)
   1. legalite : positions, coups attendus, reponse montree, cases et fleches
   2. evaluation : chaque coup accepte perd moins d'un pion sur le meilleur, selon Stockfish
   3. materiel annonce : « un cavalier de plus » se compte, « echange » rend autant qu'il prend
   4. ce que le texte nomme : « le cavalier b1 » doit y etre ; pion passe, colonne ouverte, avant-poste, pion isole se verifient */
const fs=require('fs'),{Chess}=(m=>m.Chess?m:{Chess:m})(require('chess.js')),k=require('../../stockfish.asm.js')();let on=()=>{};k.onmessage=m=>on(String(m&&m.data!=null?m.data:m));
const base=require('../lessons.js'),LESS=base.slice(),lire=n=>fs.readFileSync('studio/'+n,'utf8'),f=lire('finales.js');const FIN0=LESS.length;eval(f.slice(f.indexOf('LESS.push('),f.indexOf('/* la position a jouer')));for(const n of['lecons2.js','lecons3.js','lecons4.js'])eval(lire(n));
/* forteresse : Stockfish 10 la croit perdue, Stockfish 19 (14 secondes) donne 0,00 */
const VU19=['Kf1','Kh1','Kh2'].map(k=>k+' 6k1/8/8/8/3q4/7R/6P1/6K1');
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
(async()=>{k.postMessage('uci');k.postMessage('setoption name Contempt value 0');const max=+process.argv[2]||99;for(const l of LESS.slice(0,max))for(const[i,s]of l.s.entries()){const t=l.t+', étape '+(i+1),g=new Chess();if(s.m)for(const m of s.m.split(' '))ok(t+' coup '+m,!!g.move(m));else ok(t+' position',g.load(s.f)!==false&&new Chess(s.f).fen().split(' ')[0]==s.f.split(' ')[0]);const moi=g.turn(),av=()=>new Chess(g.fen());
 {const p=g.fen().split(' ');p[1]=autre(moi);p[3]='-';ok(t+' : l\'autre roi n\'est pas déjà en échec',!new Chess(p.join(' ')).in_check())}
 for(const c of[...(s.h||[]),...(s.a||[]).flatMap(a=>a.slice(0,2)).filter(Boolean)])ok(t+' case '+c,/^[a-h][1-8]$/.test(c));dit(t+' (texte)',s.x,[av()],moi);if(!s.q)continue;ok(t+' : messages',s.ok&&s.no);dit(t+' (erreur)',s.no,[av()],moi);const a=await go(g.fen(),'movetime 700');
 for(const q of s.q){const h=av(),m=h.move(q);ok(t+' '+q+' jouable',!!m);if(!m)continue;const G=[new Chess(h.fen())];G.d=m.to;
  if(s.r){const w=h.move(s.r);ok(t+' réponse '+s.r+' jouable',!!w);if(w)G.push(new Chess(h.fen()))}
  if(m.captured&&/échang/i.test(l.t+s.x+s.ok)&&G[1]){const d=mat(G[1],moi)-mat(G[1],autre(moi))-mat(g,moi)+mat(g,autre(moi));ok(t+' '+q+' : vrai échange, rien de gagné ni perdu',d==0,'écart '+d)}
  dit(t+' '+q+' (réussi)',s.ok,G,moi);const mu=m.from+m.to+(m.promotion||''),b=await go(g.fen(),'movetime 500 searchmoves '+mu);let p=mu==a.pv.split(' ')[0]?0:Math.max(0,B(a.s)-B(b.s));if(p>=80){const a2=await go(g.fen(),'depth 19 movetime 9000'),b2=await go(g.fen(),'depth 19 movetime 9000 searchmoves '+mu);p=a2.pv.split(' ')[0]==mu?0:Math.max(0,B(a2.s)-B(b2.s))}if(VU19.includes(q+' '+g.fen().split(' ')[0]))p=0;ok(t+' '+q+' sans perte',p<100,p+' meilleur '+a.pv.split(' ')[0]);for(const[re,fn]of DIT)if(re.test(s.ok))ok(t+' '+q+' : « '+s.ok.slice(0,50)+' »',fn(new Chess(G[0].fen()),m))}}
console.log(Math.min(max,LESS.length),'leçons,',n,'contrôles,',ko,'ratés');process.exit(ko?1:0)})().catch(e=>{console.log(String(e).slice(0,300));process.exit(1)});
