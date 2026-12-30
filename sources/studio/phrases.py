# des phrases plus simples, et vraies : ce qui est dit se voit sur l'echiquier. Passe apres tous les autres scripts
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)

# ---- 1. un mauvais coup : pourquoiNon
# cavalier et fou valent pareil : on les annule entre eux, et on garde le premier qui a ete pris. Sinon « il prend ton fou » finissait en « tu perds un cavalier »
r("/* le materiel qui change de main dans une suite,","""/* mes pertes P et mes prises C, dans l'ordre des coups : ce qui reste une fois les pieces egales annulees */
pnNet=(P,C)=>{const o='qrbnp',m=x=>/[nb]/.test(x),p=P.slice(),c=[],t=(a,b)=>o.indexOf(m(a)?'b':a)-o.indexOf(m(b)?'b':b);for(const x of C.slice().reverse()){let j=p.length-1;while(j>=0&&!(p[j]==x||m(p[j])&&m(x)))j--;j<0?c.unshift(x):p.splice(j,1)}return{p:p.sort(t),c:c.sort(t)}},
/* mes pieces a moi, comptees : « ta dame et deux pions ». Les siennes : « sa dame » */
pnMes=(L,N=PM)=>enSuite([...new Set(L)].map(k=>{const n=L.filter(x=>x==k).length;return n>1?csDes(Array(n).fill(k)):k=='p'?PUNE.p:N[k]})),pnSes=L=>pnMes(L,pnS),
/* le materiel qui change de main dans une suite,""")
r("const g=new Chess(f),o='qrbnp',P=[],C=[],J=[];let pr=null;","const g=new Chess(f),P=[],C=[],J=[];let pr=null;")
r("const p=P.slice(),c=[];for(const x of C){const j=p.indexOf(x);j<0?c.push(x):p.splice(j,1)}const t=(a,b)=>o.indexOf(a)-o.indexOf(b),v=(a,x)=>a+PVV[x];J.push({p:p.sort(t),c:c.sort(t),","const{p,c}=pnNet(P,C),v=(a,x)=>a+PVV[x];J.push({p,c,")
# ce que le coup avait de tentant, colle a la reponse : une phrase au lieu de deux
r("if(x.in_check())return'Tu donnes échec, c\\'est tentant, mais ton adversaire a une bonne réponse.';","if(x.in_check())return'Tu donnes échec';")
r("return`Prendre ${pnS[w.captured]} est tentant, mais ton adversaire a une bonne réponse.`;","return`Prendre ${w.captured=='p'?'ce pion':pnS[w.captured]} est tentant`;")
r("return'Tu menaces de le mater, mais il a le temps de l\\'empêcher.';","return'Tu menaces de le mater';")
r("`Tu attaques ${enSuite(T.slice(0,2).map(s=>pnS[x.get(s).type]))}, mais il a le temps de réagir.`","`Tu attaques ${enSuite(T.slice(0,2).map(s=>pnS[x.get(s).type]))}`")
r("if(te)T.push(te);T.push(pnRep(x,w,r,h,pv));","{const R=pnRep(x,w,r,h,pv);T.push(te?te+', mais i'+R.slice(1):R)}")
# sa reponse
r("`${P} reprend et prend ${T}`:`${P} prend ${T} en ${r.to}`","`${P} prend ${T}`:`${P} prend ${T} en ${r.to}`")
r("nu?', et tu ne peux pas reprendre':","nu?`, et tu ne peux pas ${pnF(r.piece)?'la':'le'} reprendre`:")
r(", qui avançait vers la dame`",", qui avançait vers la dernière rangée`")
r("n'a plus aucune case sûre : tu vas perdre au change.`","n'a plus aucune case sûre : tu vas y perdre.`")
# ce que je perds. S'il prend tout de suite et que le compte est le meme, on dit ce qui se voit, pas la fin d'une longue suite
r("const direct=r.captured&&N.n==2&&N.p.length==1&&!N.c.length,","""if(r.captured&&N.b<0){const q=perdu(f,w.san,r);if(q){const y=pnNet(q.p,q.c),b=[...y.c,'|',...y.p].reduce((a,x)=>x=='|'?[a[0],-1]:[a[0]+a[1]*PVV[x],a[1]],[0,1])[0];if(y.p.length&&b<=-2&&N.b-b<=1){N.p=y.p;N.c=y.c;N.n=Math.min(N.n,q.p.length>1||q.c.length>(w.captured?1:0)?4:2)}}}
 const direct=r.captured&&N.n==2&&N.p.length==1&&!N.c.length&&N.p[0]==r.captured,""")
