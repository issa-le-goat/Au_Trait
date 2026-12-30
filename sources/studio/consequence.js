/* ==== ce qu'un mauvais coup coute, en une phrase ==== regles pures, testees par outils/consequence.js
   f : position avant, san : mon coup, rep : la reponse du moteur ({from, to, san}), ap : note apres, vue de l'autre, mieux : le coup conseille.
   o.grave : erreur ou gaffe. On dit alors d'abord la perte concrete, et jamais le developpement. o.l : ce que le coup coute, en centiemes de pion. o.pv : la suite du moteur apres mon coup, o.pv0 : sa suite sans mon coup, en coups ecrits.
   Chaque phrase se lit sur l'echiquier ou vient du moteur. Sinon, on montre la reponse adverse. cause() rend {k : le genre, t : la phrase, s : la case de la piece perdue} */
const csQui=t=>/[rq]/.test(t),csCap=t=>t[0].toUpperCase()+t.slice(1),
/* la meme position, au tour de c */
csTour=(g,c)=>{const p=g.fen().split(' ');if(p[1]!=c){p[1]=c;p[3]='-'}const h=new Chess();return h.load(p.join(' '))?h:null},
/* combien de coups a la piece posee en s */
csMob=(g,s,c)=>{const h=csTour(g,c);return h?h.moves({verbose:true}).filter(m=>m.from==s).length:0},
csListe=L=>enSuite(L),
/* une liste de pieces, comptee : « un fou et deux pions » */
csDes=L=>{const n={};L.forEach(k=>n[k]=(n[k]||0)+1);return enSuite(Object.keys(n).map(k=>n[k]>1?`${['','','deux','trois','quatre'][n[k]]||n[k]} ${PUNE[k].slice(PUNE[k].indexOf(' ')+1)}s`.replace('chevals','chevaux'):PUNE[k]))},
csPer=x=>{const n=x.p.filter(k=>k=='p').length,d=x.p.filter(k=>k!='p').map(k=>PM[k]);if(n)d.push(n>1?csDes(Array(n).fill('p')):x.p.length>1?PUNE.p:'un pion');return`Tu perds ${enSuite(d)}${x.c.length?` contre ${csDes(x.c)}`:''}.`},
/* si c'etait a e de jouer, combien gagnerait-il au mieux par des prises sur une case ? les pieces visees d'abord */
/* une prise qui gagne vraiment : apres elle, il ne me reprend pas autant ailleurs, et ne me mate pas. Rend [le coup, le gain] */
csGagne=g=>{let b=[null,0];for(const m of g.moves({verbose:true})){if(!m.captured)continue;const h=new Chess(g.fen());h.move(m);if(h.moves({verbose:true}).some(y=>{const z=new Chess(h.fen());z.move(y);return z.in_checkmate()}))continue;const q=csPrend(h,h.turn())[0],n=PVV[m.captured]-q;if(q>PVV[m.captured]/2)continue;if(n>b[1]||n==b[1]&&b[0]&&PVV[m.piece]<PVV[b[0].piece])b=[m,n]}return b},
csPrend=(g,e)=>{const h=csTour(g,e);if(!h||h.in_check()&&g.turn()!=e)return[0,''];let b=[0,''];for(const s of new Set(h.moves({verbose:true}).filter(m=>m.captured).map(m=>m.to))){const v=echange(h,s)[0];if(v>b[0])b=[v,s]}return b},
/* h : c'est a moi, et certaines de mes pieces sont attaquees. On essaie tous mes coups, et l'echec qui attaque encore la piece.
   {p : case} si une piece n'a plus de sortie, {d : [case, case]} si je ne peux pas en sauver deux, sinon null */
