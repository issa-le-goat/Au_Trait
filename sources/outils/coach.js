/* Le coach dit-il la verite sur les pieces donnees ? node outils/coach.js */
const fs=require('fs'),h=fs.readFileSync('studio/app.html','utf8'),{Chess}=(m=>m.Chess?m:{Chess:m})(require('chess.js'));
const M=(a,b)=>{const i=h.indexOf(a);if(i<0)throw a;return h.slice(i,h.indexOf(b,i)+b.length)},E=eval('('+M('function ENG(){','return{think,load,perft}}')+')')();
const X=eval('(()=>{'+"const F='abcdefgh';"+M('const xy=','\n')+M('const PN={','k:100};')+M('function hits(','return o}')+M('const ALL=','\n')+M('const by=','\n')+M('/* ==== ce qu\'un coup perd','/*FIN*/')+M('function expl(',"return o.slice(0,2).join(' ')}")+M('function suSac(','})}')+M('const QL=','\n')+';return{expl,perdu,perduTxt,suSac,QL,echange}})()');
let ko=0;const ok=(n,c,x='')=>{if(!c)ko++;console.log(c?'OK  ':'RATE',n,x)};
/* la meme regle que dans la partie contre un bot : petit moteur, puis Stockfish si une piece est donnee */
const SF=require('../../stockfish.asm.js')();let on=()=>{};SF.onmessage=l=>on(String(l.data||l));
const sf=f=>new Promise(r=>{let s=0;on=l=>{const m=/ score (cp|mate) (-?\d+)\b(?! (?:upper|lower)bound)/.exec(l);if(m)s=m[1]=='cp'?+m[2]:(+m[2]>0?3e4-+m[2]:-3e4-+m[2]);if(l.startsWith('bestmove')){const u=l.split(' ')[1];r({s,m:{from:u.slice(0,2),to:u.slice(2,4)}})}};SF.postMessage('position fen '+f);SF.postMessage('go movetime 1500')});
async function juge(L){const g=new Chess();L.slice(0,-1).forEach(s=>{if(!g.move(s))throw s});const f=g.fen(),c0=E.think({fen:f,t:600}),m=g.move(L[L.length-1]),ck=E.think({fen:g.fen(),t:600}),d=X.suSac(f,m)?await(async()=>{const a=await sf(f),b=await sf(g.fen());return{loss:a.s+b.s,...b}})():null,pr=d?d.loss:c0.s+ck.s,pe=pr>=150?X.perdu(f,m.san,(d||ck).m):null,sac=!pe&&pr<80&&(d||ck).s<=100&&X.suSac(f,m);return{loss:pr,q:pe?'Gaffe':X.QL(pr)[0],t:X.expl(f,m,true,pe?'perd':sac?'sac':undefined)+(pe?' '+X.perduTxt(pe):''),pe}}
(async()=>{SF.postMessage('uci');
for(const[n,L,att]of[['1.e4 d5 2.Cf3 dxe4 3.Cg5 Ff5 4.Cxh7',['e4','d5','Nf3','dxe4','Ng5','Bf5','Nxh7'],'Tu perds ton cavalier contre un pion.'],['1.e4 e5 2.Cf3 Cc6 3.Cg5',['e4','e5','Nf3','Nc6','Ng5'],'Tu perds ton cavalier.'],['dame contre pion',['e4','e5','Qh5','Nc6','Qxf7+'],'Tu perds ta dame contre un pion.']]){const r=await juge(L);ok(n+' : pas de sacrifice',!/sacrifice/.test(r.t),r.t);ok(n+' : '+att,r.t.includes(att));ok(n+' : gaffe',r.q=='Gaffe',r.loss)}
/* un vrai sacrifice connu : l'attaque Fegatello, 6.Cxf7 */
{const r=await juge(['e4','e5','Nf3','Nc6','Bc4','Nf6','Ng5','d5','exd5','Nxd5','Nxf7']);ok('Fegatello : sacrifice confirmé',/c'est un sacrifice/.test(r.t)&&r.q!='Gaffe',r.t+' '+r.loss)}
{const r=await juge(['e4','e5','Nf3','Nc6','Bb5','a6','Bxc6']);ok('échange fou contre cavalier : rien de perdu',!r.pe&&!/sacrifice/.test(r.t),r.t)}
{const g=new Chess('4k3/8/8/3p4/4P3/8/8/4K3 w - - 0 1');ok('échange simple',X.echange(g,'d5')[0]==1)}
process.exit(ko?1:0)})();
