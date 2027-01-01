# tour 10 : les defauts trouves par les quatre profils. Passe apres tour9.py
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)

# ---- 1. ce que je viens de laisser passer : un mat force, ou une piece a prendre. Dit avant ce que l'autre peut punir
r("const consequence=(...a)=>cause(...a).t;","""/* la piece que le bon coup prenait, et que le mien laisse. Rend {x : le bon coup, w : ce qu'il gagne, d : ce qu'il rend}, ou null */
const csRatee=(f,san,mieux,pv0)=>{if(!mieux)return null;const g=new Chess(f),x=g.move(mieux),m=new Chess(f).move(san);if(!x||!m||x.promotion||!/[nbrq]/.test(x.captured||'')||m.captured&&(m.to==x.to||PVV[m.captured]>=PVV[x.captured]))return null;const[v,d]=echange(g,x.to),w=PVV[x.captured]-v;if(w<2)return null;const t=pv0&&pv0.length>3?pnBilan(f,pv0,x.color).b:w;return t<.5?null:{x,w,d,t}},
/* ce que mon coup perd au bout du compte, en points */
csPaye=(f,san,pv,rep,c)=>pv&&pv.length>1?-pnBilan(f,[san,...pv],c).b:(x=>x?x.v:0)(rep?perdu(f,san,rep):null);
const consequence=(...a)=>cause(...a).t;""")
r(" /* 1 bis. finale de pions : le roi sort du carre d'un pion passe */",""" /* 1 ter. j'avais un mat force */
 if(mieux&&o.s0>=29e3&&-ap<28e3){const n=Math.ceil((30001-o.s0)/2);if(n>1&&n<8)return{...R0('rate',`Tu avais un mat en ${n} coups, en commençant par <b>${fr(mieux)}</b>.${-ap>=450?' Tu gagnes toujours, mais la partie va durer plus longtemps.':''}`),g:1,mat:n}}
 /* 1 quater. une piece etait a prendre. On le dit si ca pese au moins autant que ce que mon coup perd */
 {const q=(o.l===undefined||o.l>=80)&&csRatee(f,san,mieux,o.pv0);if(q){const p=csPaye(f,san,o.pv,r,c),me=r&&r.from==q.x.to;if(q.t+p>=1.5&&p<=q.w+(me?3:0))return{...R0('rate',`Tu pouvais prendre ${{n:'son cavalier',b:'son fou',r:'sa tour',q:'sa dame'}[q.x.captured]} en ${q.x.to} avec <b>${fr(mieux)}</b>${q.d.length?` contre ${csDes(q.d)}`:', sans rien perdre'}.`),g:1}}}
 /* 1 bis. finale de pions : le roi sort du carre d'un pion passe */""")
r("return R0('rate',`Tu pouvais le mater tout de suite, avec <b>${fr(mieux)}</b>.`)","return{...R0('rate',`Tu pouvais le mater tout de suite, avec <b>${fr(mieux)}</b>.`),g:1,mat:1}")
# la prise d'un pion etait surtout une fourchette
r("if(w>=1&&!(o.l>=300&&w*100<o.l*.4))return R0('rate',","const k4=csFour(f,mieux,o.pv0);if(k4)return R0('rate',`Tu passes à côté d'une fourchette. Avec <b>${fr(mieux)}</b>, ${k4}.`);if(w>=1&&!(o.l>=300&&w*100<o.l*.4))return R0('rate',")
# une fourchette ratee se dit aussi dans le mode « gaffes seulement »
r("FQ=()=>{const y=csPerte(g0,o.pv0,e);return R0('rate',","FQ=()=>{const y=csPerte(g0,o.pv0,e);return{...R0('rate',")
r("`Tu passes à côté d'une fourchette. Avec <b>${fr(mieux)}</b>, ${fq}.`)};if(pe&&juste&&fq)","`Tu passes à côté d'une fourchette. Avec <b>${fr(mieux)}</b>, ${fq}.`),g:1}};if(pe&&juste&&fq)")

