"""Retours de testeurs simules : la revanche d'un debutant passe devant le plan, le retour du telephone sort du plan, une promotion compte dans le bilan."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
# l'accueil d'un debutant : le prochain adversaire en gros, le plan en une ligne dessous
r("&&!(X?X.rep||X.s=='Reprendre':","&&!(X&&X.rv&&debutant())&&!(X?X.rep||X.s=='Reprendre':")
r(" const S=P.ns;if(S&&S.d==jJour()&&!S.z&&S.k&&(S.n||S.t>1))return{go:'nonstop'"," const S=P.ns;if(S&&S.d==jJour()&&!S.z&&S.k&&(S.n||S.t>1)&&!(debutant()&&rvO()))return{go:'nonstop'")
# le plan : une etape remplace la precedente dans l'historique, le retour ramene donc a l'ecran d'avant
r("if(location.hash=='#'+h)route();else go(h)}\nfunction seFait","if(location.hash!='#'+h)history.replaceState(null,'','#'+h);route()}\nfunction seFait")
r("A.seN=1;if(location.hash=='#seance')route();else go('seance')}","A.seN=1;if(location.hash!='#seance')history.replaceState(null,'','#seance');route()}")
# le bilan : le pion que je viens de transformer paie la piece perdue juste apres
r("don=av.captured?V[av.captured]:0,net=","don=(av.captured?V[av.captured]:0)+(av.promotion?V[av.promotion]-1:0),net=")
# l'idee en images : si on touche « Suivant » avant la fin d'une scene, ses coups ne sont pas sautes
r("function va(n){const av0=i;T++;susp=null;pause=false;i=n;pret=false;","function va(n){const av0=i,vu=pret;T++;susp=null;pause=false;i=n;pret=false;")
r("suit=n>av0&&L==fait&&s.m.startsWith(dit)","suit=vu&&n>av0&&L==fait&&s.m.startsWith(dit)")
# « ton coup tient » : jamais pour un coup qui baisse la note, meme dans une position deja perdue
r("qg=(me0||pr<50)&&!bad","qg=(me0||pr<50&&c0.s+ck.s<50)&&!bad")
# une piece reprise juste apres etait protegee, meme de derriere ; et l'echec que je donne, c'est lui qui y repond
r("const d=by(g0,v.to,e).length,L=PVV[v.captured]","const d=by(g0,v.to,e).length||g.moves({verbose:true}).some(x=>x.to==v.to&&x.captured),L=PVV[v.captured]")
r('''o.push("C'est échec : il faut répondre tout de suite.")''','''o.push(my?"C'est échec : il doit répondre tout de suite.":"C'est échec : il faut répondre tout de suite.")''')
# « tu as assez en échange » : la phrase du joueur, jamais celle de l'adversaire
r("q!='perd')o.splice(1,0,q=='sac'?","q!='perd')o.splice(1,0,q=='sac'&&my?")
r("q!='perd')o.splice(0,0,q=='sac'?","q!='perd')o.splice(0,0,q=='sac'&&my?")
# un echange a egalite n'est pas une piece laissee en prise
r("const kind=(f,r)=>{const g=new Chess(f),m=g.move(r);","const kind=(f,r,d)=>{const g=new Chess(f),m=g.move(r);")
r("return m.captured?'Pièce laissée en prise':'Menace non vue'}","return m.captured&&!(d&&d.captured&&d.to==m.to&&PVV[d.captured]>=PVV[m.captured])?'Pièce laissée en prise':'Menace non vue'}")
r("c:kind(f,z.san)","c:kind(f,z.san,ls)")
r("c:kind(c.fen(),x.san)","c:kind(c.fen(),x.san,c.history({verbose:true}).pop())")
# « tu ne peux plus le prendre » : seulement si aucune piece ne peut le prendre
r("&&!echange(H,r.to)[0])t=`${P} s'en va","&&!h.moves({verbose:true}).some(y=>y.to==r.to&&y.captured))t=`${P} s'en va")
# le film d'une erreur : un pion a une case de la dame, c'est cela qu'il faut voir
r("if(!x){const e=expl(f,m,moi,'sac');x=e&&!pqPareil","if(!x&&!moi&&m.piece=='p'&&!m.promotion&&/[27]/.test(m.to[1])&&(m.color=='w')==(m.to[1]=='7')&&!g.moves({verbose:true}).some(y=>y.to==m.to&&y.captured))x='Son pion est à une case de devenir une dame.';if(!x){const e=expl(f,m,moi,'sac');x=e&&!pqPareil")
# un duel express n'efface pas le prochain adversaire d'un debutant
r("mode:'express'});P.rv=0;","mode:'express'});if(!debutant())P.rv=0;")
# premiere partie : mon fou est attaque, mais je peux prendre mieux tout de suite
r("if(d&&L.includes('d'))return`Attention,","const[pm,pv]=d&&L.includes('d')?csGagne(g):[null,0];if(pm&&pv>=1&&pv>=prVal[D[d]]-csPrend(g,g.turn()=='w'?'b':'w')[0])return`Tu peux prendre ${PN[pm.captured]} en ${pm.to}, et tu y gagnes.`;if(d&&L.includes('d'))return`Attention,")
# le bilan : l'avantage date du premier coup adverse a partir duquel je l'ai garde, pas de sa plus grosse erreur
r("if(basA&&biTient(E,basA.i+1,v,100))return`L'erreur de ${nom} au coup ${biN(basA.i)} t'a","let k0=L;while(k0>0&&E[k0-1].s*v>=100)k0--;if(basA&&k0>0&&k0<L&&E[k0-1].c!=me&&biB(E[k0].s*v)-biB(E[k0-1].s*v)>=80&&biTient(E,basA.i+1,v,100))return`L'erreur de ${nom} au coup ${biN(k0-1)} t'a")
# le tournant d'une partie : ce qui change le plus les chances de gagner, pas une piece de plus dans une partie deja perdue
r("const l=Math.min(3e3,av)-Math.max(-3e3,ap);if(!r||l>r.l)r={...x,l,k,x:y.b}}","const l=Math.min(3e3,av)-Math.max(-3e3,ap),W=z=>1/(1+Math.exp(-z/270)),d=W(av)-W(ap);if(!r&&l>=120||r&&l>=120&&d>r.d)r={...x,l,k,x:y.b,d}}")
# le coffret s'ouvre sur un onglet, jamais sur un bilan ou une liste d'exercices
r("A.ult=0;const u=A.ul,l=lvOf(P.xp);","A.ult=0;if(!isMain())return;const u=A.ul,l=lvOf(P.xp);")
# « ton coup tient » : rien a feliciter dans une position deja perdue
r("pr<50&&c0.s+ck.s<50)","pr<65&&c0.s+ck.s<65&&ck.s<400)")
# sa reponse : une reprise se dit « il reprend », et la phrase suit le coup vraiment joue
r("cj.dit=cs.replace(/<[^>]*>/g,'')}","cj.dit=cs.replace(/<[^>]*>/g,'')}czR=cz&&cz.t?{x:new Chess(f).move({...ck.m,promotion:ck.m.promotion||'q'}),f0,san:ls.san,ap:ck.s,l:loss,k:cz.k,s:cz.s,t:cz.t}:null;")
r("const go2=()=>{const fb=g.fen();ls=g.move(mv);his=`<p class=\"say o\"><b>${fr(ls.san)}</b> ${expl(fb,ls,false)}</p>`+his0;","const go2=()=>{const fb=g.fen(),av=ls;ls=g.move(mv);let hx=expl(fb,ls,false);if(av&&av.captured&&av.to==ls.to&&ls.captured)hx=hx.replace(/^Il prend (.*?) en ([a-h][1-8])(?:, que rien ne protégeait| : c'est un échange à valeur égale)?\\./,'Il reprend $1 en $2.');his=`<p class=\"say o\"><b>${fr(ls.san)}</b> ${hx}</p>`+his0;if(czR&&czR.x&&czR.x.san!=ls.san){let n='';if(ls.captured){const z=cause(czR.f0,czR.san,ls,czR.ap,'',{grave:1,l:czR.l});if(/^(prise|menace|perte|piege|double|fourchette|mat)$/.test(z.k))n=z.t}n=n||csAutre(czR.t,fr(czR.x.san));cn=cn.split(czR.t).join(n);note=note.split(czR.t).join(n);if(cj)cj.dit=n.replace(/<[^>]*>/g,'')}czR=null;")
r("cj=null;let w0=expl(f0,ls,true);","cj=null;czR=null;let w0=expl(f0,ls,true);")
r("cj=null,film=0,over=''","cj=null,czR=null,film=0,over=''")
# « a valeur egale » : pas si reprendre me fait mater
r("const d=by(g0,v.to,e).length||","const mt=(R=>R.length&&R.every(y=>{const z=new Chess(g.fen());z.move(y);return z.moves({verbose:true}).some(k=>{const q=new Chess(z.fen());q.move(k);return q.in_checkmate()})}))(g.moves({verbose:true}).filter(y=>y.to==v.to&&y.captured)),d=by(g0,v.to,e).length||")
r("(!d?`, que rien ne protégeait.`:","(!d?`, que rien ne protégeait.`:mt?`. ${my?\"S'il reprend, tu peux le mater\":'Si tu reprends, il peut te mater'} au coup suivant.`:")
# le meme avis pour Kavi, le bilan et Mes parties : deja perdue, une petite difference ne compte pas ; encore gagnee largement, ce n'est pas une gaffe
r(",biN=k=>(k>>1)+1,",",biPer=(d,a,b)=>a<=-700&&d<170?0:b>=450&&b<28e3?Math.min(d,90):d,biN=k=>(k>>1)+1,")
r("matNote(Math.max(0,biB(E[k].s*v)-biB(E[k+1].s*v)),biMat(E,k))","matNote(biPer(Math.max(0,biB(E[k].s*v)-biB(E[k+1].s*v)),E[k].s*v,E[k+1].s*v),biMat(E,k))")
r("matNote(Math.max(0,rlB(E[k].s*v)-rlB(E[k+1].s*v)),biMat(E,k))","matNote(biPer(Math.max(0,rlB(E[k].s*v)-rlB(E[k+1].s*v)),E[k].s*v,E[k+1].s*v),biMat(E,k))")
# le coffret attend : jamais par-dessus un bilan ou une explication. Il s'ouvre au bouton, ou au retour sur une liste
r("buzz([20,30,40])}setTimeout(coffre,calme?500:760)}","buzz([20,30,40])}}")
r("if(rythme()||$('#play .fch')||","if(!$('#play').hidden||rythme()||$('#play .fch')||")
# une nulle apprend aussi quelque chose
r("fr,biPiece,r=='l'?biHab(E,bas):'')","fr,biPiece,r!='w'?biHab(E,bas):'')")
r("fr,biPiece,r=='l'?biHab(E,bascule(E,G.me)):'')","fr,biPiece,r!='w'?biHab(E,bascule(E,G.me)):'')")
# quinze coups tenus : « nulle » seulement si c'est sur, et un coup coupable seulement si la note tombe d'un coup
r("function verif(){busy=1;draw();const moi=g.turn()==me;rlAsk(g.fen(),1800).then(a=>{if(T==T1)finit((moi?a.s:-a.s)<-300?'q':'w')},()=>{if(T==T1)finit('w')})}","function verif(){busy=1;draw();pnTenu(J.f,g.fen(),me).then(r=>{if(T==T1)finit(r)},()=>{if(T==T1)finit('h')})}")
r("q:'Ta position est perdue : l\\'autre peut gagner maintenant.'","q:'Ta position est perdue : l\\'autre peut gagner maintenant.',h:'L\\'objectif est atteint. Est-ce que ta position tient pour de bon ? Le moteur de l\\'appli ne sait pas le dire ici, mais l\\'échiquier, si : continue jusqu\\'à la nulle.'")
r("${bon()?'Réussi !':'Pas cette fois.'}</h2><p class=\"say\">${DIT[fini]}</p>${bon()?'':","${bon()?'Réussi !':fini=='h'?'Quinze coups tenus !':'Pas cette fois.'}</h2><p class=\"say\">${DIT[fini]}</p>${bon()||fini=='h'?'':")
r("<h2 class=\"${bon()?'good':''}\" role=\"status\">","<h2 class=\"${bon()||fini=='h'?'good':''}\" role=\"status\">")
r("ctl(fini&&A.rev?[...(bon()?[]:","ctl(fini=='h'?[A.rev?[A.rev.length?'Révision suivante':'Terminer',nextRev]:['Terminer',()=>go('l-'+(FIN0+i))],['Continuer',()=>{fini='';lim=n+15;draw()},'pri']]:fini&&A.rev?[...(bon()?[]:")
r("let g=new Chess(J.f),ls=null,busy=0,fini='',n=0,","let g=new Chess(J.f),ls=null,busy=0,fini='',n=0,lim=J.n,")
r("||!moi&&n>=J.n)return'v'}","||!moi&&n>=lim)return'v'}")
r("Coup ${Math.min(J.n,n+1)} sur ${J.n}.","Coup ${Math.min(lim,n+1)} sur ${lim}.")
r("function finit(r){fini=r;busy=0;ht=null;if(!bon())","function finit(r){fini=r;busy=0;ht=null;if(r=='h'){snd('ok',.1);if(ls)B.bits(ls.to,16);journal('finale_jouee',{id:i,resultat:r});return draw()}if(!bon())")
# il fait dame, mais ma reponse tient peut-etre : on verifie avant de dire « perdu »
r("if(q=='v')return verif();q?finit(q):draw()}","if(q=='v')return verif();if(q=='l'&&ls.promotion&&!g.in_checkmate()){busy=1;draw();return void pnTenu(J.f,g.fen(),me).then(r=>{if(T!=T1)return;if(r=='q')return finit('l');busy=0;draw()},()=>{if(T==T1)finit('l')})}q?finit(q):draw()}")
r("if(!bon()&&r!='r'){const t=T,vit","if(!bon()&&r!='r'){const t=T,vit")
r("e.textContent='Aucun coup ne ressort à lui seul : la position a glissé petit à petit. Rejoue-la en gardant la règle de la leçon en tête.';return}","e.textContent='Je n\\'ai pas trouvé un coup précis à te montrer. Rejoue la position en gardant la règle de la leçon en tête.';return}if(!P1.sur){const c=new Chess(P1.f),w=c.move(P1.m.san);e.innerHTML=`Ta position a craqué petit à petit. Après ton coup ${P1.n}, <b>${fr(w.san)}</b>, ${nul?'elle était perdue':'elle ne gagnait plus'}. L'erreur peut venir d'un coup plus tôt : rejoue-la en gardant la règle de la leçon en tête.`;return}")
# les exercices tires d'une partie : un coup presque aussi fort est accepte, meme a egalite
r("{large:70}","{large:70,jeu:1}",4)
# une occasion manquee n'est pas une menace : le lendemain, on le dit aussi
r("o:'Contre '+b.n,c:kind(f,z.san,ls)}","o:'Contre '+b.n,c:cz&&cz.k=='rate'?'Occasion manquée':kind(f,z.san,ls)}")
r("tu avais joué <b>${fr(e.y)}</b> (en rouge), et <b>${fr(e.x)}</b> pouvait te punir. ${e.c}.</p>`","tu avais joué <b>${fr(e.y)}</b> (en rouge)${e.c=='Occasion manquée'?'. Il y avait beaucoup mieux : une occasion à saisir.':`, et <b>${fr(e.x)}</b> pouvait te punir. ${e.c}.`}</p>`")
r("<b>${fr(e.y)}</b> perdait à cause de ${fr(e.x)}.","${e.c=='Occasion manquée'?`Avec <b>${fr(e.y)}</b>, tu laissais passer l'occasion.`:`<b>${fr(e.y)}</b> perdait à cause de ${fr(e.x)}.`}")
# le coffret : jamais sur le bilan du plan, qui n'est pas un onglet
r("if(!$('#play').hidden||rythme()","if(!$('#play').hidden||!isMain()||rythme()")
# finale a tenir : la vraie fin est l'echiquier (repetition, cinquante coups sans prise ni pion), jamais une limite cachee
r("else if(g.in_threefold_repetition())return'r';return n>=60?'r':''","else if(g.in_threefold_repetition())return'r';if(J.b=='tient')return+g.fen().split(' ')[4]>=100?'w':'';return n>=60?'r':''")
# quinze coups tenus : l'objectif est atteint, et il compte
r("if(ls)B.bits(ls.to,16);journal('finale_jouee',{id:i,resultat:r});return draw()}","if(ls)B.bits(ls.to,16);if(lim==J.n){const F1=P.fle=P.fle||{},neuf=!F1[i];F1[i]=1;if(SR()['f:'+i])aide?srKo('f:'+i):srOk('f:'+i);gain(neuf?aide?15:30:5,'m');save()}journal('finale_jouee',{id:i,resultat:r});return draw()}")
r("'Quinze coups tenus !'","`${lim==15?'Quinze':lim==30?'Trente':lim} coups tenus !`")
# En prise ? : on cherche ce que l'autre peut vraiment gagner. Une piece attaquee mais tenue, ou seule dans son coin, se montre sans compter
r("const ok=X.filter(x=>x.ok),rat=ok.filter(x=>!pris.has(x.s)),trop=","const ok=X.filter(x=>x.ok),oub=ok.filter(x=>!pris.has(x.s)),rat=oub.filter(x=>epPerd(g,x.s)),voir=oub.filter(x=>!epPerd(g,x.s)),trop=")
r("rond([...ok.map(x=>[x.s,null,pris.has(x.s)?'var(--zw)':'#c22a1c']),...trop","rond([...ok.filter(x=>!voir.includes(x)).map(x=>[x.s,null,pris.has(x.s)?'var(--zw)':'#c22a1c']),...trop")
r("<div class=\"epl\">${ok.filter(x=>pris.has(x.s)).map(x=>`<p>${epTxt(g,x)}</p>`).join('')}</div>`;pan","<div class=\"epl\">${ok.filter(x=>pris.has(x.s)).map(x=>`<p>${epTxt(g,x)}</p>`).join('')}</div>${voir.length?`<details class=\"pq1\"><summary>À surveiller aussi</summary><div class=\"epl\">${voir.map(x=>`<p>${epTxt(g,x)}</p>`).join('')}</div></details>`:''}`;pan")
r("${bon?'Tu les as toutes vues.'","${bon?ok.some(x=>epPerd(g,x.s))?'Tu les as toutes vues.':'Bien vu : rien n\\'est en danger.'")
r("<summary>C'est quoi, en danger ?</summary><div><p class=\"say\">Une pièce attaquée, ou que rien ne défend. Les pions et les rois ne comptent pas.</p></div></details>","<summary>C'est quoi, en danger ?</summary><div><p class=\"say\">Une pièce que l'autre pourrait prendre en y gagnant : elle est attaquée, et pas assez défendue. Les pions et les rois ne comptent pas.</p></div></details>")
r("const bt=()=>ctl([['Valider',vu,'pri',!pris.size]]);","const bt=()=>ctl([[pris.size?'Valider':'Aucune en danger',vu,'pri']]);")
r("return fin(v,0);miss=1;C.m[i]=0;const t1=T;ctl([]);pnAttend(c,v);const R=await pourquoiNon(new Chess(g.fen()),v,S[0]?pnUci(S[0]):null).catch(()=>null);if(!vif()||t1!=T)return;C.m.length=i;","return fin(v,0);const t1=T;ctl([]);pnAttend(c,v);const R=await pourquoiNon(new Chess(g.fen()),v,S[0]?pnUci(S[0]):null,{sur:1}).catch(()=>null);if(!vif()||t1!=T)return;/* la liste n'est pas complete : Stockfish peut donner raison au joueur */if(R&&R.egal&&S[0])return fin(v,0);miss=1;C.m.length=i;")
# Pourquoi ? : la suite part du coup qu'il a vraiment joue, et l'occasion manquee est gardee
r("cj={f:f0,san:ls.san,pv:","cj={f:f0,san:ls.san,pv0:c0.pv,pv:")
r("if(cj)cj.dit=n.replace(/<[^>]*>/g,'')}czR=null;","if(cj){cj.dit=n.replace(/<[^>]*>/g,'');cj.pv=[ls.san]}}czR=null;")
# deux defaites : la revanche reste possible ; la fleche en haut suffit pour partir
r("['Terminer',()=>{n('terminer');go('jouer')}]]}","['Revanche',()=>{n('revanche');if(x){xNeuf(b.id);if(location.hash=='#express-duel'){T++;playX()}else go('express-duel')}else{P.game={b:b.id,me,m:[]};save();T++;playB()}}]]}")
# Jouer : le meme prochain adversaire qu'a l'accueil, en premier
r("const jeuCarte=()=>`","const jeuCarte=()=>{const R=rvO();/* le premier bot, battu avec des pieces en moins : la suite est la carte de Pepin, pas un autre */if(R&&!R.b&&R.s=='La suite')return'';if(R&&R.b)return`<div id=\"jt\"><div class=\"jtc\">${face(R.b)}<div><h3>${esc(R.b.n)}</h3><small>${R.s}</small><p>${R.s=='Revanche'?'Vous avez un compte à régler.':'Tu as battu le précédent. Voici le suivant.'}</p><button class=\"act\" data-bot=\"${R.b.id}\">Jouer</button></div></div></div>`;return`")
r("<p class=\"foot\">${jeuTxt()}</p></div>`;\nfunction jeuBind","<p class=\"foot\">${jeuTxt()}</p></div>`};\nfunction jeuBind")
r("${f?'':P.lvl===0||P.pg&&P.pg.g?`<button class=\"xca\" data-go=\"premiere\">","${!f&&(rvO()||{}).b?jeuCarte():''}${f?'':P.lvl===0||P.pg&&P.pg.g?`<button class=\"xca\" data-go=\"premiere\">")
r("${f?'':jeuCarte()}","${f||(rvO()||{}).b?'':jeuCarte()}")
# deux pieces du meme nom : « tes deux tours », pas « ta tour et ta tour »
r("attaque ${N[0]} et ${N[1]} en même temps, et tu","attaque ${N[0]==N[1]?'tes deux '+N[0].split(' ')[1]+'s':N[0]+' et '+N[1]} en même temps, et tu")
# une partie arretee tot : la piece donnee, et la lecon, se disent quand meme
r("coup${G.m.length>2?'s':''}.</p>`);journal('bilan_vu',{resultat:res});return}","coup${G.m.length>2?'s':''}.</p>`+biCourt(G));journal('bilan_vu',{resultat:res});return}")
# petit ecran : a la fin d'une partie ou devant une explication, la liste des coups laisse sa place au texte
i=h.rindex('</style>\n<svg width');h=h[:i]+'''@media(max-height:620px) and (max-aspect-ratio:1/1){#play:has(.prs,.pnt) #moves{display:none}#play:has(.prs,.pnt) #ctl{padding-block:6px}#play:has(.prs,.pnt) #panel{padding-block:8px 4px}.prs{gap:6px}.prs h2{font-size:19px;line-height:1.15}.prs .kv0,#panel:has(.pnt) .kv0{width:38px;height:38px}#panel:has(.pnt) .lxa{display:none}#panel:has(.pnt) .kv0,#panel:has(.pnt) .co>:not(.bul){display:none}#panel:has(.pnt) .co{display:block;padding:0;margin:0}#panel:has(.pnt) .bul{padding:7px 10px;margin:0;max-width:none}#panel:has(.pnt) .bul::before,#panel:has(.pnt) .bul::after{display:none}#panel:has(.pnt) p{font-size:14px;line-height:1.3;margin-block:0 4px}#play:has(.pnt) #ctl button{min-height:42px}}
'''+h[i:]
open('studio/app.html','w').write(h)
