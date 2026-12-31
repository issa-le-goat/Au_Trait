# tour 7 : ce que les quatre profils ont trouve de faux. Passe apres bilan-plein.py
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)

# ---- 1. « Que menace-t-il ? » : un pion qui arrive au bout est une menace. Et « rien » dit ce qui a ete regarde
r(" const y=pnFourche(z,e);if(y){const d=new Chess(z.fen());d.move(y);const V=hits(d,y.to)",""" const pm=ajPromo(z,me);if(pm&&pm.v>=2&&!(q&&q.s&&q.s.some(s=>PVV[g.get(s).type]>pm.v)))return{k:'promo',c:[pm.m.to],a:[[pm.m.from,pm.m.to]],t:pm.m.captured?`Il menace <b>${fr(pm.m.san)}</b> : son pion prend ${PM[pm.m.captured]} et se transforme en dame.`:`Son pion menace de se transformer en dame, en ${pm.m.to}.`};
 PRISE
 const y=pnFourche(z,e);if(y){const d=new Chess(z.fen());d.move(y);const V=hits(d,y.to)""")
i=h.index(" if(q&&q.s){const S=q.s.sort(");j=h.index(" const pm=ajPromo(",i);pr=h[i:j].rstrip('\n');h=h[:i]+h[j:];r(" PRISE\n",pr+"\n")
r("const ajMenace=f=>{","""const /* la promotion qui rapporte le plus : m le coup, v ce qu'elle gagne si je reprends au mieux */ajPromo=(z,me)=>{let b=null;for(const m of z.moves({verbose:true})){if(m.promotion!='q')continue;const d=new Chess(z.fen());d.move(m);const re=d.moves({verbose:true}).some(y=>y.to==m.to),v=8+(m.captured?PVV[m.captured]:0)-(re?9:0);if(!b||v>b.v)b={m,v,re}}return b},
ajMenace=f=>{""")
r("return'Rien de direct pour l\\'instant.'}","return'Ni mat en un coup, ni pièce à prendre, ni fourchette, ni pion qui devient une dame.'}")
r("m.k=='mat'?'Regarde ton roi.':","m.k=='mat'?'Regarde ton roi.':m.k=='promo'?'Regarde cette case.':")

# la dame serait reprise : on le dit quand meme, apres tout le reste
r("attaqués en même temps.`}}\n return null},\n/* un appui","attaqués en même temps.`}}\n if(pm)return{k:'promo',c:[pm.m.to],a:[[pm.m.from,pm.m.to]],t:`Son pion peut se transformer en dame, en ${pm.m.to}. Tu pourrais la prendre : garde bien cette case.`};\n return null},\n/* un appui")

# ---- 2. « Tu pouvais gagner une tour » : le gain annonce doit se voir dans la note du moteur, sinon l'autre s'est trompe dans la suite
r("csPerte=(g0,pv,c,min=2,N=9)=>{","""/* y : le gain lu dans la suite. l : ce que mon coup coute, ap : sa note apres mon coup. l-ap : ma note avec le bon coup */
csVrai=(g0,y,c,l,ap)=>{const v=L=>L.reduce((a,k)=>a+PVV[k],0);return l===undefined||l-ap-100*csMat(g0,c)>=80*(v(y.p)-v(y.c))},
csMat=(g,c)=>ALL.reduce((n,s)=>{const p=g.get(s);return p&&p.type!='k'?n+(p.color==c?1:-1)*PVV[p.type]:n},0),
csPerte=(g0,pv,c,min=2,N=9)=>{""")
r("const y=csPerte(g0,o.pv0,e);if(y)return R0('rate',","const y=csPerte(g0,o.pv0,e);if(y&&csVrai(g0,y,c,o.l,ap))return R0('rate',")
r("const y=mieux&&o.pv0&&csPerte(g0,o.pv0,e,1,18);if(y&&!(","const y=mieux&&o.pv0&&csPerte(g0,o.pv0,e,1,10);if(y&&csVrai(g0,y,c,o.l,ap)&&!(")

# ---- 3. rejouer sa gaffe : prendre un pion et se faire reprendre la piece, c'est donner aussi
r("const donne=(()=>{if(w.captured)return false;const y=csGagne(new Chess(f1));return y[1]>=1})()","const donne=(()=>{const y=csGagne(new Chess(f1));return y[1]-(w.captured?PVV[w.captured]:0)>=1})()")

