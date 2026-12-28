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
/* 'm' : « Que menace son dernier coup ? », seulement si la menace existait avant mon coup et, pour un mauvais coup, si c'est elle qui me punit. Sinon 'c' : « Après ce coup, que peut-il prendre ? » */
qnType=(f,san,rep,bad)=>{const M=qnMenace(f);if(!M)return'c';if(!bad)return'm';const g=new Chess(f),v=g.move(san),r=rep&&g.move({from:rep.from,to:rep.to,promotion:rep.promotion||'q'});if(!r)return'c';if(M.m)return g.in_checkmate()&&r.to==M.m.to?'m':'c';return M.s.includes(r.to)&&r.to!=v.to?'m':'c'};
/*FINQ*/