# ---- 2. en partie : la note d'avant suit, et ces occasions comptent
# un petit mat rate, alors qu'on gagne toujours : une remarque, pas le silence. Deja perdu, une piece a reprendre se dit aussi
r("const loss=coPerte(c0.s,-ck.s),me0=","const bo0=new Chess(f0).move({...c0.m,promotion:c0.m.promotion||'q'}).san,loss=Math.max(coPerte(c0.s,-ck.s),c0.s>=29994&&-ck.s<28e3||c0.s<=-700&&c0.s+ck.s>=150&&ck.s<28e3&&csRatee(f0,ls.san,bo0,c0.pv)?90:0),me0=")
r("const tais=G.sf||cchG()&&!(warn&&pe)&&","const tais=G.sf||cchG()&&!(warn&&(pe||!me0&&cause(f0,ls.san,ck.m,ck.s,bo0,{grave:bad,pv:ck.pv,pv0:c0.pv,l:loss,s0:c0.s}).g))&&")
r("{grave:bad,pv:ck.pv,pv0:c0.pv,l:loss}):null,cs=","{grave:bad,pv:ck.pv,pv0:c0.pv,l:loss,s0:c0.s}):null,cs=")
# sa reponse n'est pas celle prevue : l'occasion ratee reste ratee
r("k:cz.k,s:cz.s,t:cz.t}:null;","k:cz.k,s:cz.s,t:cz.t,g:cz.g}:null;")
r("if(czR&&czR.x&&czR.x.san!=ls.san){","if(czR&&!czR.g&&czR.x&&czR.x.san!=ls.san){")
# ratee sans rien couter de grave : elle va quand meme dans mes erreurs
r("}if(warn){const y=new Chess(f0).move({...c0.m,promotion:c0.m.promotion||'q'});cn=","}if(warn&&!bad&&cz&&cz.g&&!me0&&!G.rp)addErr({f:f0,y:ls.san,b:bo0,x:new Chess(f).move({...ck.m,promotion:ck.m.promotion||'q'}).san,o:'Contre '+b.n,c:'Occasion manquée'});if(warn){const y=new Chess(f0).move({...c0.m,promotion:c0.m.promotion||'q'});cn=")
# parties importees : une piece a prendre, c'est une occasion, pas une menace
r("c:kind(c.fen(),x.san,c.history({verbose:true}).pop())","c:csManque(f,y,bs.san,x.san,A2.s+B2.s)||kind(c.fen(),x.san,c.history({verbose:true}).pop())")
r("c:kind(c2.fen(),b.m.san,v)","c:csManque(d.f,d.y,a.m.san,b.m.san,a.s+b.s)||kind(c2.fen(),b.m.san,v)")
r("const kind=(f,r,d)=>","const csManque=(f,y,b,x,l)=>{const g=new Chess(f);g.move(y);const v=g.move(x);return v&&cause(f,y,v,l,b,{grave:1,l}).g?'Occasion manquée':''};\nconst kind=(f,r,d)=>")
# bilan et relecture
r("b.b,{grave:1,l:bas.l," if "b.b,{grave:1,l:bas.l," in h else "bas.b,{grave:1,l:bas.l,","bas.b,{grave:1,l:bas.l,s0:v*bas.s,")
r("x.b,{grave:1,l:(x.s-y.s)*v,","x.b,{grave:1,l:(x.s-y.s)*v,s0:x.s*v,")
r("x.b,{grave:p>=170,","x.b,{grave:p>=170,s0:x.s*(x.c=='w'?1:-1),")
# la regle a retenir
r(" if(z.k=='rate')return'Avant chaque coup,"," if(z.mat)return'Quand son roi est exposé, cherche d\\'abord tous tes échecs.';if(z.g&&/^Tu pouvais prendre/.test(z.t))return'Avant chaque coup, regarde ce que tu peux prendre, surtout la pièce qui vient de bouger.';if(z.k=='rate')return'Avant chaque coup,")
# la suite mene au mat, mais la note ne le dit pas encore : on relit
r("let a=await coPrep(f);if(!a)return null;","let a=await coPrep(f);if(!a)return null;if(a.s>600&&a.s<28e3&&/#$/.test(a.pv[a.pv.length-1]||'')&&a.pv.length%2){const z=await sfPv(f,1200,null,15).catch(()=>null);if(z&&z.s>=a.s)a=z}")
# entre l'erreur et la gaffe aussi, une derniere lecture avant de reprocher
r("if(d2>=(pr?40:90)&&d2<250){","if(d2>=(pr?40:90)&&d2<420){")
# deja perdu, et une piece de plus donnee : la relecture garde l'ecart
r("if(y.s>=x.s)a={...a,s:y.s,m,pv:y.pv};else","if(a.s<=-700&&x.s-y.s>=150)a=x;else if(y.s>=x.s)a={...a,s:y.s,m,pv:y.pv};else")
# un mat reste un mat : la relecture a temps egal ne doit pas le remplacer par une note
r("if(d>=60&&d<400&&a.s>-700){","if(d>=60&&d<(m.captured?800:400)&&a.s>(m.captured?-1e3:-700)&&a.s<28e3){/* une prise se relit toujours : l'echange change tout */")
# un mat rate, et une premiere lecture trop courte croit l'avantage perdu : on relit plus longtemps
r("}/* une occasion manquee : la suite du bon coup","}if(b!=a&&a.s>=28e3&&b.s<700){const y=await sfPv(f,2000,m,17);if(y.s>b.s)b=y;if(b.s>-300&&b.s<700&&b.pv.length){const g=new Chess(f);for(const s of b.pv)if(!g.move(s))break;if(!g.game_over()){const z=await sfPv(g.fen(),500,undefined,12),v=g.turn()==m.color?z.s:-z.s;if(v>b.s)b={...b,s:v}}}}/* une occasion manquee : la suite du bon coup")

