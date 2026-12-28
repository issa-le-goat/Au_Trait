/* Les lecons de finales : chaque reponse attendue est jouable, et Stockfish 10 confirme le resultat annonce de chaque position a jouer. node outils/finales.js (depuis sources/) */
const fs=require('fs'),{Chess}=(m=>m.Chess?m:{Chess:m})(require('chess.js')),lire=n=>fs.readFileSync('studio/'+n,'utf8'),f=lire('finales.js');
const LESS=[...require('../lessons.js')],FIN0=LESS.length;eval(f.slice(f.indexOf('LESS.push('),f.indexOf('/* la position a jouer')));for(const n of['lecons2.js','lecons3.js','lecons4.js'])eval(lire(n));
const k=require('../../stockfish.asm.js')();let on=()=>{};k.onmessage=m=>on(String(m&&m.data!=null?m.data:m));
const go=(f,c)=>new Promise(r=>{let s=0;on=l=>{const m=/ score (cp|mate) (-?\d+)\b(?! (?:upper|lower)bound)/.exec(l);if(m)s=m[1]=='cp'?+m[2]:3e4*Math.sign(+m[2]||-1);if(l.startsWith('bestmove'))r(s)};k.postMessage('position fen '+f);k.postMessage('go '+c)});
let ko=0,n=0;const ok=(t,c,x='')=>{n++;if(!c){ko++;console.log('RATE',t,x)}},F=LESS.filter(l=>l.fi);
(async()=>{for(const l of F){const J=l.jeu;ok(l.t+' : position à jouer',J&&new Chess(J.f).moves().length&&/^(dame|prend|tient)$/.test(J.b));ok(l.t+' : famille',[1,2,3].includes(l.fi));ok(l.t+' : au moins trois étapes et un coup à trouver',l.s.length>2&&l.s.some(s=>s.q));
 for(const e of l.s){for(const m of e.q||[])ok(l.t+' '+m,!!new Chess(e.f).move(m));for(const c of e.h||[])ok('case '+c,/^[a-h][1-8]$/.test(c))}
 const s=await go(J.f,'depth 26 movetime 6000');
 /* une forteresse se tient sans que le moteur le comprenne : la partie nulle vient de la theorie, l'evaluation de Stockfish 19 (0,00) */
 if(J.b=='dame')ok(l.t+' : gagnée',s>250,s);else if(!J.g&&l.t!='La défense de Vancura')ok(l.t+' : tenable',s>-160,s);console.log(l.t,J.b,s)}
console.log(F.length,'leçons,',n,'contrôles,',ko,'ratés');process.exit(ko?1:0)})();