r("au=N.n>2?'À la fin, tu':'Tu';","au=r.captured&&N.n>2&&N.p.includes(r.captured)?'Au total, tu':N.n>5?'Quelques coups plus tard, tu':N.n>2?'Ensuite, tu':'Tu';")
r("if(!direct)T.push(`${au} perds ${csDes(N.p)}${N.c.length?`, et tu prends seulement ${csDes(N.c)}`:''}.`);","if(!direct)T.push(N.p.length+N.c.length>4&&new Set([...N.p,...N.c]).size>2?`${au} perds ${pnMes([N.p[0]])}, et il finit avec bien plus de pièces que toi.`:`${au} perds ${pnMes(N.p)}${N.c.length?`, et tu prends seulement ${csDes(N.c)}`:''}.`);")
r("n=N.pr.n-1}\n else if(N.b<0","n=N.pr.n-1}\n else if(N.b<0",1)
# deux pions perdus au loin n'expliquent pas une position perdue
r("else if(N.b<0&&N.p.length){","else if(N.b<0&&N.p.length&&!(N.b>-3&&N.n>3&&v<=-400&&b&&b.s>-180)){")
r("(N.b<0&&N.p.length)){const y=pnSuiteDit","(N.b<0&&N.p.length&&!(N.b>-3&&N.n>3&&v<=-400&&b&&b.s>-180))){const y=pnSuiteDit")
# ou j'en suis apres ce coup, compare a avant
r("v<=-400?'Maintenant, c\\'est lui qui peut gagner la partie.':v<=-180?'Maintenant, c\\'est lui qui a l\\'avantage.':b&&b.s-v>=80?'Ta position devient moins bonne.':","v<=-180&&b&&b.s<=-180?(b.s-v>=80?'Il avait déjà l\\'avantage, et ce coup l\\'augmente.':'Il garde l\\'avantage.'):v<=-400?'Maintenant, c\\'est lui qui peut gagner la partie.':v<=-180?'Maintenant, c\\'est lui qui a l\\'avantage.':b&&b.s>(o.large?200:150)&&b.s-v>=120?'Tu avais l\\'avantage, et tu ne l\\'as plus.':b&&b.s-v>=80?(r.captured?'Ta position devient moins bonne.':'Tu ne perds rien tout de suite, mais ta position devient moins bonne.'):")
# ce que donnait le bon coup. Un seul pion : seulement s'il est pris tout de suite par ce coup, sinon deux calculs courts se contredisent
r("S.b>0&&S.c.length&&S.b>N.b&&(S.b>1||!S.p.length&&!o.ouv)&&","S.b>0&&S.c.length&&S.b>N.b&&(S.b>1?S.n<8:!S.p.length&&S.n<2&&!o.ouv&&!o.jeu)&&")
r("`Avec le bon coup, tu gagnais ${pnGagne(S)}.`","`Avec le bon coup, tu gagnais ${pnGagne(S)}${S.n>4?' en quelques coups':''}.`")
r("pnGagne=x=>`${csDes(x.c)}${x.p.length?`, en donnant ${csDes(x.p)}`:''}`;","pnGagne=x=>x.c.length+x.p.length>4?`plus de pièces que lui`:`${pnSes(x.c)}${x.p.length?` contre ${pnMes(x.p)}`:''}`;")
r("'tu gardais l\\'avantage':b.s>-120?'tu restais à égalité':'tu perdais moins'}.`","'tu gardais l\\'avantage':b.s>-120?'la partie restait égale':'tu résistais mieux'}.`")
r("ton roi est échec et mat, la partie est perdue.`","ton roi est échec et mat, et tu perds la partie.`")
r("'Le pion devait se transformer en une autre pièce.'","'Ton pion devait se transformer en une autre pièce.'")
# une piece a prendre pour rien : ca se voit, on le dit toujours
r("b.s-v>150?`Avec le bon coup, ${b.s>300?","b.s-v>150&&(z=>{const y=z.move(sol.san);return y&&/[nbrq]/.test(y.captured||'')&&!z.moves({verbose:true}).some(k=>k.to==y.to&&k.captured)})(new Chess(f))?`Avec le bon coup, tu prenais ${pnS[new Chess(f).move(sol.san).captured]}, et il ne pouvait pas reprendre.`:b.s-v>150?`Avec le bon coup, ${b.s>300?")
# les phrases remplacees plus loin par une raison plus precise
r("/ne te fait rien gagner|devient moins bonne/","/ne te fait rien gagner|devient moins bonne|tu ne l'as plus/")

