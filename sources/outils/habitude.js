/* L'habitude tiree d'une erreur colle-t-elle a l'erreur ? node outils/habitude.js (depuis sources/) */
const fs=require('fs'),h=fs.readFileSync('studio/app.html','utf8'),{Chess}=(m=>m.Chess?m:{Chess:m})(require('chess.js'));
const M=(a,b)=>{const i=h.indexOf(a);if(i<0)throw a;return h.slice(i,h.indexOf(b,i)+b.length)};
const X=eval('(()=>{'+"const F='abcdefgh';const fr=x=>x;"+M('const xy=','\n')+M('const PN={','k:100};')+M('function hits(','return o}')+M('const ALL=','\n')+M('const by=','\n')+M('/* ==== ce qu\'un coup perd','/*FIN*/')+M('function expl(',"return o.slice(0,2).join(' ')}")+M('/* ==== ce qu\'un mauvais coup','/*FINC*/')+M('/* ==== l\'habitude a garder','/*FINH*/')+M('/* ==== le bilan de partie : regles','/*FIN*/')+';return{cause,habTxt,biPhrase}})()');
let ko=0;const ok=(n,c,x='')=>{if(!c)ko++;console.log(c?'OK  ':'RATE',n,':',x)};
const T=(n,L,rep,re,ap=400,pv)=>{const g=new Chess(),m=L.split(' ');m.slice(0,-1).forEach(x=>{if(!g.move(x))throw x});const f=g.fen(),v=g.move(m[m.length-1]),r=new Chess(g.fen()).move(rep),z=X.cause(f,v.san,r,ap,'',{grave:1,pv}),t=X.habTxt(z,f,v.san,r);ok(n+' ('+z.k+')',re.test(t),t)};
T('dame piégée','e4 e5 Nf3 Nc6 Bc4 Bc5 c3 Nf6 d4 d5 exd5 Nxd4 Qa4+ Bd7 Qa5','Bb6',/^Avant de bouger ta dame, vérifie quelles pièces peuvent l'attaquer\.$/);
T('cavalier donné','e4 e5 Nf3 Nc6 Ng5','Qxg5',/Avant de poser ton cavalier/);
T('prise qui perd','e4 e5 Qh5 Nc6 Qxf7+','Kxf7',/Avant de prendre avec ta dame/);
T('mat du fou','f3 e5 g4','Qh4#',/sa dame peut donner échec/,29999);
T('mat du berger','e4 e5 Bc4 Nc6 Qh5 Nf6','Qxf7#',/sa dame peut donner échec/,29999);
/* le bilan d'une partie perdue : l'habitude, puis le coup */
{const E=[...Array(20)].map((_,i)=>({i,c:i%2?'b':'w',s:i<11?30:-500,b:'x',m:i==10?'y':'x'})),h='Avant de bouger ta dame, vérifie quelles pièces peuvent l\'attaquer.',t=X.biPhrase(E,'w','l','mat',null,{i:10,b:'Nf3'},null,'Kavi',x=>x,x=>x,h);ok('bilan',t.includes('Ce que cette partie apprend : '+h)&&/coup 6/.test(t),t);
 const u=X.biPhrase(E.map(e=>({...e,s:e.i<4?30:e.s})),'w','l','mat',null,{i:2,b:'Nf3'},null,'Kavi',x=>x,x=>x,h);ok('bilan, erreur au début',u.includes('Ce que cette partie apprend : '+h),u)}
process.exit(ko?1:0);