# ---- 3. « Menaces adverses » : si je donne ma dame, c'est ca qu'on dit
r("if(r){t=`La menace est toujours là : <b>${fr(r.san)}</b>`;a=r}","const[q,qn]=csGagne(new Chess(c.fen())),qv=qn-(v.captured?PVV[v.captured]:0);if(q&&qv>=2&&!(r&&q.san==r.san)&&(!r||qv>PVV[r.captured||'p'])){t=`Il peut jouer <b>${fr(q.san)}</b>, et tu perds ${PM[q.captured]}${v.captured&&/[nbrq]/.test(v.captured)?` contre ${PUNE[v.captured]}`:''}.${r?' Et sa menace est toujours là.':''}`;a=q}else if(r){t=`La menace est toujours là : <b>${fr(r.san)}</b>`;a=r}")
r("t=`Cette menace est parée, mais ${R&&R.t?`ce coup en permet une autre. ${R.t}`:'il y a mieux.'}`","t=`Cette menace est parée, mais ${R&&/tu perds|te mater|le mat |échec et mat|menace de/i.test(R.t)?`ce coup en permet une autre. ${R.t}`:`il y avait mieux.${R&&R.t?' '+R.t:''}`}`")
r("shell(Q?'Révision':'Menaces adverses',`Position ${MEN.indexOf(x)+1} sur ${MEN.length}`","shell(Q?'Révision':enSea()?(Object.values(TH).find(t=>t[0].startsWith('menaces-')&&t[0].slice(8).includes(x[7]))||[0,'Menaces adverses'])[1]:'Menaces adverses',enSea()?'Plan du jour':`Position ${MEN.indexOf(x)+1} sur ${MEN.length}`")

# ---- 4. le plan du jour : une erreur corrigee se repose, et mes progres se voient
r("return[...o,...L.filter(e=>!o.includes(e))].slice(0,3)}","return[...o,...L.filter(e=>!o.includes(e)&&(d(e)<=Date.now()+DAY/2||d(e)>8e15))].slice(0,3)}")
r("va=(e,c)=>!e.dm&&(d(e)<=Date.now()+DAY||","va=(e,c)=>!e.dm&&(d(e)<=Date.now()+DAY/2||")
r("/* toutes mes faiblesses,","""/* les erreurs de ce genre deja corrigees du premier coup dans mes revisions */
pjCorr=c=>ERR().filter(e=>!e.dm&&((SR()['e:'+e.i]||{}).b||0)>0&&pjMotif(e.f,e.b)==c).length,
/* toutes mes faiblesses,""")
r("if(n[k]>1&&n[k]/t>=.34)o.push({c:k,v:n[k]*n[k]/t,p:`Dans tes parties : ${n[k]} ratée${s(n[k])} sur ${t} occasion${s(t)}.`})","const q=Math.min(n[k],pjCorr(k)),z=n[k]-q;if(n[k]>1&&n[k]/t>=.34)o.push({c:k,v:(z+q*.25)*n[k]/t,p:`Dans tes parties : ${n[k]} ratée${s(n[k])} sur ${t} occasion${s(t)}.${q?` ${q==n[k]?'Toutes corrigées':`${q} corrigée${s(q)}`} depuis.`:''}`})")
r("for(const c of GOI)if(O[c]&&O[c].n>=4&&O[c].r<=.65){const T=","for(const c of GOI)if(O[c]&&O[c].n>=4&&(O[c].r<=.65||o.some(x=>x.c==c))){const T=")
r("if(e){e.v+=(T.length-b)/2;","if(e){e.v=e.v*(1-.5*b/T.length)+(T.length-b)/2;")

