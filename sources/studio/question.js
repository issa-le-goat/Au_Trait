/* ==== la question avant de jouer ==== regles pures, testees par outils/question.js
   P.qn {b : questions avant un mauvais coup, g : avant un bon, k : 0 a 4, plus il est haut moins on demande}
   Une question sur deux tombe sur un bon coup : la poser ne dit donc pas si le coup est bon */
const QNP=[1,.8,.6,.4,.25],
/* faut-il demander ? d : demi-coups depuis la derniere question, al : un nombre au hasard entre 0 et 1 */
qnPose=(bad,q,d,al)=>{const p=QNP[q.k||0];return bad?al<p:d>=6&&(q.g||0)<=(q.b||0)&&al<.4*p},
/* bien repondu : garder un bon coup, ou changer un mauvais */
qnNote=(q,bad,change)=>{const k=q.k||0;return{b:(q.b||0)+(bad?1:0),g:(q.g||0)+(bad?0:1),k:!!bad==!!change?Math.min(4,k+1):Math.max(0,k-2)}},
/* ce que l'autre menacait deja avant mon coup : {m : mat} , {s : [cases]} ou null */
qnMenace=f=>{const g=new Chess(f),me=g.turn(),e=me=='w'?'b':'w';if(g.in_check())return null;const z=csTour(g,e);if(!z)return null;const m=z.moves({verbose:true}).find(x=>{const d=new Chess(z.fen());d.move(x);return d.in_checkmate()});if(m)return{m};const S=ALL.filter(s=>{const p=g.get(s);return p&&p.color==me&&/[nbrq]/.test(p.type)&&echange(z,s)[0]>=2});return S.length?{s:S}:null},
/* la question suit la vraie cause (cause(), dans consequence.js). avant : la position juste avant son dernier coup.
   'm' son dernier coup creait une menace, et c'est elle qui compte ; 'c' mon coup laisse une piece en prise ; 'k' mon coup abime mon roi ; 'r' le reste */
qnType=(f,san,rep,bad,avant,z)=>{const g=new Chess(f),me=g.turn(),e=me=='w'?'b':'w',v=g.move(san),r=rep&&g.move({from:rep.from,to:rep.to,promotion:rep.promotion||'q'}),M=qnMenace(f);
 /* la menace existait-elle deja avant son dernier coup ? */
 const deja=(()=>{if(!M||!avant)return null;const h=new Chess(avant);if(h.turn()!=e)return null;return M.m?h.moves({verbose:true}).some(x=>{const d=new Chess(avant);d.move(x);return d.in_checkmate()&&x.to==M.m.to}):M.s.filter(s=>h.get(s)&&h.get(s).color==me&&echange(new Chess(avant),s)[0]>=2)})(),neuve=M&&(M.m?!deja&&M:M.s.some(s=>!(deja||[]).includes(s)));
 if(neuve&&(!bad||r&&(M.m?g.in_checkmate()&&r.to==M.m.to:M.s.includes(r.to)&&r.to!=v.to&&!(deja||[]).includes(r.to))))return'm';
 if(!bad){if(v.piece=='k')return'k';const h=new Chess(f);h.move(san);return h.moves({verbose:true}).some(x=>x.captured)?'c':'r'}
 const k=z&&z.k;return['roi','roque','mat'].includes(k)?'k':['prise','double','piege','menace'].includes(k)||k=='perte'&&r&&r.captured?'c':'r'},
QNQ={m:['Que menace son dernier coup ?','Regarde ses échecs et ses prises.'],c:['Qu\'est-ce qu\'il peut prendre après ce coup ?','Regarde chacune de tes pièces.'],k:['Que devient ton roi après ce coup ?','Regarde par où on peut l\'attaquer.'],r:['Que va-t-il répondre ?','Imagine son coup le plus gênant.']};
/*FINQ*/
