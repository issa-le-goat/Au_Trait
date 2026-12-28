/* La question avant de jouer. node outils/question.js (depuis sources/) */
const fs=require('fs'),h=fs.readFileSync('studio/app.html','utf8'),{Chess}=(m=>m.Chess?m:{Chess:m})(require('chess.js'));
const M=(a,b)=>{const i=h.indexOf(a);if(i<0)throw a;return h.slice(i,h.indexOf(b,i)+b.length)};
const X=eval('(()=>{'+"const F='abcdefgh';const fr=x=>x;"+M('const xy=','\n')+M('const PN={','k:100};')+M('function hits(','return o}')+M('const ALL=','\n')+M('const by=','\n')+M('/* ==== ce qu\'un coup perd','/*FIN*/')+M('function expl(',"return o.slice(0,2).join(' ')}")+M('/* ==== ce qu\'un mauvais coup','/*FINC*/')+M('/* ==== la question avant de jouer','/*FINQ*/')+';return{qnPose,qnNote,qnType,cause,QNQ}})()');
let ko=0,s=7;const al=()=>(s=s*16807%2147483647)/2147483647,ok=(n,c,x='')=>{if(!c)ko++;console.log(c?'OK  ':'RATE',n,x)};
/* un joueur qui repond juste une fois sur deux, 15 % de mauvais coups */
const joue=(juste,N)=>{let q={},d=9,n=[0,0],coups=0;for(let i=0;i<N;i++){const bad=al()<.15;coups++;d+=2;if(X.qnPose(bad,q,d,al())){n[bad?1:0]++;d=0;q=X.qnNote(q,bad,al()<juste?bad:!bad)}}return{q,n,part:n[0]/(n[0]+n[1]),taux:(n[0]+n[1])/coups}};
const a=joue(.5,8000),b=joue(1,8000);ok('une question sur deux avant un bon coup',a.part>.42&&a.part<.58,a.part.toFixed(2));ok('la même chose quand on répond bien',b.part>.42&&b.part<.58,b.part.toFixed(2));ok('moins de questions quand on répond bien',b.taux<a.taux*.6,`${b.taux.toFixed(3)} contre ${a.taux.toFixed(3)}`);
ok('une erreur remonte la fréquence',X.qnNote({k:4},true,false).k==2&&X.qnNote({k:1},false,true).k==0);
const T=(n,L,rep,bad,att,ap=300)=>{const g=new Chess(),m=L.split(' '),av=new Chess();m.slice(0,-1).forEach(x=>{if(!g.move(x))throw x});m.slice(0,-2).forEach(x=>av.move(x));const f=g.fen(),v=g.move(m[m.length-1]),r=rep?new Chess(g.fen()).move(rep):null,z=bad?X.cause(f,v.san,r,ap,'',{grave:1}):null,t=X.qnType(f,v.san,r,bad,av.fen(),z);ok(n,t==att,t+(z?' ('+z.k+')':''))};
T('1.e4 e5 2.Re2 : 1...e5 ne menace rien, mon roi est abîmé','e4 e5 Ke2','Nf6',true,'k',100);
T('Cg5 donne le cavalier : pièce en prise','e4 e5 Nf3 Nc6 Ng5','Qxg5',true,'c');
T('mat du berger pas vu : vraie menace','e4 e5 Bc4 Nc6 Qh5 Nf6','Qxf7#',true,'m',29999);
T('pion qui attaque le cavalier, oublié : vraie menace','e4 e5 Nf3 Nc6 Nc3 d5 a3 d4 h3','dxc3',true,'m');
T('cavalier attaqué depuis deux coups : ce n\'est plus son dernier coup','e4 e5 Nf3 Nc6 Nc3 Nf6 a3 d5 h3 d4 g3 a6 b3','dxc3',true,'c');
T('mat du fou : mon roi','f3 e5 g4','Qh4#',true,'k',29999);
T('bon coup qui pare la menace','e4 e5 Bc4 Nc6 Qh5 g6','Qf3',false,'m');
T('bon coup sans menace, rien à prendre','e4 e5 Nf3','Nc6',false,'c'.replace('c','r'));
ok('chaque question a son aide, sans le coup',['m','c','k','r'].every(k=>X.QNQ[k].length==2&&!/[a-h][1-8]|mieux|meilleur/i.test(X.QNQ[k].join(' '))));
process.exit(ko?1:0);