# tout corrige, et les problemes du genre reussis : ce n'est plus un point faible
r("if(e){e.v=e.v*(1-.5*b/T.length)+(T.length-b)/2;","if(e&&/Toutes corrigées/.test(e.p)&&b/T.length>=.8){o.splice(o.indexOf(e),1);continue}if(e){e.v=e.v*(1-.5*b/T.length)+(T.length-b)/2;")
r("return EL()>1200?{c:'avantage',p:'Je ne connais pas encore ton point faible. On commence par gagner des pièces.'}:{c:'prise',p:'Je ne connais pas encore ton point faible. On commence par les pièces sans défense.'}","const su=ERR().some(e=>!e.dm)||GL().length>9?'Pas de point faible net en ce moment.':'Je ne connais pas encore ton point faible.';return EL()>1200?{c:'avantage',p:su+' On commence par gagner des pièces.'}:{c:'prise',p:su+' On commence par les pièces sans défense.'}")

# ---- 5. un probleme rate puis quitte compte aussi
r("/* un resultat compte partout pareil","""/* rate, puis quitte sans finir : l'erreur est gardee pour le plan et les revisions */
const pbLache=()=>{const q=A.pbr;A.pbr=null;if(!q)return;glNote(q.c,'e',q.k);if(q.c!='pion')srKo('p:'+q.k);save()};
/* un resultat compte partout pareil""")
r("function pbCompte(p,r,mode){const ok=r.ok;","function pbCompte(p,r,mode){A.pbr=null;const ok=r.ok;")
r("fin=()=>{done=true;jp(true);","fin=()=>{A.pbr=null;done=true;jp(true);")
r("  miss=1;if(Q){jp(false);","  miss=1;if(!Q)A.pbr={k:p.k,c:p.c};if(Q){jp(false);")
r("if(R.egal&&!Q&&!p.soft){miss=m0;","if(R.egal&&!Q&&!p.soft){miss=m0;if(!m0)A.pbr=null;")
r("function route(){","function route(){pbLache();")
r("pas:(n,m,h)=>{S.p={k:S.k,n,m,h};rawSave()}","pas:(n,m,h)=>{S.p={k:S.k,n,m,h};rawSave();if(!p.ouv&&!p.err)nsRt=m?{k:p.k,c:p.c}:null}")
r("if(!p.ouv&&!p.err)glNote(p.c,'p',p.k);journal('nonstop_probleme',{ok:false,passe:true})","if(nsRt&&nsRt.k==p.k){A.pbr=nsRt;rate(p,false);pbLache()}else if(!p.ouv&&!p.err)glNote(p.c,'p',p.k);nsRt=null;journal('nonstop_probleme',{ok:false,passe:true})")
r("function nsEcran(sens){","let nsRt=null;\nfunction nsEcran(sens){")

# ---- 6. rejouer une erreur d'une partie deja perdue : un coup qui vaut autant est accepte
r("const v=-a.s,s=b.s;if((o.ouv||o.jeu)&&donne","const v=-a.s,s=b.s;if(o.jeu&&s<=-700&&v>-28e3&&s-v<80)return true;if((o.ouv||o.jeu)&&donne")