csPiege=(h,c)=>{const e=c=='w'?'b':'w',V=x=>PVV[x];if(h.in_check())return null;const z=csTour(h,e);if(!z)return null;const S=ALL.filter(s=>{const p=h.get(s);return p&&p.color==c&&/[nbrq]/.test(p.type)&&echange(z,s)[0]>=2}).sort((a,b)=>V(h.get(b).type)-V(h.get(a).type));if(!S.length)return null;
 const M=h.moves({verbose:true}).map(m=>{const g=new Chess(h.fen());g.move(m);const don=m.captured?V(m.captured):0;return{m,g,don,mat:g.in_checkmate(),w:csTour(g,e)}});if(M.some(x=>x.mat))return null;
 /* un echec ne sauve rien, sauf s'il prend une piece ou s'il est donne par la piece visee */
 const N=M.filter(x=>x.don>=2||S.includes(x.m.from)||!x.g.in_check());
 const tient=(x,s)=>{const q=x.m.from==s?x.m.to:s,w=x.w;if(!w)return true;if(w.get(q)&&w.get(q).color==c&&echange(w,q)[0]-x.don>=2)return false;return!w.moves({verbose:true}).some(y=>{const d=new Chess(w.fen());d.move(y);if(!d.in_check()||!hits(d,y.to).includes(q)||d.moves({verbose:true}).some(t=>t.to==y.to))return false;return V(d.get(q).type)-(by(d,q,c).length?V(d.get(y.to).type):0)-x.don>=2})};
 for(const s of S)if(!M.some(x=>tient(x,s)))return{p:s};
 return S.length>1&&!N.some(x=>S.every(s=>tient(x,s))&&csPrend(x.g,e)[0]-x.don<2)?{d:S.slice(0,2)}:null},
/* une suite du moteur a partir de g0 : ce que c y perd pour de bon, une fois les echanges finis. min : 2 pour une piece, 1 pour un pion */
csPerte=(g0,pv,c,min=2,N=9)=>{const g=new Chess(g0.fen()),P=[],C=[],o='qrbnp';let ok=null;const L=(pv||[]).slice(0,N),net=()=>{const p=P.slice(),k=[];for(const x of C){const j=p.indexOf(x);j<0?k.push(x):p.splice(j,1)}const t=(a,b)=>o.indexOf(a)-o.indexOf(b);return{p:p.sort(t),c:k.sort(t),b:k.reduce((a,x)=>a+PVV[x],0)-p.reduce((a,x)=>a+PVV[x],0)}};
 for(let i=0;i<L.length;i++){const m=g.move(L[i]);if(!m||m.promotion)break;if(m.captured)(m.color==c?C:P).push(m.captured);if(i<L.length-1&&!/x/.test(L[i+1])){const n=net();ok=n.b<=-min||n.b<0&&n.p.length&&PVV[n.p[0]]>2&&n.c.every(x=>x=='p')?n:null}}return ok&&ok.p.length?ok:null},
/* une menace claire apres son coup : mat, ou une prise qui gagne */
csMenace=(h,e,r)=>{const c=e=='w'?'b':'w',z=csTour(h,e);if(!z||h.in_check())return null;const m=z.moves({verbose:true}).find(x=>{const d=new Chess(z.fen());d.move(x);return d.in_checkmate()});if(m)return{m};const pris=h.moves({verbose:true}).some(x=>x.to==r.to&&x.captured&&PVV[x.captured]-(()=>{const d=new Chess(h.fen());d.move(x);return echange(d,x.to)[0]})()>=0),S=ALL.filter(s=>{const p=h.get(s);return p&&p.color==c&&/[nbrq]/.test(p.type)&&echange(z,s)[0]>=2&&!(pris&&hits(h,r.to).includes(s)&&by(h,s,e).length<2)}).sort((a,b)=>PVV[h.get(b).type]-PVV[h.get(a).type]);if(S.length)return{s:S};
 const n=ALL.map(s=>[s,by(h,s,e).length,by(h,s,c).length]).find(([s,a,d])=>{const p=h.get(s);return!pris&&p&&p.color==c&&/[nbr]/.test(p.type)&&a>d&&d>0&&hits(h,r.to).includes(s)});return n?{n}:null};
