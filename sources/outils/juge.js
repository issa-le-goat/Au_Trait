/* Le juge du coach et du bilan : les vraies erreurs sont vues, les bons coups restent discrets. node outils/juge.js (depuis sources/) */
const fs=require('fs'),h=fs.readFileSync('studio/app.html','utf8'),{Chess}=(m=>m.Chess?m:{Chess:m})(require('chess.js')),k=require('../../stockfish.asm.js')();
const L=(a,b)=>{const i=h.indexOf(a);if(i<0)throw a;return h.slice(i,h.indexOf(b,i)+b.length)},hook={f:()=>{}};k.onmessage=m=>hook.f(String(m&&m.data!=null?m.data:m));
const sfLoad=async()=>({post:c=>k.postMessage(c),hook:f=>hook.f=f});
/* les regles du materiel, dont le bilan a besoin */
const REG="const F='abcdefgh';const fr=x=>x;"+L('const xy=','\n')+L('const PN={','k:100};')+L('function hits(','return o}')+L('const ALL=','\n')+L('const by=','\n')+L('/* ==== ce qu\'un coup perd','/*FIN*/');
const{coJuge,coPerte,QL,biBON}=eval('(()=>{'+REG+'const '+L('pnNet=(P,C)=>','c:c.sort(t)}}')+';const '+L('csTour=(g,c)=>','?h:null}')+';const '+L('csGagne=g=>','if(v>b[0])b=[v,s]}return b}')+';const '+L('csPerte=(g0,pv,c','ok.p.length?ok:null}')+';const '+L('pnBilan=(f,L,me)','(J.find(pres)||z),pr}}')+';'+L('const biB=','biOUV=10;')+L('const QL=','\n')+L('let sfQ=','return biPer(d,a,b)};')+'return{coJuge,coPerte,QL,biBON}})()');
let ko=0;const ok=(n,c,x='')=>{if(!c)ko++;console.log(c?'OK  ':'RATE',n,x)};
const juge=async s=>{const g=new Chess(),M=s.split(' ');M.slice(0,-1).forEach(x=>{if(!g.move(x))throw x});const f=g.fen(),m=g.move(M[M.length-1]),r=await coJuge(f,m);if(!r)throw'pas de reponse';return coPerte(r.c0.s,-r.ck.s)};
process.on("unhandledRejection",e=>{console.log("RATE",String(e&&e.stack||e).slice(0,600));process.exit(1)});
(async()=>{k.postMessage('uci');
for(const[n,s]of[['cas A, 7.Re2','e4 c6 Nc3 Nf6 e5 Nd5 Nf3 d6 d4 Qa5 Bd2 Qc7 Ke2'],['cas B, 2.Re2','e4 e5 Ke2'],['cas B, 3.g4','e4 e5 Ke2 Nf6 g4'],['cavalier donné','e4 e5 Nf3 Nc6 Ng5'],['dame donnée','e4 e5 Qh5 Nc6 Qxf7+']]){const p=await juge(s);ok(n+' : signalé',p>=biBON&&/q[234]/.test(QL(p)[1]),p+' '+QL(p)[0])}
for(const s of['e4','e4 e5 Nf3','e4 e5 Nf3 Nc6 Bc4','e4 e5 Nf3 Nc6 Bc4 Nf6 d3','d4 d5 c4','d4 d5 Bf4 Nf6 e3','e4 c6 d4 d5 Nc3','e4 e5 Nf3 Nc6 Bb5 a6 Ba4','e4 c5 Nf3','e4 e6 d4 d5 e5']){const p=await juge(s);ok(s+' : discret',p<biBON,p)}
/* le bilan du cas A : sept coups lus par le juge, puis des coups neutres */
{const{biCouts,biPhrase}=eval('(()=>{'+REG+L('const biB=','/*FIN*/')+';return{biCouts,biPhrase}})()'),M='e4 c6 Nc3 Nf6 e5 Nd5 Nf3 d6 d4 Qa5 Bd2 Qc7 Ke2'.split(' '),g=new Chess(),E=[];for(let i=0;i<M.length;i++){const f=g.fen(),c=g.turn(),m=g.move(M[i]);if(i%2){E.push({i,f,c,s:E[i-1].ap,b:'',m:m.san});continue}const r=await coJuge(f,m);E.push({i,f,c,s:r.c0.s,ap:-r.ck.s,b:new Chess(f).move(r.c0.m).san,m:m.san})}
const fin=E[12].ap;for(let i=13;i<90;i++)E.push({i,f:'',c:i%2?'b':'w',s:fin,b:'x',m:'y'});const C=biCouts(E,'w'),t=biPhrase(E,'w','l','mat',null,{i:12,b:E[12].b},null,'Kavi',x=>x,x=>x);ok('bilan du cas A : ouverture non félicitée',!/bien joué/.test(t),t);ok('bilan du cas A : 7.Re2 pas compté bon',C[6].p>=biBON,C.filter(x=>x.p<biBON).length+'/'+C.length)}
/* du materiel donne : au moins une erreur, meme quand la partie est deja jouee. Le meme avis pour le coach, le bilan et Mes parties */
{const X=eval('(()=>{'+REG+L('const biB=','/*FIN*/').replace(/\/\*FIN\*\/$/,'')+'\n'+h.match(/rlB=x=>[^\n]*?\)\)/)[0].replace(/^/,'const ')+';const '+L('rlPerte=(E,k)=>','\n').trim().replace(/,$/,'')+';return{matPerdu,matNote,biCouts,rlPerte}})()');
const P1='e4 c6 Ke2 Nf6 e5 Nd5 c3 d6 d4 dxe5 c4 Nf4+ Kf3 c5 d5 Nc6 Bxf4 Nd4+ Ke4 Bf5+ Ke3 Nc2+ Kd2 exf4 Nc3 Nxa1 Ne4 Bxe4 Qxa1 e6 f3 Qa5+ Kd1 Bg6 d6 Qb6 d7+ Kxd7 Ne2 Bd6 Nc3 Be5 Kc1 Rhf8 Qb1',note=async(n,f0,s,att)=>{const g=new Chess();if(f0)g.load(f0);const M=s.split(' ');M.slice(0,-1).forEach(x=>{if(!g.move(x))throw x});const f=g.fen(),m=g.move(M[M.length-1]);if(!m)throw s;const me=m.color,v=me=='w'?1:-1,r=await coJuge(f,m),pe=X.matPerdu(f,m.san,r.ck.m,r.c0.s,-r.ck.s),q=QL(X.matNote(coPerte(r.c0.s,-r.ck.s),pe)),rep=new Chess(g.fen()).move(r.ck.m).san,E=[{i:0,f,c:me,s:r.c0.s*v,b:new Chess(f).move(r.c0.m).san,m:m.san},{i:1,f:g.fen(),c:g.turn(),s:-r.ck.s*v,b:rep,m:''}],a=QL(X.biCouts(E,me)[0].p),b=QL(X.rlPerte(E,0));ok(n,att.test(q[0])&&(a[0]==q[0]&&b[0]==q[0]),[q[0],a[0],b[0]].join(' / ')+' '+r.c0.s+' -> '+-r.ck.s)};
await note('point 1 : 23.Db1 donne la dame, partie déjà perdue',0,P1,/^Gaffe/);
await note('dame donnée, partie déjà gagnée','4r1k1/1p3pp1/p6p/8/3Q4/2N5/PPP2PPP/1K1R4 w - - 0 1','Qe5',/^Gaffe/);
await note('pièce donnée, partie déjà perdue','rnbqkb1r/pppp1ppp/8/4p3/2B1P3/8/PPPP1PPP/RNB1K1NR w KQkq - 0 4','Bxf7+',/^(Gaffe|Erreur)/);
await note('vrai sacrifice : le mat de Légal',0,'e4 e5 Nf3 d6 Bc4 Bg4 Nc3 g6 Nxe5',/^(Excellent|Bon coup)/);
await note('échange égal',0,'e4 e5 Nf3 Nc6 Bb5 a6 Bxc6',/^(Excellent|Bon coup)/);
await note('partie déjà gagnée, petite perte sans matériel : discret','4k3/8/8/8/8/3QK3/8/8 w - - 0 1','Kf3',/^(Excellent|Bon coup)/);
await note('partie déjà perdue, coup neutre : discret','rnb1kbnr/pppppppp/8/8/8/8/PPPPqPPP/RNB1KBNR b kq - 0 1'.replace('PPPPqPPP','PPPP1PPP').replace(' b kq',' w KQkq').replace('rnb1kbnr','rnbqkbnr'),'h3',/^(Excellent|Bon coup)/)}
process.exit(ko?1:0)})();
