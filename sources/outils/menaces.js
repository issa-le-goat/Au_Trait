/* Verifie studio/menaces.json : dernier coup, menace, phrase affichee, parades. Les regles sont celles de l'appli, le juge est Stockfish 10 (les positions ont ete choisies avec Stockfish 19).
   node outils/menaces.js [vite] (depuis sources/) */
const fs=require('fs'),h=fs.readFileSync('studio/app.html','utf8'),{Chess}=(m=>m.Chess?m:{Chess:m})(require('chess.js'));
const M=(a,b)=>{const i=h.indexOf(a);if(i<0)throw a;return h.slice(i,h.indexOf(b,i)+b.length)},pas=x=>x.endsWith(',')?x.slice(0,-1)+';':x;
const X=eval('(()=>{'+"const F='abcdefgh';"+M('const xy=','\n')+M('const PN={','k:100};')+M('function hits(','return o}')+M('const ALL=','\n')+M('const by=','\n')+M('/* ==== ce qu\'un coup perd','/*FIN*/')+M('const MEN=','\n')+M('const mnDe=','/*FIN*/').replace(/fr\(/g,'String(')+';return{MEN,mnTxt,mnCases,mnReste,mnPare,mnAvant,mnVue,mnUci,by}})()');
let ko=0,n=0;const ok=(t,c,x='')=>{n++;if(!c){ko++;console.log('RATE',t,x)}};
const SF=require('../../stockfish.asm.js')();let on=()=>{};SF.onmessage=l=>on(String(l.data||l));
const sf=(f,t,seul)=>new Promise(r=>{let s=0;on=l=>{const m=/ score (cp|mate) (-?\d+)\b(?! (?:upper|lower)bound)/.exec(l);if(m)s=m[1]=='cp'?+m[2]:(+m[2]>0?3e4-+m[2]:-3e4-+m[2]);if(l.startsWith('bestmove'))r(s)};SF.postMessage('position fen '+f);SF.postMessage(`go movetime ${t}${seul?' searchmoves '+seul:''}`)});
(async()=>{SF.postMessage('uci');SF.postMessage('setoption name Contempt value 0');const vus=new Set();
for(const x of X.MEN){const[id,f,l,T,ci,S,lv,k]=x,g=new Chess(),v=g.load(f),me=g.turn();ok(id+' position',v!==false);ok(id+' unique',!vus.has(id));vus.add(id);
 const p=X.mnAvant(f,l),q=p.fen().split(' ');q[1]=me=='w'?'b':'w';q[3]='-';const av=new Chess(q.join(' '));const d=av.move({from:l.slice(0,2),to:l.slice(2,4)});ok(id+' dernier coup jouable, sans prise',d&&!d.captured);ok(id+' meme position ensuite',d&&av.fen().split(' ')[0]==f.split(' ')[0]);
 const N=X.mnVue(f);for(const u of T){const m=X.mnUci(N,u);ok(id+' menace jouable '+u,m);if(!m)continue;const c=new Chess(N.fen());c.move(m);if(k=='m')ok(id+' mat '+u,c.in_checkmate());if(k=='c'||k=='d')ok(id+' prise '+u,m.captured);if(k=='f')ok(id+' fourchette '+u,u!=T[0]||ci.length>1&&ci.every(s=>X.by(c,s,m.color).includes(m.to)),ci)}
 ok(id+' la menace marche sans parade',X.mnReste(x,N));const t=X.mnTxt(x);ok(id+' phrase',!/undefined|null/.test(t),t);if(process.argv[2]=='textes')console.log(lv,k,me,t.replace(/<.?b>/g,''),'|',S.map(u=>{const c=new Chess(f),m=X.mnUci(c,u);c.move(m);return m.san+' '+X.mnPare(x,m,c)}).slice(0,3).join(' / '));
 for(const u of S){const m=X.mnUci(new Chess(f),u);ok(id+' parade jouable '+u,m)}ok(id+' un choix a faire',S.length<g.moves().length*.4);
 if(process.argv[2])continue;const best=await sf(f,900),z=await sf(N.fen(),500);ok(id+' la menace coute cher',z+best>150,z+best);let pire=1e9;for(const u of S){let s=await sf(f,350,u);if(best-s>=140)s=await sf(f,6000,u)-(await sf(f,6000))+best;pire=Math.min(pire,s)}ok(id+' parades au niveau du meilleur coup',best-pire<140,[best,pire])}
console.log(X.MEN.length,'positions,',n,'contrôles,',ko,'ratés');process.exit(ko?1:0)})();