# ---- 7. commencer une partie ne remplace plus l'autre sans le dire
r("/* le lien ouvre directement la partie */","""/* une partie est en cours : on demande avant de la remplacer */
function jeuGarde(id,va){const G=P.game,b=G&&bots().find(x=>x.id==G.b);if(!G||!b||G.rp||G.f0||G.vu||!Array.isArray(G.m)||G.m.length<2)return va();const q=bots().find(x=>x.id==id),n=(G.m.length>>1)+G.m.length%2;
 list('jouer',top_('Partie en cours',`Tu joues déjà contre ${esc(b.n)}, au coup ${n}.`,'','aP')+`<button class="act" data-go="partie">Reprendre contre ${esc(b.n)}</button><button class="act sec2" id="jgn" style="grid-column:1/-1;flex:1 1 100%;width:100%">${q&&q.id!=b.id?`Jouer contre ${esc(q.n)}`:'Recommencer à zéro'}</button><p class="foot">Ta partie contre ${esc(b.n)} sera arrêtée, sans compter comme une défaite.</p><button class="chg" id="jgr">Retour aux adversaires</button></div></header>`);$('#jgn').onclick=va;$('#jgr').onclick=()=>location.hash=='#jouer'?route():go('jouer')}
/* le lien ouvre directement la partie */""")
r("btQuitte(P.game);P.game={b:b.dataset.bot,me,m:f?f.vars[A.from.n].mv.map(x=>x[0]):[],...pdNeuf()};A.from=null;save();go('partie')}","const id=b.dataset.bot;jeuGarde(id,()=>{btQuitte(P.game);P.game={b:id,me,m:f?f.vars[A.from.n].mv.map(x=>x[0]):[],...pdNeuf()};A.from=null;save();go('partie')})}")

# ---- 8. le coffret ferme, le succes attend l'ecran suivant
r("bye=()=>{const vu=st>1;st=9;A.ul=0;e.remove();","bye=()=>{const vu=st>1;st=9;A.ul=0;A.cofT=T;e.remove();")
r("const occ=document.hidden||enNs()||","const occ=A.cofT===T||document.hidden||enNs()||")

# ---- 9. le devoir : un corrige, et un coup qui gagne aussi est accepte
r("pourquoiNon(g,w,sol(),{nul:pbNul(p),large:p.ouv?60:0})","pourquoiNon(g,w,sol(),{nul:pbNul(p),large:p.ouv?60:0,...(p.c=='dv'?{dv:1}:{})})")
r("const v=-a.s,s=b.s;if(o.jeu&&s<=-700","const v=-a.s,s=b.s;if(o.dv&&v>=400&&s<28e3)return true;if(o.jeu&&s<=-700")
r("let a=await lire(f1,450),b=sol&&a?await lire(f,350,sol):null;","let a=await lire(f1,o.dv?2000:450),b=sol&&a?await lire(f,o.dv?1500:350,sol):null;")
r("</ol><h2 class=\"sec\">Renvoie ton score</h2>","</ol>${dvCorr(L,E.r)}<h2 class=\"sec\">Renvoie ton score</h2>")
r("/* chez l'eleve */","""/* le corrige : chaque position ratee, le bon coup, et pourquoi */
const dvCorr=(L,R)=>{const X=L.map((p,i)=>[p,i]).filter(([p,i])=>p&&!R[i]);return X.length?`<h2 class="sec">Le corrigé</h2><div class="grid">${X.map(([p,i])=>{const m=mk(new Chess(p.start),p.mv[0][0]);return`<div class="it">${miniS(p.start.split(' ')[0],p.side=='b')}<h3>${i+1}. ${fr(m.san)}</h3><span class="st">${esc(p.k&&pbCourt(p)||expl(p.start,m,true).replace(/<[^>]*>/g,''))}</span></div>`}).join('')}</div>${X.some(([p])=>p.k)?`<p class="foot">${X.every(([p])=>p.k)?'Ces positions':'Les problèmes de l\\'appli'} reviendront dans tes révisions.</p>`:''}`:''};
/* chez l'eleve */""")
r("if(j>=N){const n=somme(E.r);","if(j>=N){if(!E.v){E.v=1;L.forEach((p,i)=>{if(p&&p.k&&!E.r[i]&&!SR()['p:'+p.k])srKo('p:'+p.k)});dvG('dve',id,E)}const n=somme(E.r);")

# ---- 10. un petit en-tete : la barre du haut cachait le titre (« Ton premier record ! »)
r("b.classList.toggle('dk',y>e-8)","b.classList.toggle('dk',y>Math.max(0,e-8))")

# ---- 11. petites phrases
r("${Object.keys(tt).length?`<div class=\"bars\">${CATS.filter(c=>tt[c[0]])","${Object.keys(tt).length?`<div class=\"bars\">${CATS.filter(c=>tt[c[0]]&&tt[c[0]][0])")
r('<h2 class="sec">Tes forces</h2>','<h2 class="sec">Tes résultats par thème</h2>')

open('studio/app.html','w').write(h)
