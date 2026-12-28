/* Ce que dit le coach d'un mauvais coup est-il vrai ? node outils/consequence.js (depuis sources/) */
const fs=require('fs'),h=fs.readFileSync('studio/app.html','utf8'),{Chess}=(m=>m.Chess?m:{Chess:m})(require('chess.js'));
const M=(a,b)=>{const i=h.indexOf(a);if(i<0)throw a;return h.slice(i,h.indexOf(b,i)+b.length)};
const X=eval('(()=>{'+"const F='abcdefgh';const fr=x=>x;"+M('const xy=','\n')+M('const PN={','k:100};')+M('function hits(','return o}')+M('const ALL=','\n')+M('const by=','\n')+M('/* ==== ce qu\'un coup perd','/*FIN*/')+M('function expl(',"return o.slice(0,2).join(' ')}")+M('/* ==== ce qu\'un mauvais coup','/*FINC*/')+';return{consequence}})()');
let ko=0;const ok=(n,s,rep,re,ap=150,mieux='')=>{const g=new Chess();if(/\//.test(s))g.load(s.split('|')[0]);const L=(/\//.test(s)?s.split('|')[1]:s).split(' ');L.slice(0,-1).forEach(x=>{if(!g.move(x))throw x});const f=g.fen(),m=g.move(L[L.length-1]);if(!m)throw s;const r=rep?new Chess(g.fen()).move(rep):null;if(rep&&!r)throw rep;const t=X.consequence(f,m.san,r,ap,mieux).replace(/<[^>]*>/g,'');const c=re.test(t);if(!c)ko++;console.log(c?'OK  ':'RATE',n,':',t)};
ok('cas A','e4 c6 Nc3 Nf6 e5 Nd5 Nf3 d6 d4 Qa5 Bd2 Qc7 Ke2','dxe5',/ne peux plus roquer/);
ok('cas B, 2.Re2','e4 e5 Ke2','Nf6',/^Ton roi enferme .*ton fou.*, et tu ne peux plus roquer/);
ok('cas B, 3.g4','e4 e5 Ke2 Nf6 g4','Nxe4',/pion en e4 est sans défense/);
ok('cas B, 3.g4 et 3...d5','e4 e5 Ke2 Nf6 g4','d5',/pion en e4 est attaqué, et rien ne le défend/);
ok('pièce en prise','e4 e5 Nf3 Nc6 Ng5','Qxg5',/tu perds ton cavalier/);
ok('fourchette royale','4k3/8/8/8/1n6/8/6P1/R3K3 w - - 0 30|g3','Nc2+',/Fourchette après Nc2\+ : le cavalier attaque ton roi et ta tour/,300);
ok('mat','f3 e5 g4','Qh4#',/te mate tout de suite avec Qh4#/,29999);
ok('fou enfermé','e4 e5 Bb5 c6 Bf1 Nf6 g3 d5 d3','Bg4',/L'autre répond|enferme|attaqué/,90);
ok('pion donné devant le roi','r1bq1rk1/ppp2ppp/2np1n2/2b1p3/2B1P3/2NP1N2/PPP2PPP/R1BQ1RK1 w - - 0 7|g4','Bxg4',/sans défense|attaqué|défenseurs/);
ok('roi exposé 2','r2q1rk1/ppp2ppp/2np1n2/2b1p3/2B1P1b1/2NP1N1P/PPP2PP1/R1BQ1RK1 w - - 0 7|g3','Bh5',/protégeait ton roi/);
ok('retard','e4 e5 Qh5 Nc6 Bc4 Nf6 Qh4','d5',/cavaliers et fous n'ont pas encore bougé/);
ok('coup raté','rnbqkbnr/ppp2ppp/8/3pp3/4P3/5N2/PPPP1PPP/RNBQKB1R w KQkq - 0 3|a3','dxe4',/pion|prendre/,150,'Nxe5');
process.exit(ko?1:0);
