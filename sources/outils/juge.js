/* Le juge du coach et du bilan : les vraies erreurs sont vues, les bons coups restent discrets. node outils/juge.js (depuis sources/) */
const fs=require('fs'),h=fs.readFileSync('studio/app.html','utf8'),{Chess}=(m=>m.Chess?m:{Chess:m})(require('chess.js')),k=require('../../stockfish.asm.js')();
const L=(a,b)=>{const i=h.indexOf(a);if(i<0)throw a;return h.slice(i,h.indexOf(b,i)+b.length)},hook={f:()=>{}};k.onmessage=m=>hook.f(String(m&&m.data!=null?m.data:m));
const sfLoad=async()=>({post:c=>k.postMessage(c),hook:f=>hook.f=f});
const{coJuge,coPerte,QL,biBON}=eval('(()=>{'+L('const biB=','biOUV=10;')+L('const QL=','\n')+L('let sfQ=','coPerte=(a,b)=>Math.max(0,biB(a)-biB(b));')+';return{coJuge,coPerte,QL,biBON}})()');
let ko=0;const ok=(n,c,x='')=>{if(!c)ko++;console.log(c?'OK  ':'RATE',n,x)};
const juge=async s=>{const g=new Chess(),M=s.split(' ');M.slice(0,-1).forEach(x=>{if(!g.move(x))throw x});const f=g.fen(),m=g.move(M[M.length-1]),r=await coJuge(f,m);if(!r)throw'pas de reponse';return coPerte(r.c0.s,-r.ck.s)};
(async()=>{k.postMessage('uci');
for(const[n,s]of[['cas A, 7.Re2','e4 c6 Nc3 Nf6 e5 Nd5 Nf3 d6 d4 Qa5 Bd2 Qc7 Ke2'],['cas B, 2.Re2','e4 e5 Ke2'],['cas B, 3.g4','e4 e5 Ke2 Nf6 g4'],['cavalier donné','e4 e5 Nf3 Nc6 Ng5'],['dame donnée','e4 e5 Qh5 Nc6 Qxf7+']]){const p=await juge(s);ok(n+' : signalé',p>=biBON&&/q[234]/.test(QL(p)[1]),p+' '+QL(p)[0])}
for(const s of['e4','e4 e5 Nf3','e4 e5 Nf3 Nc6 Bc4','e4 e5 Nf3 Nc6 Bc4 Nf6 d3','d4 d5 c4','d4 d5 Bf4 Nf6 e3','e4 c6 d4 d5 Nc3','e4 e5 Nf3 Nc6 Bb5 a6 Ba4','e4 c5 Nf3','e4 e6 d4 d5 e5']){const p=await juge(s);ok(s+' : discret',p<biBON,p)}
/* le bilan du cas A : sept coups lus par le juge, puis des coups neutres */
{const{biCouts,biPhrase}=eval('(()=>{'+L('const biB=','/*FIN*/')+';return{biCouts,biPhrase}})()'),M='e4 c6 Nc3 Nf6 e5 Nd5 Nf3 d6 d4 Qa5 Bd2 Qc7 Ke2'.split(' '),g=new Chess(),E=[];for(let i=0;i<M.length;i++){const f=g.fen(),c=g.turn(),m=g.move(M[i]);if(i%2){E.push({i,f,c,s:E[i-1].ap,b:'',m:m.san});continue}const r=await coJuge(f,m);E.push({i,f,c,s:r.c0.s,ap:-r.ck.s,b:new Chess(f).move(r.c0.m).san,m:m.san})}
const fin=E[12].ap;for(let i=13;i<90;i++)E.push({i,f:'',c:i%2?'b':'w',s:fin,b:'x',m:'y'});const C=biCouts(E,'w'),t=biPhrase(E,'w','l','mat',null,{i:12,b:E[12].b},null,'Kavi',x=>x,x=>x);ok('bilan du cas A : ouverture non félicitée',!/bien joué/.test(t),t);ok('bilan du cas A : 7.Re2 pas compté bon',C[6].p>=biBON,C.filter(x=>x.p<biBON).length+'/'+C.length)}
process.exit(ko?1:0)})();