/* finale de pions : apres mon coup, mon roi ne rattrape plus un pion passe, alors que le bon coup le rattrapait */
const csCarre=(f,m,mieux)=>{if(m.piece!='k'||!mieux||/[nbrq]/i.test(f.split(' ')[0]))return null;const c=m.color,e=c=='w'?'b':'w',X=s=>s.charCodeAt(0)-97,loin=(k,s,g)=>{const y=+s[1],d=Math.min(5,e=='w'?8-y:y-1),b=e=='w'?8:1;return Math.max(Math.abs(X(k)-X(s)),Math.abs(+k[1]-b))>d},g=new Chess(f);const M=g.move(mieux);if(!M||M.piece!='k')return null;
 const s=ALL.find(s=>{const p=g.get(s);return p&&p.type=='p'&&p.color==e&&!ALL.some(t=>{const q=g.get(t);return q&&q.type=='p'&&(q.color==c?Math.abs(X(t)-X(s))<2:X(t)==X(s))&&(e=='w'?t[1]>s[1]:t[1]<s[1])})&&loin(m.to,s)&&!loin(M.to,s)});
 return s?`Ton roi s'éloigne trop du pion ${s} : il ne peut plus le rattraper avant la dernière rangée.`:null};
const consequence=(...a)=>cause(...a).t;
/* l'adversaire a joue autre chose que la reponse du moteur : la phrase le dit. x : son coup prevu, ecrit */
const csAutre=(t,x)=>{const X=`<b>${x}</b>`;return t.split(X+', et tu perds').join(`Il pouvait jouer ${X} : tu perds`).split('Après '+X+',').join(`S'il joue ${X},`).split('après '+X).join('possible avec '+X)};
function cause(f,san,rep,ap,mieux,o={}){const R0=(k,t,s)=>({k,t,s}),g0=new Chess(f),g=new Chess(f),m=g.move(san);if(!m||g.game_over())return R0('','');const c=m.color,e=c=='w'?'b':'w',r=rep?new Chess(g.fen()).move({from:rep.from,to:rep.to,promotion:rep.promotion||'q'}):null,R=r?` après <b>${fr(r.san)}</b>`:'',tot=ALL.filter(s=>g.get(s)).length,ply=(+f.split(' ')[5]-1)*2+(c=='b'?1:0),at=s=>PM[g.get(s).type]+' en '+s;
 /* 1. le mat */
 if(ap>=29000){const n=Math.ceil((3e4-ap)/2);const mt=r&&(h=>{h.move(r.san);return h.in_checkmate()})(new Chess(g.fen()));return R0('mat',mt?`L'autre te mate tout de suite avec <b>${fr(r.san)}</b>.`:`L'autre peut te mater en ${Math.max(2,n)} coups${r?`, en commençant par <b>${fr(r.san)}</b>`:''}.`)}
 /* 1 bis. finale de pions : le roi sort du carre d'un pion passe */
 const ca=csCarre(f,m,mieux);if(ca)return R0('carre',ca);
 let evite='',troc=false;if(r){/* 2. la fourchette : deux pieces de plus grande valeur, ou sans defense, attaquees par une piece qu'on ne reprend pas. La capture compte aussi */
  const h=new Chess(g.fen());h.move(r.san);const sur=!h.moves({verbose:true}).some(x=>x.to==r.to&&x.captured),T=hits(h,r.to).filter(s=>{const p=h.get(s);return p&&p.color==c&&p.type!='p'&&(p.type=='k'||PVV[p.type]>PVV[r.promotion||r.piece]||!by(h,s,c).length)});
  /* la suite du moteur ne prend aucune des deux : ce n'est pas la vraie raison */
  const gain=!o.pv||o.pv.length<5||(z=>o.pv.slice(0,7).some((x,i)=>{const v=z.move(x);return v&&i&&v.color==e&&v.captured&&T.includes(v.to)&&!(y=>y&&y.captured&&y.to==v.to&&PVV[y.captured]>=PVV[v.captured])(o.pv[i+1]&&new Chess(z.fen()).move(o.pv[i+1]))}))(new Chess(g.fen()));
  if(sur&&T.length>1&&ap>=80&&gain){const N=T.sort((a,b)=>PVV[h.get(b).type]-PVV[h.get(a).type]).slice(0,2).map(s=>PM[h.get(s).type]);return R0('fourchette',`Fourchette${R} : ${PN[r.piece]} attaque ${N[0]} et ${N[1]} en même temps, et tu ne peux pas sauver les deux.`)}
  /* il reprend ce que je viens d'echanger, a egalite : la faute est ailleurs */
  troc=r.captured&&m.captured&&r.to==m.to&&PVV[m.captured]>=PVV[r.captured];
  /* 3. une piece ou un pion en prise */
  const val=L=>L.reduce((a,x)=>a+PVV[x],0),pe=perdu(f,san,r),lg=o.pv&&o.pv.length>2,vrai=pe&&lg?csPerte(g0,[san,...o.pv],c,1,10):null;
  /* la suite du moteur rend une partie de ce qui est pris sur cette case : on annonce le vrai compte, ou rien */
  const juste=!pe||!lg||o.l===undefined||o.l>=80*(val(pe.p)-val(pe.c))||vrai&&val(pe.p)-val(pe.c)+vrai.b<1.5;if(pe&&!juste)evite=r.to;if(pe&&!juste&&vrai&&vrai.b<=-1)return R0('perte',`Après <b>${fr(r.san)}</b>, t${csPer(vrai).slice(1)}`);
  if(r.promotion&&!sur&&r.captured&&r.captured!='p')return R0('perte',`Après <b>${fr(r.san)}</b>, tu perds ${PM[r.captured]} contre un pion.`);
  if(r.promotion&&sur&&ap>=80)return R0('perte',`Après <b>${fr(r.san)}</b>, ${r.captured&&r.captured!='p'?`tu perds ${PM[r.captured]}, et `:''}son pion devient ${PUNE[r.promotion]}.`);
  /* le bon coup perdait la meme piece : elle etait deja perdue, la faute n'est pas la */
  if(pe&&mieux&&!m.captured&&r.captured&&r.captured!='p'&&o.pv0&&o.pv0[1]==r.san&&(w=>{const y=w.move(mieux);if(!y||y.captured)return false;const z=w.move(r.san);return z&&z.captured==r.captured&&z.to==r.to})(new Chess(f)))return R0('calme',`${csCap(PM[r.captured])} en ${r.to} était déjà ${csQui(r.captured)?'perdue':'perdu'}. Mais avec <b>${fr(mieux)}</b>, tu perdais moins.`);
  if(pe&&juste)return R0('prise',`<b>${fr(r.san)}</b>, et t${perduTxt(pe).slice(1)}`,r.to);
  const gq=ap>=80?csPiege(h,c):null,/* sa reponse doit y etre pour quelque chose : une piece deja attaquee avant n'est pas la faute de mon coup */vu=s=>by(h,s,e).length>by(g,s,e).length,gr=gq&&(gq.p?vu(gq.p):gq.d.some(vu))?gq:null,ha=s=>PM[h.get(s).type]+' en '+s;if(gr&&gr.p)return R0('piege',`<b>${fr(r.san)}</b> piège ${PM[h.get(gr.p).type]} : ${csQui(h.get(gr.p).type)?'elle':'il'} n'a plus aucune case sûre.`,gr.p);
  if(gr)return R0('double',`Après <b>${fr(r.san)}</b>, ${ha(gr.d[0])} et ${ha(gr.d[1])} sont attaqué${csQui(h.get(gr.d[0]).type)&&csQui(h.get(gr.d[1]).type)?'e':''}s : tu ne peux pas sauver les deux.`,gr.d[0]);
  if(o.grave){/* le compte part de mon coup : ce que je viens de prendre est a moi */const x=csPerte(g0,[san,...(o.pv||[])],c,2,10),kr=ALL.find(s=>{const p=g.get(s);return p&&p.type=='k'&&p.color==c}),y1=c=='w'?'1':'8',ab=['f1','g1','h1','a1','b1','c1'].includes(kr[0]+(kr[1]==y1?1:0)),cl=s=>s.charCodeAt(0);
   /* un pion pousse devant le roi roque, et aucune piece perdue : c'est la vraie raison */
   if(m.piece=='p'&&!m.captured&&!(r.captured&&r.captured!='p')&&ab&&kr[1]==y1&&m.from[1]==(c=='w'?'2':'7')&&Math.abs(cl(m.from)-cl(kr))<2&&(!x||x.p.every(k=>k=='p'))&&tot>14&&ALL.some(s=>{const p=g.get(s);return p&&p.type=='q'&&p.color==e}))return R0('roi',`Ce pion protégeait ton roi, qui est maintenant exposé.${x?` Après <b>${fr(r.san)}</b>, t${csPer(x).slice(1)}`:''}`);
   if(x)return R0('perte',`Après <b>${fr(r.san)}</b>, t${csPer(x).slice(1)}`);
   /* rien de perdu : une occasion manquee */
   const mp=mieux&&m.captured&&new Chess(f).move(mieux);if(mp&&mp.captured&&mp.to==m.to)return R0('rate',`Bonne prise, mais avec la mauvaise pièce : <b>${fr(mieux)}</b> était plus sûr.`);
   if(mieux){const y=csPerte(g0,o.pv0,e);if(y)return R0('rate',`Tu pouvais gagner ${csDes(y.p)}${y.c.length?` contre ${csDes(y.c)}`:''} avec <b>${fr(mieux)}</b>.`)}
   const M=csMenace(h,e,r),AP=`Après <b>${fr(r.san)}</b>, `+(r.captured&&!m.captured&&echange(new Chess(g.fen()),r.to)[0]>=1?`tu perds ${PUNE[r.captured]}, et `:'');if(M)return R0('menace',M.m?`${AP}l'autre menace de te mater avec <b>${fr(M.m.san)}</b>.`:M.n?`${AP}${ha(M.n[0])} est attaqué${csQui(h.get(M.n[0]).type)?'e':''} par ${M.n[1]} pièces et protégé${csQui(h.get(M.n[0]).type)?'e':''} par ${M.n[2]} seulement.`:M.s.length>1?`${AP}${ha(M.s[0])} et ${ha(M.s[1])} sont attaqué${csQui(h.get(M.s[0]).type)&&csQui(h.get(M.s[1]).type)?'e':''}s en même temps.`:`${AP}${ha(M.s[0])} est menacé${csQui(h.get(M.s[0]).type)?'e':''}.`,M.s?M.s[0]:M.n?M.n[0]:undefined)}
  if(r.captured&&juste){const[v]=echange(new Chess(g.fen()),r.to),don=m.captured?PVV[m.captured]:0;if(v-don>=1){const d=by(g,r.to,c).length;if(/e/.test(r.flags))return R0('prise',`L'autre prend ton pion en passant, avec <b>${fr(r.san)}</b>.`,m.to);return R0('prise',`${csCap(PM[r.captured])} en ${r.to} ${d?"n'est pas assez protégé"+(csQui(r.captured)?'e':''):"n'est pas protégé"+(csQui(r.captured)?'e':'')} : l'autre ${csQui(r.captured)?'la':'le'} prend avec <b>${fr(r.san)}</b>.`,r.to)}}}
 const K=ALL.find(s=>{const p=g.get(s);return p&&p.type=='k'&&p.color==c}),droits=x=>(x.split(' ')[2].match(c=='w'?/[KQ]/g:/[kq]/g)||[]).length,D0=droits(f),D1=droits(g.fen()),echec=g0.in_check(),L=[];
 /* 4. les pieces que ce coup enferme : elles avaient des coups, elles n'en ont plus */
 const enf=[],gen=[];if(!echec&&!g.in_check()&&tot>12)for(const s of ALL){const p=g.get(s);if(!p||p.color!=c||!/[brq]/.test(p.type)||s==m.to||m.flags.match(/[kq]/))continue;const a=csMob(g0,s,c),b=csMob(g,s,c);if(a&&!b)enf.push(s);else if(m.piece=='k'&&b<a&&PVV[p.type]>1&&hits(g0,s).includes(m.to))gen.push(s)}
 if(m.piece=='k'&&D0&&!/[kq]/.test(m.flags)&&tot>16){const q=enf.map(s=>PM[g.get(s).type]),z=gen.map(s=>PM[g.get(s).type]);if(q.length)L.push(`enferme ${csListe(q)}`);if(z.length)L.push(`gêne ${csListe(z)}`);const ro=`tu ne peux plus roquer`;return R0('roque',echec?`Ton roi a bougé : ${ro}.`:L.length?`Ton roi ${L.join(', ')}, et ${ro}.`:`Ton roi a bougé, et ${ro}.`)}
 if(D0&&!D1&&m.piece=='r'&&tot>16)return R0('roque','Ta tour a bougé : tu ne peux plus roquer.');
 /* un coup cher : enfermer une piece n'est pas la raison, la punition est ailleurs */if(enf.length&&ply<40&&!(o.grave&&o.l>=150))return R0('enferme',`${csCap(PM[m.promotion||m.piece])} en ${m.to} enferme ${csListe(enf.map(s=>PM[g.get(s).type]))}.`);
 /* attaquee et sans defense : on ne le dit que si la suite du moteur la prend vraiment. Sinon, la faute est ailleurs */
 const pvPrend=s=>{if(s==evite||troc&&s==m.to)return false;if(!o.pv||!o.pv.length)return!r||r.to==s||(x=>{x.move(r.san);return hits(x,r.to).includes(s)})(new Chess(g.fen()));const h=new Chess(g.fen());for(const x of o.pv.slice(0,5)){const v=h.move(x);if(!v)return false;if(v.color==e&&v.captured&&v.to==s)return true;if(v.color==c&&v.from==s)return false}return false};
 const nu=ALL.filter(s=>{const p=g.get(s);return p&&p.color==c&&p.type!='k'&&!by(g,s,c).length&&g.moves({verbose:true}).some(x=>x.to==s&&x.captured)}).sort((a,b)=>PVV[g.get(b).type]-PVV[g.get(a).type]).find(pvPrend);if(nu)return R0('prise',`${csCap(at(nu))} est attaqué${csQui(g.get(nu).type)?'e':''}, et rien ne ${csQui(g.get(nu).type)?'la':'le'} défend.`,nu);
 /* 4 bis. son echange force ton roi a reprendre, ou la suite coute un pion */
 if(o.grave&&r){const h=new Chess(g.fen());h.move(r.san);const w=h.moves({verbose:true}).filter(x=>x.to==r.to&&x.captured);if(D1&&tot>16&&w.length&&w.every(x=>x.piece=='k'))return R0('roque',`Après <b>${fr(r.san)}</b>, ton roi doit reprendre : tu ne peux plus roquer.`);
  if((troc||!(r.captured&&!w.length))&&csPerte(g0,[san,...(o.pv||[])],c,1,10))return R0('perte',`Après <b>${fr(r.san)}</b>, tu perds un pion.`)}
 /* 5. le roi expose : un pion devant lui a bouge */
 const fil=s=>s.charCodeAt(0),dev=m.piece=='p'&&Math.abs(fil(m.from)-fil(K))<2&&(c=='w'?m.from[1]>K[1]:m.from[1]<K[1])&&Math.abs(m.from[1]-K[1])<=2,dq=ALL.some(s=>{const p=g.get(s);return p&&p.type=='q'&&p.color==e});/* pour une vraie erreur, seulement si sa reponse vise le roi */
 const vise=!o.grave||!r||(h=>{h.move(r.san);return h.in_check()||hits(h,r.to).some(s=>Math.abs(fil(s)-fil(K))<2&&Math.abs(s[1]-K[1])<2)||/^[gh]1|^[gh]8|^[abc]1|^[abc]8/.test(K)&&!r.captured&&Math.abs(fil(r.to)-fil(K))<2})(new Chess(g.fen()));if(dev&&vise&&dq&&tot>14&&(K[1]==(c=='w'?1:8)||K[1]==(c=='w'?2:7))&&(!/^[de]/.test(K)||/^f/.test(m.from)))return R0('roi',`Ce pion protégeait ton roi, qui est maintenant plus exposé.`);
 /* 6. la bonne prise, mais pas avec la bonne piece */
 if(mieux&&m.captured){const y=new Chess(f).move(mieux);if(y&&y.captured&&y.to==m.to&&y.san!=san)return R0('rate',`Bonne prise, mais avec la mauvaise pièce : <b>${fr(mieux)}</b> était plus sûr.`)}
 /* le coup rate : il prenait quelque chose pour rien */
 if(mieux){const x=new Chess(f).move(mieux);if(x&&x.captured&&x.san!=san&&!(m.captured&&x.to==m.to)){const h=new Chess(f);h.move(x.san);const[v]=echange(h,x.to),w=PVV[x.captured]-v;if(w>=1&&!(o.l>=300&&w*100<o.l*.4))return R0('rate',`Tu pouvais prendre ${PN[x.captured]} en ${x.to}${w>=PVV[x.captured]?', sans rien perdre':''}.`)}}
 /* 7. le developpement : la meme piece rejoue, ou la dame sort, alors que les autres attendent */
 if(ply<24&&!o.grave){const dort=(g,k)=>(k=='w'?['b1','g1','c1','f1']:['b8','g8','c8','f8']).filter(s=>{const p=g.get(s);return p&&p.color==k&&/[nb]/.test(p.type)}).length,a=dort(g,c),b=dort(g,e),cha=m.from[1]!=(c=='w'?'1':'8');if(a>=2&&a>b&&(m.piece=='q'||cha&&/[nb]/.test(m.piece)||m.piece=='p'&&!/[c-f]/.test(m.to[0])))return R0('dev',`${m.piece=='p'?'Ce pion':csCap(PM[m.piece])} joue, mais ${a} de tes cavaliers et fous n'ont pas encore bougé.`)}
 /* 8. sinon, la reponse adverse, puis ce que faisait le bon coup. Et si rien ne se perd tout de suite, on le dit */
 if(r){const net=(f,m,moi,re)=>expl(f,m,moi).split(/(?<=[.!])\s/).find(x=>re.test(x)&&!(troc&&!moi&&/Il prend/.test(x))&&!/valeur égale|Attention|était attaqué|il faut répondre|^C'est échec/.test(x)),h=new Chess(g.fen());h.move(r.san);const R1=`<b>${fr(r.san)}</b>`;
  /* un pion qui file a dame dans la suite */
  if(o.grave&&o.pv){const q=new Chess(g.fen());let p7='';for(const u of o.pv.slice(0,12)){const y=q.move(u);if(!y)break;if(y.captured&&y.to==p7)p7='';if(y.color==e&&y.piece=='p'&&y.to[1]==(e=='w'?'7':'2'))p7=y.to;if(y.color==e&&y.promotion)return R0('perte',`Après ${R1}, son pion file jusqu'au bout et devient ${PUNE[y.promotion]}.`)}if(p7&&r.piece=='p')return R0('perte',`Après ${R1}, son pion avance jusqu'en ${p7}, à une case de devenir une dame.`)}
  /* la perte arrive plus loin dans la suite du moteur */
  if(o.grave&&o.pv){const z=csPerte(g0,[san,...o.pv],c,1,18);if(z)return R0('perte',`Après ${R1}, tu perds ${csPer(z).slice(9,-1)} quelques coups plus tard.`);const y=mieux&&o.pv0&&csPerte(g0,o.pv0,e,1,18);if(y&&!(m.captured&&new Chess(f).move(mieux)?.to==m.to))return R0('rate',`Avec <b>${fr(mieux)}</b>, tu pouvais gagner ${csDes(y.p)}${y.c.length?` contre ${csDes(y.c)}`:''} quelques coups plus tard.`)}
  if(h.in_check()&&!m.flags.match(/[kq]/)){const M=h.moves({verbose:true});if(M.length&&M.every(x=>x.piece=='k')&&ap>=80)return R0('echec',`Après ${R1}, ton roi est en échec et doit bouger.`)}
  const t=net(g.fen(),r,false,/fourchette|attaque|se transforme|Il prend/);/* une piece que je peux prendre pour rien n'attaque personne */const gratuit=!r.captured&&echange(new Chess(h.fen()),r.to)[0]>0;if(t&&!gratuit&&(!o.grave||/Il prend/.test(t)))return R0('rep',`L'autre peut répondre ${R1}. ${t}`);
  if(mieux){const w=new Chess(f).move(mieux),u=w&&!(w.captured=='p'&&o.l>=300)&&net(f,w,true,/fourchette|attaque|prends/);if(u)return R0('rate',`Tu passes à côté de <b>${fr(w.san)}</b>. ${u}`)}
  /* ce que le bon coup preparait : une fourchette avec echec, impossible avant lui. Se lit sur l'echiquier */
  if(mieux&&o.grave&&o.l>=150){const w=new Chess(f),y=w.move(mieux),fk=z=>{if(!z)return null;for(const m of z.moves({verbose:true})){const d=new Chess(z.fen());d.move(m);if(!d.in_check()||echange(d,m.to)[0]>=1)continue;const q=hits(d,m.to).find(s=>{const p=d.get(s);return p&&p.color==e&&p.type!='k'&&PVV[p.type]>PVV[m.piece]});if(q)return[m,d.get(q).type]}return null},k=y&&!w.in_check()&&!fk(new Chess(f))?fk(csTour(w,c)):null;if(k)return R0('rate',`Tu passes à côté de <b>${fr(y.san)}</b>, qui préparait <b>${fr(k[0].san)}</b> : son roi et ${k[1]=='q'?'sa dame':k[1]=='r'?'sa tour':'une autre pièce'} attaqués en même temps.`)}
  if(t&&!gratuit)return R0('rep',`L'autre peut répondre ${R1}. ${t}`);const av=o.l===undefined?null:o.l-ap,seuls=!/[nbrq]/i.test(f.split(' ')[0]);
  /* un pion qui file a dame, et que rien n'arrete : c'est la raison */
  if(o.pv&&(z=>{const L=o.pv.slice(0,10);for(let i=0;i<L.length;i++){const v=z.move(L[i]);if(!v)return 0;if(v.promotion)return v.color==e&&!z.moves({verbose:true}).some(y=>y.to==v.to&&y.captured)}return 0})(new Chess(g.fen())))return R0('perte',`Après ${R1}, son pion avance jusqu'au bout et devient une dame.`);
  if(-ap>=450)return R0('calme','Tu gardes un gros avantage, mais il y avait encore mieux.');
  return R0('calme',`Après ${R1}, ${o.grave&&av!==null&&av>=150&&-ap<60?'ton avantage disparaît':o.grave&&av!==null&&av>-150&&ap>=250?"c'est lui qui prend l'avantage":`ta position devient ${o.grave?'nettement ':''}moins bonne`}.${seuls&&m.piece=='k'?' En finale de pions, un seul pas du roi peut tout changer.':''}`)}return R0('','')}
/*FINC*/
