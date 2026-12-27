"""Ta derniere partie : trois erreurs a rejouer, ce qui revient, trois problemes. Recherche a l'ouverture si c'est accepte."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function coachCard(){",open('studio/derniere-regles.js').read()+open('studio/derniere.js').read()+"function coachCard(){")
r("if(h=='importer')return pageI();","if(h=='importer')return pageI();if(h=='derniere')return pageDp();if(h.startsWith('derniere-'))return pageDp(h.slice(9));")
# l'analyse garde le bon coup et la punition ; les gaffes des parties plus anciennes reviennent un peu chaque jour
r("bl:bl.map(({ph,c,l,k})=>({ph,c,l,k}))","bl:bl.map(({ph,c,l,k,b,x})=>({ph,c,l,k,b,x}))")
r("bl.sort((a,b)=>b.l-a.l).slice(0,2).forEach(e=>addErr({","bl.sort((a,b)=>b.l-a.l).slice(0,G==DEMO||A.dpj?2:3).forEach(e=>addErr({")
r("...(G==DEMO?{dm:1}:{im:1})})","...(G==DEMO?{dm:1}:{im:1})},G==DEMO?0:A.dpj||0)")
r("function addErr(e){","function addErr(e,j=0){");r("SR()['e:'+i]={b:0,d:Date.now()}}","SR()['e:'+i]={b:0,d:Date.now()+j*DAY}}")
r("d:new Date(g.end_time*1000).toISOString().slice(0,10),","t:g.end_time*1000,d:new Date(g.end_time*1000).toISOString().slice(0,10),")
r("d:new Date(g.createdAt).toISOString().slice(0,10),","t:g.lastMoveAt||g.createdAt,d:new Date(g.createdAt).toISOString().slice(0,10),")
r("for(const g of G){prog();const R=await analyse([g],()=>{});","A.dpn=null;for(const g of G){prog();A.dpj=n;const R=await analyse([g],()=>{});")
i=h.index("const x=R[0],I2=P.imp&&!P.imp.demo");j=h.index("n++;save()}",i);h=h[:i]+"cxAjoute(C,g,R[0]);"+h[j:]
# la page des parties
r("""</li>`:''}</ul>${ne&&vrai?""","""</li>`:''}</ul>${vrai&&dpG()?dpBtn(dpG()):''}${ne&&vrai?""")
r('<button class="act" id="cxt">','<button class="act${dpG()?\' sec2\':\'\'}" id="cxt">')
r("""${I.demo?'':rlLien(g)}</div>`""","""${I.demo?'':`<div class="dpr">${rlLien(g)}${dpErrs(g).length?`<button data-go="derniere-${g.id}" aria-label="Rejouer les erreurs de la partie contre ${esc(g.o)}">Rejouer</button>`:''}</div>`}</div>`""")
r("Touche « Bilan » pour revoir une partie coup par coup.","« Bilan » : toute la partie, coup par coup. « Rejouer » : seulement tes erreurs.")
r("""<button class="chg" id="cxf">Oublier ce compte</button>`""","""<div class="gsw"><span id="cxal"><b>Chercher à l'ouverture</b><small>L'app demande tes nouvelles parties quand tu l'ouvres. Ton pseudo est envoyé à ce site à chaque fois.</small></span><button id="gsa" role="switch" aria-checked="${P.cx.auto===1}" aria-labelledby="cxal"><i></i></button></div><button class="chg" id="cxf">Oublier ce compte</button>`""")
r("if($('#cxt'))$('#cxt').onclick=cxTrav;","if($('#cxt'))$('#cxt').onclick=cxTrav;if(lie&&$('#gsa'))$('#gsa').onclick=()=>{P.cx.auto=P.cx.auto===1?0:1;A.dpn=null;save();$('#gsa').setAttribute('aria-checked',P.cx.auto===1)};")
r("ni à Lichess. Ton pseudo reste sur cet appareil.","ni à Lichess. Ton pseudo est gardé seulement sur cet appareil.")
# l'accueil : le gros bouton, et ce qui etait en cours juste en dessous
r("${rcG(R?R.go:c.go,R?'Reprendre':c.s,R?R.t:c.t,R?' data-rep=\"1\"':'')}","${dp?dpBtn(dp):rcG(R?R.go:c.go,R?'Reprendre':c.s,R?R.t:c.t,R?' data-rep=\"1\"':'')}")
r("nv=neuf()&&!J;","nv=neuf()&&!J,dp=!dpJeu(R)&&dpG();")
r("""<div class="mn"><button data-go="repertoire"><span><b>Toutes les ouvertures</b><small>${rcSu()} variante${rcSu()>1?'s':''} par cœur, sur ${rcTo}</small></span><i aria-hidden="true">›</i></button><button data-go="jour">""","""<div class="mn">${dp||R?`<button data-go="${R?R.go:c.go}"${R?' data-rep="1"':''}><span><b>${R?'Reprendre':'Continuer'}</b><small>${R?R.t:c.t}</small></span><i aria-hidden="true">›</i></button>`:''}<button data-go="repertoire"><span><b>Toutes les ouvertures</b><small>${rcSu()} variante${rcSu()>1?'s':''} par cœur, sur ${rcTo}</small></span><i aria-hidden="true">›</i></button><button data-go="jour">""")
r("cqGuette();bkCBind();cuBind();rapBind();kcBind();","dpVeille();cqGuette();bkCBind();cuBind();rapBind();kcBind();")
r("()=>{const n=cxErr().length;return n?","()=>{const n=cxErr().length,d=dpG();return d?dpDit(d):n?")
# la ligne « Toutes les ouvertures » ne sert que si la case n'est pas deja au-dessus
r("""</button>`:''}<button data-go="repertoire"><span><b>Toutes les ouvertures</b><small>${rcSu()} variante${rcSu()>1?'s':''} par cœur, sur ${rcTo}</small></span><i aria-hidden="true">›</i></button><button data-go="jour">""","""</button>`:''}${rcL().includes('repertoire')?'':`<button data-go="repertoire"><span><b>Toutes les ouvertures</b><small>${rcSu()} variante${rcSu()>1?'s':''} par cœur, sur ${rcTo}</small></span><i aria-hidden="true">›</i></button>`}<button data-go="jour">""")
# sauvegarde, confidentialite
r("&&(x.att===undefined||x.att>=0)));","&&(x.att===undefined||x.att>=0)&&(x.auto===undefined||int(x.auto,0,1))&&(x.ch===undefined||x.ch>=0)));un('dp',x=>x===null||ob(x)&&/^[cl][\\w-]{1,24}$/.test(x.id||'')&&int(x.i,0,3)&&Array.isArray(x.r)&&x.r.length<4&&x.r.every(y=>int(y,0,2))&&(x.q===undefined||Array.isArray(x.q)&&x.q.length<4&&x.q.every(y=>txt(y,80))&&Array.isArray(x.s)&&x.s.length<4&&x.s.every(y=>int(y,0,2))));")
r("ob(b)&&TH[b.c]&&b.l>=0&&int(b.k,0,600)&&int(b.ph,0,2)","ob(b)&&TH[b.c]&&b.l>=0&&int(b.k,0,600)&&int(b.ph,0,2)&&[b.b,b.x].every(s=>s===undefined||san(s))")
r("Seulement quand tu appuies sur « Analyser » ou « Retrouver les coups », l\\'appli demande","Quand tu appuies sur « Analyser » ou « Retrouver les coups », et à chaque ouverture si tu as accepté la recherche automatique, l\\'appli demande")
r("const{imp,em,cx,ps:_p,...Q}=P;","const{imp,em,cx,dp,ps:_p,...Q}=P;")
i=h.rindex('</style>\n<svg width')
h=h[:i]+""".dpr{display:grid;gap:6px}#list .in>.rcg{margin-top:18px}.dpa{margin-top:16px;padding:16px;border-radius:calc(18px*var(--sq,1));background:var(--z1);color:var(--zx)}.dpa b{font-size:18px}.dpa p{margin:6px 0 12px;font-size:15px}.dpa .act{margin:0;flex:1}
"""+h[i:]
open('studio/app.html','w').write(h)
