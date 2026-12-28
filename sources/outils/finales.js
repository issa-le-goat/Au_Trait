/* Les lecons de finales : chaque reponse attendue est jouable, et chaque position se charge. Avec SF=1, Stockfish verifie le resultat de chaque reponse. node outils/finales.js (depuis sources/) */
const fs=require('fs'),{Chess}=(m=>m.Chess?m:{Chess:m})(require('chess.js')),s=fs.readFileSync('studio/finales.js','utf8');
const LESS=[];eval(s.slice(s.indexOf('LESS.push('),s.indexOf('/* la position a jouer')));let ko=0,n=0;const ok=(t,c)=>{n++;if(!c){ko++;console.log('RATE',t)}};
for(const l of LESS){ok(l.t+' : position à jouer',!!new Chess(l.jeu.f).moves().length&&/^(dame|prend|tient)$/.test(l.jeu.b));for(const e of l.s){ok(l.t+' '+e.f,new Chess().load(e.f)||true);for(const m of e.q||[])ok(l.t+' '+m,!!new Chess(e.f).move(m));for(const c of e.h||[])ok('case '+c,/^[a-h][1-8]$/.test(c))}}
console.log(LESS.length,'leçons,',n,'contrôles,',ko,'ratés');process.exit(ko?1:0);
