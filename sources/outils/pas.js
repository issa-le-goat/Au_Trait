/* Premiers pas : chaque position, chaque coup montre, chaque reponse. node outils/pas.js */
const {Chess}=require('chess.js'),fs=require('fs');const s=fs.readFileSync(__dirname+'/../studio/premiers-pas.js','utf8');
const PAS=new Function(s.slice(0,s.indexOf('const PPG='))+';return PAS')();let bad=[],n=0;const ko=(p,i,x)=>bad.push(`${p.k} ${i+1} : ${x}`);
const FR={K:'R',Q:'D',R:'T',B:'F',N:'C'},fr=x=>x.replace(/[KQRBN]/g,c=>FR[c]);
for(const p of PAS)p.e.forEach((e,i)=>{n++;const vide=/^8(\/8){7}/.test(e.f),g=new Chess();if(!vide&&!g.load(e.f))return ko(p,i,'position illisible');
 if(!vide&&!(e.f.split(' ')[0].match(/k/g)||[]).length)ko(p,i,'pas de roi noir');
 {const q=e.f.split(' ');q[1]=q[1]=='w'?'b':'w';q[3]='-';const c=new Chess();if(!vide&&c.load(q.join(' '))&&c.in_check()&&!e.p)ko(p,i,'le camp qui vient de jouer est en échec')}
 for(const L of[e.m,e.av])if(L){const c=new Chess(e.f);let d;for(const m of L){d=c.move(m);if(!d){ko(p,i,'coup montré impossible : '+m);break}if(d.san!=m)ko(p,i,`écrit ${m}, vrai nom ${d.san}`)}
  if(e.n&&L.length==1&&e.n.map(x=>x[0]).join('')!=fr(L[0]))ko(p,i,'découpage '+e.n.map(x=>x[0]).join('')+' pour '+fr(L[0]))}
 if(e.t=='joue'){if(e.p&&!g.move(e.p))return ko(p,i,'coup d\'avant');const L=g.moves({verbose:true}),B=L.filter(m=>{const c=new Chess(g.fen());c.move(m);return e.ok=='#'?c.in_checkmate():e.ok=='+'?c.in_check():e.ok=='*'||e.ok.includes(m.from+m.to)});
  if(g.in_check()&&!/attaqu|échec|façon/.test(e.q))ko(p,i,'roi en échec sans le dire');if(!B.length)ko(p,i,'aucune bonne réponse');if(e.ok=='*'&&B.length!=L.length)ko(p,i,'?');if(!e.w&&e.ok!='*')ko(p,i,'pas de mot si on se trompe');if(!e.b)ko(p,i,'pas d\'explication');
  for(const k in e.wm||{})if(!L.some(m=>m.from+m.to==k)||B.some(m=>m.from+m.to==k))ko(p,i,'message pour un coup '+k);
  const N=/(?:Joue|À toi :(?: \d\.)?) ([A-Za-z0-9#+-]+)\.?$/.exec(e.q);if(p.g==3&&N){if(B.length!=1||fr(B[0].san)!=N[1].replace(/\.$/,''))ko(p,i,`« ${N[1]} » pour ${B.map(m=>fr(m.san))}`)}}
 if(e.t=='touche'&&!e.c.every(c=>/^[a-h][1-8]$/.test(c)))ko(p,i,'case');
 if(e.t=='quiz'&&(!e.o[e.i]||new Set(e.o).size!=e.o.length))ko(p,i,'réponses');
 for(const q of[e.x,e.q,e.b,e.w].filter(Boolean))if(q.length>330)ko(p,i,'texte long '+q.length)});
/* mat, pat et echec : ce qu'on affirme est vrai */
const E=(k,i)=>new Chess(PAS.find(p=>p.k==k).e[i].f),v=(x,c)=>{n++;c||bad.push(x)};
v('but du jeu : mat',E('plateau',11).in_checkmate());v('mats 1',E('mats',0).in_checkmate());{const c=E('mats',1);v('mats 2 : une seule case, h7',c.in_check()&&c.moves({verbose:true}).map(m=>m.to).join()=='h7')}
v('pat 1',E('pat',0).in_stalemate());v('pat 2',E('pat',1).in_checkmate());v('pat 3',E('pat',2).in_stalemate());{const c=E('pat',3);c.move('Qg6');v('piège du pat',c.in_stalemate())}
{const c=E('echec',3);v('une seule fuite',c.in_check()&&c.moves().length==1)}{const c=E('echec',4);v('se mettre devant',c.in_check())}
console.log(`${PAS.length} leçons, ${n} contrôles, ${bad.length} en défaut`);bad.forEach(x=>console.log(' ',x));process.exit(bad.length?1:0);