# ---- 2. ce qu'un mauvais coup coute : cause()
r("perduTxt=x=>`Tu perds ${enSuite(x.p.map((k,i)=>k=='p'&&x.p.indexOf('p')!=i?PUNE.p:PM[k]))}${x.c.length?` contre ${enSuite(x.c.map(k=>PUNE[k]))}`:''}.`;","""/* les pieces egales s'annulent, sauf si rien ne reste a dire. Deux pions se comptent */
perduTxt=x=>{const p=x.p.slice(),c=[];for(const k of x.c.slice().reverse()){const j=p.lastIndexOf(k);j<0?c.unshift(k):p.splice(j,1)}const nb=['','','deux','trois','quatre','cinq'],L=(A,N)=>enSuite([...new Set(A)].map(k=>{const n=A.filter(y=>y==k).length;return n>1?`${nb[n]||n} ${PUNE[k].split(' ')[1]}s`:N(k)})),v=p.length?p:x.p,w=p.length?c:x.c;return`Tu perds ${p.length&&p.length<x.p.length?'finalement ':''}${L(v,k=>k=='p'&&v.length>1?PUNE.p:PM[k])}${w.length?` contre ${L(w,k=>PUNE[k])}`:''}.`};""")
r("const p=P.slice(),k=[];for(const x of C){const j=p.indexOf(x);j<0?k.push(x):p.splice(j,1)}const t=(a,b)=>o.indexOf(a)-o.indexOf(b);return{p:p.sort(t),c:k.sort(t),","const{p,c:k}=pnNet(P,C);return{p,c:k,")
r("P=[],C=[],o='qrbnp';let ok=null;","P=[],C=[];let ok=null;")
r("const csQui=t=>/[rq]/.test(t),","""/* mes pertes P et mes prises C, dans l'ordre des coups. Cavalier et fou valent pareil : ils s'annulent, et la premiere piece prise reste celle qu'on nomme */
const pnNet=(P,C)=>{const o='qrbnp',m=x=>/[nb]/.test(x),p=P.slice(),c=[],t=(a,b)=>o.indexOf(m(a)?'b':a)-o.indexOf(m(b)?'b':b);for(const x of C.slice().reverse()){let j=p.length-1;while(j>=0&&!(p[j]==x||m(p[j])&&m(x)))j--;j<0?c.unshift(x):p.splice(j,1)}return{p:p.sort(t),c:c.sort(t)}},
csQui=t=>/[rq]/.test(t),""")
i=h.index("/* mes pertes P et mes prises C, dans l'ordre des coups : ce qui reste");j=h.index("/* mes pieces a moi, comptees",i);h=h[:i]+h[j:]
r("return R0('prise',`<b>${fr(r.san)}</b>, et t${perduTxt(pe).slice(1)}`,r.to);","return R0('prise',`Il peut jouer <b>${fr(r.san)}</b>, et t${perduTxt(pe).slice(1)}`,r.to);")
r("t.split(X+', et tu perds').join(`Il pouvait jouer ${X} : tu perds`)","t.split('Il peut jouer '+X+', et tu perds').join(`Il pouvait jouer ${X}, et tu perdais`).split(X+', et tu perds').join(`Il pouvait jouer ${X}, et tu perdais`)")
r("`L'autre te mate tout de suite avec","`Il te mate tout de suite avec");r("`L'autre peut te mater en","`Il peut te mater en")
r("${AP}l'autre menace de te mater","${AP}il menace de te mater");r("`L'autre prend ton pion en passant, avec","`Il prend ton pion en passant, avec")
r(" : l'autre ${csQui(r.captured)?'la':'le'} prend avec"," : il ${csQui(r.captured)?'la':'le'} prend avec")
r("`L'autre peut répondre ${R1}. ${t}`","`Il peut répondre ${R1}. ${t}`",2)
r("en ${m.to} enferme ${csListe(","en ${m.to} bloque ${csListe(");r("L.push(`enferme ${csListe(q)}`)","L.push(`bloque ${csListe(q)}`)")
r("joue, mais ${a} de tes cavaliers et fous n'ont pas encore bougé.`","joue, mais ${a} de tes cavaliers et fous attendent encore sur leur case de départ.`")

