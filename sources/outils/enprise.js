/* Verifie studio/enprise.json : position lisible, coups surs jouables, au moins une piece a trouver. node outils/enprise.js (depuis sources/) */
const fs=require('fs'),h=fs.readFileSync('studio/app.html','utf8'),{Chess}=(m=>m.Chess?m:{Chess:m})(require('chess.js')),F='abcdefgh';
const M=(a,b)=>{const i=h.indexOf(a);if(i<0)throw a;return h.slice(i,h.indexOf(b,i)+b.length)};
const{by,ALL}=eval('(()=>{'+M('const xy=','\n')+M('function hits(','return o}')+M('const ALL=','\n')+M('const by=','\n')+';return{by,ALL}})()');
const L=JSON.parse(fs.readFileSync('studio/enprise.json'));let ko=0;const n=[0,0,0];
for(const[f,v,s]of L){n[v]++;const g=new Chess(f+' - 0 1'),me=g.turn(),J=g.moves({verbose:true}).map(m=>m.from+m.to+(m.promotion||'')),c=ALL.filter(q=>{const p=g.get(q);return p&&!'kp'.includes(p.type)&&(v==2||p.color==me)&&(by(g,q,p.color=='w'?'b':'w').length||!by(g,q,p.color).length)});if(!J.length||!c.length||!s.split(' ').every(m=>J.includes(m))||s.split(' ').length>=J.length){ko++;console.log('RATE',f)}}
console.log(L.length,'positions, par niveau',n.join(', '),':',ko,'ratées');process.exit(ko?1:0);
