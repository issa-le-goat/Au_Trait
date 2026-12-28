"""Pour les 1800 et plus : niveau de depart, Calcul, Position critique, finales avancees, bilan par moment et par type d'erreur, affichage sobre. Ranges dans « Pour les avances » aux autres niveaux."""
import re
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("/* la position a jouer : le moteur defend",open('studio/lecons4.js').read()+"/* la position a jouer : le moteur defend")
r("function pageC([c,n,d]){","const CRI="+open('studio/critiques.json').read()+";\n"+open('studio/forts.js').read()+"function pageC([c,n,d]){")
r("if(h=='menaces')return pageMen();","if(h=='menaces')return pageMen();if(h=='calcul')return pageCalc();if(a[0]=='calcul')return playCalc(h.slice(7));if(h=='critique')return pageCri();if(a[0]=='critique')return playCri(a[1]);")
r("nonstop|menace-|course-|","nonstop|menace-|calcul-|critique-|course-|")
r("(a[0]=='p'||a[0]=='c')&&!ready&&!failed","(a[0]=='p'||a[0]=='c'||a[0]=='calcul')&&!ready&&!failed")
# ---- le niveau de depart
r("[750,1100,1500][P.lvl||0]","[750,1100,1500,1900][P.lvl||0]")
r("un('lvl',x=>int(x,0,2))","un('lvl',x=>int(x,0,3))")
r("P.lvl===2","P.lvl>1",2)
r("'contre-caro','contre-est-indienne']];","'contre-caro','contre-est-indienne'],['espagnole','sicilienne','gambit-dame','est-indienne','moderne','contre-caro','contre-est-indienne','contre-sicilienne','contre-gambit-dame']];")
r("LV(p)>=L)||q.find(p=>LV(p)>=L)","LV(p)>=Math.min(2,L))||q.find(p=>LV(p)>=Math.min(2,L))")
r("['Je débute','Je joue souvent','Je joue en club'].map(","['Je débute','Je joue souvent','Je joue en club','1800 et plus'].map(",2)
r("['Je joue en club','Je sais déjà ce que je fais']].map(","['Je joue en club','Je sais déjà ce que je fais'],['1800 et plus','Calcul, positions critiques et finales avancées']].map(")
r("un('qm',x=>int(x,0,1));","un('qm',x=>int(x,0,1));for(const k of['clf','sb'])un(k,x=>int(x,0,1));for(const k of['clc','cri'])un(k,x=>ob(x)&&Object.keys(x).length<4000&&Object.keys(x).every(j=>/^[\\\\w-]{2,20}$/.test(j)&&int(x[j],0,1)));")
r("'mna','qm','rep','om','s10',","'mna','qm','clf','sb','clc','cri','rep','om','s10',")
r("'mna','qm','rep','om'])","'mna','qm','clf','sb','clc','cri','rep','om'])")
r("dc?'Commencer : 3 minutes, une idée':'Ma première leçon'","FORT()?'Une première position à calculer':dc?'Commencer : 3 minutes, une idée':'Ma première leçon'")
r("bye(deb?'premiere-jeu':dc?","bye(deb?'premiere-jeu':FORT()?'calcul':dc?")
# ---- ou les trouver
r("Object.assign(RAC,{","""Object.assign(RAC,{
calcul:['Calcul','<path d="M4 6h10M4 12h7M4 18h4M20 5v12M20 17l-3-3M20 17l3-3"/>',()=>{const n=Object.keys(P.clc||{}).length;return n?rcV(n,'position calculée','positions calculées'):'Toute la variante d\\'un coup'}],
critique:['Position critique','<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.500 2.500"/>',()=>crN()?`${crN()} sur ${CRI.length}`:'Trouve le plan'],
menaces:['Menaces adverses','<path d="M12 3 2.500 20h19zM12 10v5M12 17.500v.5"/>',()=>`${mnN()} sur ${MEN.length}`],""")
r("rcDef=()=>P.lvl===0?","rcDef=()=>FORT()?['calcul','critique','repertoire','jouer','nonstop','jour']:P.lvl===0?")
FL="paL([['calcul','Calcul','Entre toute la variante, puis compare'],['critique','Position critique','Positions calmes : trouve le plan ou le coup'],['finales-avancees','Finales avancées','Vancura, fous opposés, forteresses'],...(P.imp&&!P.imp.demo?[['importer','Où tu perds tes points','Tes parties, par moment et par type d\\'erreur']]:[])])"
r("""<h2 class="sec">Autres façons de jouer</h2>""","""${FORT()?`<h2 class="sec">1800 et plus</h2>${@}`:''}<h2 class="sec">Autres façons de jouer</h2>""".replace('@',FL))
r("""<h2 class="sec g nsh">Pour les avancés</h2><div class="dam fix">""","""<h2 class="sec g nsh">Pour les avancés</h2>${FORT()?'':`<div class="g fav1">${@}</div>`}<div class="dam fix">""".replace('@',FL))
r("if(h=='mats')return pageM();","if(h=='mats')return pageM();if(h=='finales-avancees'){pageM();$('#fav3').scrollIntoView();return}")
r("['Finales de tours',2]]","['Finales de tours',2],['Pour les avancés : finales',3]]")
r("""`<h2 class="sec">${ti}</h2>${fi?""","""`<h2 class="sec"${fi>2?' id="fav3"':''}>${ti}</h2>${fi?""")
# ---- finales : une piece a garder
r("if(J.b=='tient'){","if(J.g&&!ALL.some(s=>{const p=g.get(s);return p&&p.type==J.g&&p.color==me})&&ALL.some(s=>{const p=g.get(s);return p&&p.type=='q'&&p.color!=me})&&!(g.turn()==me&&g.moves({verbose:true}).some(x=>x.captured=='q')))return'g';if(J.b=='tient'){")
r("c:`Ton pion ${J.col} est tombé.","g:'Ta tour est tombée : la forteresse est ouverte.',c:`Ton pion ${J.col} est tombé.")
# ---- bilan des parties importees
r("${so.length?`<h2 class=\"sec\">Tes ouvertures</h2>","${vrai&&n?cxBilan(I.g):''}${so.length?`<h2 class=\"sec\">Tes ouvertures</h2>")
r("if($('#cxt'))$('#cxt').onclick=cxTrav;","cxBilanB();if($('#cxt'))$('#cxt').onclick=cxTrav;")
# ---- sobre
r("<div><span>XP gagnée</span><b id=\"nsx\">${S.x}</b>","<div${sobre()?' hidden':''}><span>XP gagnée</span><b id=\"nsx\">${S.x}</b>")
r("if(mq&&","if(!sobre()&&mq&&") if h.count("if(mq&&")==1 else None
r("`Niveau ${l}${P.hid?'':`. Niveau en problèmes : ${EL()}`}.`","sobre()?P.hid?'Ton compte.':`Niveau en problèmes : ${EL()}.`:`Niveau ${l}${P.hid?'':`. Niveau en problèmes : ${EL()}`}.`")
r("<div><b>+${S.x}</b>XP</div>","${sobre()?'':`<div><b>+${S.x}</b>XP</div>`}")
r("Rejoue-la dans une semaine : elle rapportera 60 XP.`","Rejoue-la dans une semaine${sobre()?'':' : elle rapportera 60 XP'}.`")
r("${was<2?' De mémoire, elle rapporte 40 XP.':''}","${was<2&&!sobre()?' De mémoire, elle rapporte 40 XP.':''}")
r("const calm=()=>LITE||","const calm=()=>LITE||P&&P.sb===1||")
r("if(cvI(b)>cvI(a))A.cqd=1;save();if(b>a)A.ul=A.ul||a;if(q)return{n:n+bonus,bonus,b0,a,b,x:P.xp};","if(cvI(b)>cvI(a)&&!sobre())A.cqd=1;save();if(sobre())return q?null:undefined;if(b>a)A.ul=A.ul||a;if(q)return{n:n+bonus,bonus,b0,a,b,x:P.xp};")
r("${txSet()}${qmSet()}${sSet()}","${txSet()}${qmSet()}${sbSet()}${sSet()}")
r("txBind();qmBind();sBind();","txBind();qmBind();sbBind();sBind();")
r("icMet();BL();","sbMet();icMet();BL();")
i=h.rindex('</style>\n<svg width');h=h[:i]+""".fol{margin:0 0 18px;padding:0 0 0 20px}.fol li{margin:6px 0;font-size:16px;line-height:1.45}.fo3{margin:18px 0 4px;font-size:16px}.cll{color:var(--ink);text-decoration:underline;text-decoration-thickness:2px}
.crt2{display:grid;gap:6px;margin-top:8px}#panel .crt2 button{display:grid;grid-template-columns:4.6em 4.2em minmax(0,1fr);gap:4px 8px;align-items:center;min-height:48px;margin:0;padding:8px 12px;text-align:left;border:1px solid transparent;border-radius:calc(12px*var(--sq,1));background:var(--sh2);color:var(--shx);font-size:15px}.crt2 em{font-style:normal;font-variant-numeric:tabular-nums}.crt2 small{font-size:13px;line-height:1.3}#panel .crt2 [aria-pressed=true]{border-color:var(--za)}
#list .gm em.phb{display:block;width:100%;height:6px;margin:8px 0 0;padding:0;border-radius:3px;background:var(--sh2);overflow:hidden}#list .gm .phb u{display:block;height:100%;background:var(--za)}.fav1{margin-bottom:14px}
.sobre .xpt,.sobre .xpb,.sobre .unl,.sobre .fpv,.sobre [data-go=sets],.sobre #list .lvb{display:none!important}
"""+h[i:]
open('studio/app.html','w').write(h)