# ---- 3. ce que fait un coup : expl()
r("""${my?"l'autre":'tu'} ne peu${my?'':'x'}${my?'t':''} pas reprendre sans perdre plus.`""","""${my?'il ne peut':'tu ne peux'} pas reprendre sans perdre plus.`""")
r("""" : c'est un échange à valeur égale.")""","""`, et ${my?'il peut':'tu peux'} reprendre : c'est un échange à valeur égale.`)""")
r("L>0?', qui a plus de valeur que la pièce qui prend.'","L>0?` avec ${PUNE[v.piece]}, qui vaut moins.`")
r("q!='perd')o.splice(0,0,q=='sac'","q!='perd')o.splice(v.promotion?1:0,0,q=='sac'")
r("o.push(`${o.length?'Et il':'Ce coup'} protège ${at(D)}.`)","safe&&o.push(o.length?`Ce coup protège aussi ${at(D)}.`:`Ce coup protège ${at(D)}.`)")
r("avance vers la promotion : il reste ${8-r} case${8-r>1?'s':''}.`","avance : encore ${8-r>1?8-r+' cases':'une case'} et il devient une dame.`")
r("change de place, sans menace directe.`","va en ${v.to}, sans menace directe.`")
r("change de case.`)","va en ${v.to}.`)")
r("(?:, que rien ne protégeait| : c'est un échange à valeur égale)?","(?:, que rien ne protégeait|, et tu peux reprendre : c'est un échange à valeur égale)?")

# ---- 4. « l'autre » : on ne savait pas toujours de qui on parlait
r("${pu?`L'autre pouvait répondre","${pu?`Ton adversaire pouvait répondre")
r("vu?'L\\'autre a répondu':'L\\'autre pouvait répondre'","vu?'Ton adversaire a répondu':'Ton adversaire pouvait répondre'")
r("` L'autre peut répondre ${fr(z.san)}.`","` Il peut répondre ${fr(z.san)}.`")
r("`Si l'autre ne fait rien,","`S'il ne fait rien,",4)
r("Je regarde ce que l\\'autre peut faire…","Je regarde ce que ton adversaire peut faire…")
r("Pendant que l'autre réfléchit, joue déjà","Pendant que ton adversaire réfléchit, joue déjà")
r("Une pièce que l'autre pourrait prendre en y gagnant","Une pièce que ton adversaire pourrait prendre en y gagnant")
r("regarde ce que l\\'autre répond.","regarde ce qu\\'il répond.")
r('"L\'autre doit jouer, et tous ses coups sont mauvais."','"Ton adversaire doit jouer, et tous ses coups sont mauvais."')
r("un petit coup d'attente peut suffire : l'autre est obligé","un petit coup d'attente peut suffire : ton adversaire est obligé")
r("Ta position est perdue : l\\'autre peut gagner maintenant.","Ta position est perdue : ton adversaire peut gagner maintenant.")
r("coincer le roi de l'autre.","coincer le roi de ton adversaire.")
# phrases ecrites a la main
import re
for a,b in [("regarde ce que l(\\\\?')autre peut prendre",r"regarde ce qu\1il peut prendre"),("Empêcher ce que l\\\\?'autre voulait faire","Empêcher ce que ton adversaire voulait faire"),("et l\\\\?'autre passe son temps à répondre","et ton adversaire passe son temps à répondre"),("Une pièce que l\\\\?'autre peut prendre","Une pièce que ton adversaire peut prendre"),("que veut faire l\\\\?'autre \\?","que veut faire ton adversaire ?"),("contre celle de l\\\\?'autre\\.","contre celle de ton adversaire."),("c(\\\\?')est obliger l\\\\?'autre",r"c\1est obliger ton adversaire"),("pour toi et pour l\\\\?'autre\\.","pour toi et pour lui."),("Avec du matériel en plus, simplifie\\.","Avec un cavalier de plus, échange des pièces : ton avance comptera davantage.")]:
    n=len(re.findall(a,h));assert n>=1,(a,n);h=re.sub(a,b,h)
