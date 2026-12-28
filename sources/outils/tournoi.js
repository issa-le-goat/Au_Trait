/* Les bots jouent entre eux, avec leurs vrais reglages et leurs ouvertures : l'Elo se deduit des resultats.
   node outils/tournoi.js <graine> <minutes> <sortie.json> (depuis sources/), puis node outils/tournoi.js calcul a.json b.json */
const fs=require('fs'),h=fs.readFileSync('studio/app.html','utf8'),{Chess}=(m=>m.Chess?m:{Chess:m})(require('chess.js'));
const M=(a,b)=>{const i=h.indexOf(a);if(i<0)throw a;return h.slice(i,h.indexOf(b,i)+b.length)},LVL=eval(h.match(/const LVL=(\[.*?\]),LNM/)[1]);
/* seuls les niveaux chiffres servent de repere : Solide 1700, Fort 1900, Tres fort 2000 */
const REP={5:1700,6:1900,7:2000},PAIRES=[[0,1],[1,2],[2,3],[3,4],[4,5],[0,2],[1,3],[2,4],[3,5],[4,6],[5,6],[4,7],[5,7]];
if(process.argv[2]=='calcul'){const R=process.argv.slice(3).flatMap(f=>JSON.parse(fs.readFileSync(f))),W={};for(const[a,b,s]of R){const k=a+'-'+b;W[k]=W[k]||[0,0,0];W[k][s==1?0:s==.5?1:2]++}
 const E=[700,900,1200,1370,1630,1700,1900,2000],p=(a,b)=>1/(1+10**((b-a)/400));
 /* repere : 1700 fixe pour le niveau 5 ; les niveaux 6 et 7 se laissent mesurer, pour voir si l'echelle tient */
 const fit=R=>{const e=[...E];for(let t=0;t<4000;t++){const g=Array(8).fill(0);for(const[a,b,s]of R){const d=s-p(e[a],e[b]);g[a]+=d;g[b]-=d}for(let i=0;i<8;i++)if(i!=5)e[i]+=g[i]*3-(e[i]-E[i])*.0005}return e},e=fit(R);
 const B=[];let sd=1;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;for(let k=0;k<30;k++)B.push(fit(R.map(()=>R[rnd()*R.length|0])));
 for(const k in W)console.log('niveaux',k,': gagnées',W[k][0],'nulles',W[k][1],'perdues',W[k][2]);console.log(R.length,'parties');for(let i=0;i<8;i++){const m=B.map(b=>b[i]),v=Math.sqrt(m.reduce((a,x)=>a+(x-e[i])**2,0)/m.length);console.log('niveau',i,'Elo',Math.round(e[i]),i==5?'(repère)':'± '+Math.round(1.96*v))}process.exit()}
const ENG=eval('('+M('function ENG(){','return{think,load,perft}}')+')')();let s=+process.argv[2]||7;const fin=Date.now()+(+process.argv[3]||10)*6e4,out=process.argv[4],R=[];Math.random=()=>(s=(s*16807)%2147483647)/2147483647;Math.random();
function partie(a,b){const g=new Chess(),H=[];while(!g.game_over()&&g.history().length<240){const f=g.fen(),L=g.turn()=='w'?LVL[a]:LVL[b],r=ENG.think({fen:f,...L,t:L.d?L.t:Math.min(L.t,400),h:H.slice(-14)});H.push(f);if(!g.move({...r.m,promotion:r.m.promotion||'q'}))throw f}
 if(g.in_checkmate())return g.turn()=='w'?0:1;if(g.game_over())return.5;const r=ENG.think({fen:g.fen(),t:600}),v=g.turn()=='w'?r.s:-r.s;return v>300?1:v<-300?0:.5}
let i=s%PAIRES.length;while(Date.now()<fin){const[a,b]=PAIRES[i++%PAIRES.length];R.push([a,b,partie(a,b)]);R.push([b,a,partie(b,a)]);fs.writeFileSync(out,JSON.stringify(R))}console.log(R.length,'parties');
