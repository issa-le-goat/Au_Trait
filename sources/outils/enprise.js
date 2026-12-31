/* Verifie studio/enprise.json : position lisible, coups surs jouables, au moins une piece a trouver. node outils/enprise.js (depuis sources/) */
const fs=require('fs'),h=fs.readFileSync('studio/app.html','utf8'),{Chess}=(m=>m.Chess?m:{Chess:m})(require('chess.js')),F='abcdefgh';
const M=(a,b)=>{const i=h.indexOf(a);if(i<0)throw a;return h.slice(i,h.indexOf(b,i)+b.length)};
const{by,ALL}=eval('(()=>{'+M('const xy=','\n')+M('function hits(','return o}')+M('const ALL=','\n')+M('const by=','\n')+';return{by,ALL}})()');
const L=JSON.parse(fs.readFileSync('studio/enprise.json'));let ko=0;const n=[0,0,0];
for(const[f,v,s]of L){n[v]++;const g=new Chess(f+' - 0 1'),me=g.turn(),J=g.moves({verbose:true}).map(m=>m.from+m.to+(m.promotion||'')),c=ALL.filter(q=>{const p=g.get(q);return p&&!'kp'.includes(p.type)&&(v==2||p.color==me)&&(by(g,q,p.color=='w'?'b':'w').length||!by(g,q,p.color).length)});if(!J.length||!c.length||!s.split(' ').every(m=>J.includes(m))||s.split(' ').length>=J.length){ko++;console.log('RATE',f)}}
/* un coup annonce comme sur ne doit pas perdre deux pions ou plus sur le meilleur : Stockfish 10 relit chaque coup de la liste */
const SF=require('../../stockfish.asm.js')();let on=()=>{};SF.onmessage=l=>on(String(l.data||l));
const sf=(f,t,seul)=>new Promise(r=>{let s=0;on=l=>{const m=/ score (cp|mate) (-?\d+)\b(?! (?:upper|lower)bound)/.exec(l);if(m)s=m[1]=='cp'?+m[2]:(+m[2]>0?3e4:-3e4);if(l.startsWith('bestmove'))r(s)};SF.postMessage('position fen '+f);SF.postMessage(`go movetime ${t}${seul?' searchmoves '+seul:''}`)});
(async()=>{SF.postMessage('uci');SF.postMessage('setoption name Contempt value 0');
for(const[f0,,s]of L){const f=f0+' - 0 1',b=Math.min(1500,await sf(f,150));for(const u of s.split(' ')){let v=await sf(f,60,u),d=b-Math.min(1500,v);if(d>=220){v=await sf(f,900,u);d=Math.min(1500,await sf(f,900))-Math.min(1500,v)}if(d>=250&&v<400){/* lecture courte trop basse ? on laisse le temps */v=await sf(f,6000,u);d=Math.min(1500,await sf(f,6000))-Math.min(1500,v)}/* toujours tres gagnant : le coup reste bon */if(d>=250&&v<400){ko++;console.log('RATE pas sur',f,u,d)}}}
console.log(L.length,'positions, par niveau',n.join(', '),':',ko,'ratées');process.exit(ko?1:0);})();
