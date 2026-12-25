/* ==== l'accueil s'ouvre sur une position a jouer ==== P.jb {k, p: copie du probleme, pour l'afficher avant que la liste arrive}, P.jbf: jour ou elle a compte pour la seance */
const jbOk=()=>P.lvl!=null&&!(P.lvl===0&&(neuf()||(P.last||{}).h=='pas'&&!ppFini())),
jbCopie=p=>({k:p.k,p:{k:p.k,id:p.id,start:p.start,side:p.side,mv:p.mv,l:p.l,alt:p.alt,c:p.c,r:p.r,th:p.th,why:p.why,court:p.court}}),
jbBon=p=>p&&p.mv&&p.start&&!P.p[p.k];
/* la meme position tant qu'elle n'est ni jouee ni changee. Liste absente : une position embarquee */
function jbPos(autre){const v=P.jb;if(!autre&&v&&jbBon(v.p||pbDe(v.k)))return v.p||pbDe(v.k);const non=v?[v.k]:[];let p=ready?mixPick(0,non):null;A.jbs=0;if(!p){A.jbs=1;p=PUZZLES.find(p=>jbBon(p)&&p.c!='pion'&&!p.soft&&!non.includes(p.k)&&p.mv.length<4)}if(!p)return null;P.jb=jbCopie(p);save();return p}
/* la liste arrive : la position de secours, pas encore touchee, laisse la place a une position de ton niveau */
function jbPret(){if(!$('#jb')||!A.jbs||A.jbt)return;A.jbs=0;P.jb=null;T++;jbBind()}
/* ce qui est en cours, avec la position exacte */
function jbRep(){const G=P.game;if(G&&Array.isArray(G.m)&&G.m.length>1){const b=bots().find(x=>x.id==G.b),g=new Chess();let l=null;for(const s of G.m)if(!(l=g.move(s)))break;if(b&&l)return{go:'partie',f:g.fen(),l,flip:G.me=='b',t:`Ta partie contre ${b.n}`,b:'Reprendre la partie'}}
 const d=typeof s10Rep=='function'&&s10Rep();if(d)return d;
 if(seOk()&&!P.sea.f&&P.sea.r.length){const S=P.sea,i=Math.min(S.l.length-1,S.i+(S.r[S.i]!==undefined?1:0)),s=S.l[i];let f,flip=false,l=null;const o=s.t=='o'||s.t=='ouv'?seOp(s.k):null,p=s.t=='p'||s.t=='pb'?pbDe(s.k):null,e=s.t=='e'?ERR().find(e=>e.i==s.k):null;if(o){const x=jbLec('o-'+s.k);[f,l]=x?x:[fenOf([],0),null];flip=o.side=='b'}else if(p){f=p.start;flip=p.side=='b';l=p.l?{from:p.l.slice(0,2),to:p.l.slice(2)}:null}else if(e){f=e.f;flip=f.split(' ')[1]=='b'}else if(s.t=='dec'&&DM[s.k]){f=dcP(s.k)[s.m=='j'?2:0][1];flip=f.split(' ')[1]=='b'}if(f)return{go:'seance',f,l,flip,t:`Ta séance, étape ${i+1} sur ${S.l.length}`,b:'Reprendre ma séance'}}
 const E=P.enc;if(E&&E.n>0&&E.d>=jDans(-7)){const x=jbLec(E.h),o=seOp(E.h.slice(2));if(x&&o)return{go:E.h,f:x[0],l:x[1],flip:o.side=='b',t:o.vars[+E.h.slice(E.h.lastIndexOf('-')+1)].name,b:'Reprendre la leçon'}}return null}
/* position d'une lecon arretee en route */
const jbLec=h=>{const E=P.enc,o=E&&E.h==h&&seOp(h.slice(2));if(!o)return null;const v=o.vars[+h.slice(h.lastIndexOf('-')+1)],g=new Chess();let l=null;for(let i=0;i<Math.min(E.n,v.mv.length);i++)l=g.move(v.mv[i][0]);return[g.fen(),l]};
function jbHtml(){return`<section id="jb" aria-labelledby="jbh"><div id="board"></div><div class="jbs"><h2 id="jbh">À toi de jouer</h2><p id="jbt" role="status"></p><div class="jbb"><button class="act sec2" id="jbg"></button><button class="jbl" id="jba"></button></div></div></section>`}
/* la grande carte : ce qui est en cours, sinon la suite habituelle */
function jbCarte(c){const R=jbRep();return R?`<button class="cont" data-go="${R.go}" data-rep="1">${mini(R.f,R.flip)}<span><small>Reprendre</small><b>${R.t}</b></span><i aria-hidden="true"></i></button>`:`<button class="cont" data-go="${c.go}">${c.m}<span><small>${c.s}</small><b>${c.t}</b></span><i aria-hidden="true"></i></button>`}
document.addEventListener('click',e=>{if(e.target.closest&&e.target.closest('[data-rep]'))journal('accueil_reprise')},true);
function jbBind(){if(!$('#jb'))return;const t0=performance.now(),t=$('#jbt'),bg=$('#jbg'),ba=$('#jba'),dit=(x,c='')=>{t.textContent=x;t.className=c};
 bg.textContent='Série de 10';bg.classList.add('sec2');bg.onclick=()=>go('serie10');ba.textContent='Autre position';const p=jbPos();
 if(!p){B.flip=false;B.init();B.show(new Chess(),null,null);dit(ready||failed?'Tu as tout résolu à ton niveau.':'Je cherche une position…');ba.hidden=true;if(!ready&&!failed)setTimeout(()=>$('#jb')&&t.isConnected&&route(),300);return}
 let j=0;A.jbt=0;$('#board').addEventListener('pointerdown',()=>A.jbt=1,{once:true});
 /* la page defile si on touche une case vide ; une piece a jouer ou un choix en cours garde le doigt */
 $('#board').addEventListener('touchstart',e=>{const r=$('#board').getBoundingClientRect(),X=Math.floor((e.touches[0].clientX-r.left)/r.width*8),Y=Math.floor((e.touches[0].clientY-r.top)/r.height*8),k='abcdefgh'[B.flip?7-X:X]+(B.flip?Y+1:8-Y),pc=B.g&&B.on&&B.g.get(k);if(e.cancelable&&!e.target.closest('.pro')&&(B.sel||pc&&pc.color==B.g.turn()))e.preventDefault()},{passive:false});const c=pbCons(p);dit(c);const J=pbJeu(p,{dit:(x,g)=>{if(g=='attente')return;dit(x,g);if(g=='oups'){ba.textContent='Un indice';ba.onclick=()=>J.indice()}},essai:ok=>{if(!j++)journal('accueil_joue',{ok,delai:Math.round((performance.now()-t0)/100)/10})},
  fin:r=>{pbCompte(p,r,'accueil');const nx=ready&&mixPick(0,[p.k]);P.jb=nx?jbCopie(nx):null;P.jbf=jJour();save();dit(pbCourt(p)||'C\'est ça !','ok');bg.textContent='Continuer';bg.classList.remove('sec2');ba.textContent='Autre position';ba.onclick=autre;if(t.isConnected)bg.focus({preventScroll:true})}});
 const autre=()=>{journal('accueil_autre');jbPos(1);T++;jbBind()};ba.onclick=autre}