# ---- 4. un sacrifice qui gagne n'est pas une piece donnee
r("  if(net<2)return;const q=h.m.captured,ech=","  if(net<2||cpSac(H,i,me,g))return;const q=h.m.captured,ech=")
r("cpErr=(M,me,dep,quit)=>{","""/* je mate dans la foulee, ou j'ai tout repris trois coups plus tard */
cpSac=(H,i,me,g)=>{const n=H.length-1;if(g.in_checkmate()&&g.turn()!=me&&n-i<=9)return true;let d=0;for(let j=i-1;j<=Math.min(n,i+6);j++){const m=H[j].m,s=m.color==me?1:-1;d+=s*((m.captured?prVal[m.captured]:0)+(m.promotion?prVal[m.promotion]-1:0))}return n>=i+6&&d>=0},
cpErr=(M,me,dep,quit)=>{""")

# ---- 5. du code visible dans la demonstration d'une occasion manquee
r("`Voici l'occasion que tu avais : <b>${fr(m.san)}</b>. Regarde la suite.`","`Voici l'occasion que tu avais : ${fr(m.san)}. Regarde la suite.`")
r("i%2?'Quoi qu\\'il réponde, l\\'idée reste.':'La suite de l\\'idée.'","i%2?`Il répond ${fr(m.san)}.`:`Tu continues avec ${fr(m.san)}.`")

# ---- 6. le compte des pieces donnees suit ce que Kavi signale, meme quand on est deja loin derriere
r("G.e=(G.e||0)+1;x=(cs?","if(ajDonne(cz,200)&&!G.rp)G.pd1=[...(G.pd1||[]),G.m.length-1];G.e=(G.e||0)+1;x=(cs?")
r("if(G.g)G.g=G.g.filter(e=>e.n<G.m.length);","if(G.g)G.g=G.g.filter(e=>e.n<G.m.length);if(G.pd1)G.pd1=G.pd1.filter(n=>n<G.m.length);")
r("(G.g||[]).filter(e=>e.d).length]]","Math.max((G.pd1||[]).length,(G.g||[]).filter(e=>e.d).length)]]")

# ---- 7. ouvertures : un coup a peine moins bon se joue aussi, a chaque fois. La limite tombait pile sur des coups courants
r("v>(o.jeu?-110:-60)&&s-v<(o.jeu?150:130)","v>(o.jeu?-110:-95)&&s-v<(o.jeu?150:130)")
r("a=a2;b=b2}if(eg())return{egal:1,","a=a2;b=b2}/* un coup calme d'ouverture, juste a la limite : une troisieme lecture evite de changer d'avis d'une fois a l'autre */if(o.ouv&&!donne&&!abime&&!eg()&&b.s+a.s<150){const a3=await lire(f1,900),b3=await lire(f,900,sol);if(a3&&b3&&b3.s+a3.s<b.s+a.s){a=a3;b=b3}}if(eg())return{egal:1,")
# la suite du bon coup est relue plus longtemps, reponse comprise : une lecture courte y voyait des gains que l'autre evite
r("try{const pv=(a.pv||[]).slice();for(let k=0;k<2&&pv.length<7;k++)","try{let pv=(a.pv||[]).slice();{const h=new Chess(f);h.move(a.m.san);if(!h.game_over()&&csPerte(new Chess(f),pv,m.color=='w'?'b':'w',1,18)){const q=await sfPv(h.fen(),1200,undefined,16);if(q)pv=[a.m.san,...q.pv]}}for(let k=0;k<2&&pv.length<7;k++)")

# ---- 8. sous le plateau, les boutons ne changent plus de place quand la relecture trouve une faute
r(":[...L.filter(x=>x[0]!='Trouve mieux'&&!/^Mes gaffes/.test(x[0])).map(x=>[x[0],x[1]]),['Voir le bilan',va(1),'pri']]",":[ajNx?['Contre '+ajCourt(ajNx),()=>ajVs(ajNx.id,op)]:['Terminer',()=>go('jouer')],...L.filter(x=>x[0]=='Revanche').map(x=>[x[0],x[1]]),['Voir le bilan',va(1),'pri']]")
# « Tonton Roque », « Dia la Diagonale » : un nom n'est pas un mot a expliquer
r("!n.parentElement.closest('button,summary,a,#pnl,.mot,","!n.parentElement.closest('.bnm,.bar,button,summary,a,#pnl,.mot,")
# petit telephone : la bulle d'explication tient en entier
r("</style>","@media(max-width:340px) and (max-height:600px){#panel .bul{padding-top:6px;padding-bottom:6px}}</style>")
open('studio/app.html','w').write(h)