# a qui est la piece ? « ton fou » et « son fou », jamais « le fou »
i=h.index("function expl(f,m,my,q){");j=h.index("return o.slice(0,2).join(' ')}",i);e=h[i:j]
e=e.replace("O=my?PM:PN,own=k=>O[k],his=k=>my?PN[k]:PM[k]","SO={p:'son pion',n:'son cavalier',b:'son fou',r:'sa tour',q:'sa dame',k:'son roi'},O=my?PM:SO,own=k=>O[k],his=k=>my?SO[k]:PM[k]");assert 'SO=' in e
h=h[:i]+e+h[j:]
r("`Fourchette${R} : ${PN[r.piece]} attaque","`Fourchette${R} : s${PN[r.piece].replace(/^le /,'on ').replace(/^la /,'a ')} attaque")
r("`Tu pouvais prendre ${PN[x.captured]} en","`Tu pouvais prendre s${PN[x.captured].replace(/^le /,'on ').replace(/^la /,'a ')} en")
# ne pas annoncer deux fois la meme perte
r(";if(!r.captured){const m=h.in_check()?null:qnMenace(h.fen());",";if(!r.captured){const m=h.in_check()?null:qnMenace(h.fen());if(m)t=t.replace(/\\. Un peu plus tard, il prend .*$/,'');")
r("{if(!direct)T.push(N.p.length+N.c.length>4","{T[T.length-1]=T[T.length-1].replace(/ Un peu plus tard, il prend [^.]*\\./,'');if(!direct)T.push(N.p.length+N.c.length>4")
r("`Tu gagnes ${pnGagne(N)}, mais","`${r.captured?'Au total, tu':'Tu'} gagnes ${pnGagne(N)}, mais")
# la piece choisie au bout n'est pas toujours une dame
r("'Avec le bon coup, ton pion arrivait au bout et devenait une dame.'","`Avec le bon coup, ton pion arrivait au bout et devenait ${PUNE[S.pr.t]}.`")
# deux pieces pareilles : « tes cavaliers en e4 et c6 »
r("csListe=L=>enSuite(L),","csListe=L=>enSuite(L),\n/* deux de mes pieces, nommees ensemble */\ncsDeux=(h,a,b)=>{const x=h.get(a).type,y=h.get(b).type;return x==y&&x!='k'?`tes deux ${PUNE[x].split(' ')[1]}s`:PM[x]+' en '+a+' et '+PM[y]+' en '+b},")
r("${ha(gr.d[0])} et ${ha(gr.d[1])} sont attaqu","${csDeux(h,...gr.d)} sont attaqu");r("${ha(M.s[0])} et ${ha(M.s[1])} sont attaqu","${csDeux(h,...M.s)} sont attaqu")
r("attaque ${at(T[0],1)} et ${at(T[1],1)} en même temps.`","attaque ${g.get(T[0]).type==g.get(T[1]).type?`${my?'ses':'tes'} deux ${PN[g.get(T[0]).type].split(' ')[1]}s`:at(T[0],1)+' et '+at(T[1],1)} en même temps.`")
# le sujet n'est pas repete
r("o.push(`${up(own(v.piece))} était attaqué","o.push(`${o.length&&/^(Ton|Ta|Son|Sa) /.test(o[0])?(/[rq]/.test(v.piece)?'Elle':'Il'):up(own(v.piece))} était attaqué")
# la note d'une reflexion courte bouge de presque deux pions d'une fois a l'autre : « avantage » demande des pieces en plus, ou une grosse marge
r("b.s>300?'tu gardais un gros avantage':b.s>(o.large?200:120)?'tu gardais l\\'avantage':","b.s>300?'tu gardais un gros avantage':b.s>200&&pqMat(g,me)>0?'tu gardais l\\'avantage':b.s>120?'tu gardais une bonne position':")
r("b&&b.s>(o.large?200:150)&&b.s-v>=120?","b&&(b.s>300||b.s>200&&pqMat(g,me)>0)&&b.s-v>=120?")
open('studio/app.html','w').write(h)
