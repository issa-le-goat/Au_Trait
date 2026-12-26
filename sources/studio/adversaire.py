"""C2 : un adversaire a ta taille, et une sortie apres les defaites."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function coachCard(){",open('studio/adversaire-regles.js').read()+open('studio/adversaire.js').read()+"function coachCard(){")
# les parties d'avant sont relues au demarrage, avant toute nouvelle partie
r("}journal('ouverture',","}BL();journal('ouverture',")
# page Jouer
r("${f?'':`<button class=\"xca\"","${f?'':jeuCarte()}${f?'':`<button class=\"xca\"")
r("if(G)$('#res').onclick=()=>go('partie');","jeuBind();if(G)$('#res').onclick=()=>go('partie');")
r("${LNM[b.l]}${(P.bw||{})[b.id]?', battu':''}</span></em>","${LNM[b.l]}${(P.bw||{})[b.id]?', battu':''}</span></em>${btTxt(b.id)?`<small class=\"btt\">${btTxt(b.id)}</small>`:''}")
r("P.game={b:b.dataset.bot,me,m:f?","btQuitte(P.game);P.game={b:b.dataset.bot,me,m:f?")
# partie : bilan, bons coups, fin
r("A.dq=G.m.length>=12&&!G.rp?","if(!G.rp)btNote(b.id,over=='w'?1:over=='l'?0:.5,help>2);A.dq=G.m.length>=12&&!G.rp?")
r("bad=q[1]=='q3'||q[1]=='q4';","bad=q[1]=='q3'||q[1]=='q4';if(me0&&!bn&&!ht0)G.ok=[...(G.ok||[]),{n:G.m.length-1,s:ls.san,c:ls.captured||/[+#]/.test(ls.san)?1:0}].slice(-30);")
r("async function played(m){const f0=g.fen(),cu0=cur;","async function played(m){const f0=g.fen(),cu0=cur,ht0=ht;")
r("if(G.g)G.g=G.g.filter(e=>e.n<G.m.length);","if(G.g)G.g=G.g.filter(e=>e.n<G.m.length);if(G.ok)G.ok=G.ok.filter(e=>e.n<G.m.length);")
r("(G.rp?'':A.mo?'<p>Un coup a fait basculer la partie. Tu veux le rejouer ?</p>'","(G.rp?'':over=='l'&&A.mo?jeuBien(G)+jeuErr(A.mo.e)+sortieTxt(b):over=='l'?jeuBien(G)+sortieTxt(b):A.mo?'<p>Un coup a fait basculer la partie. Tu veux le rejouer ?</p>'")
r("ctl(over&&A.mo&&!G.rp?","ctl(over=='l'&&!G.rp&&sortie2()?sortieBtn(b,'l',()=>A.mo?'moment':'',0,me):over&&A.mo&&!G.rp?")
r("P.xs.n>=3?`<div class=\"xpa\">","typeof sortieTxt=='function'&&r=='l'&&sortie2()?sortieTxt(b):P.xs.n>=3?`<div class=\"xpa\">")
r("gouFusion(R);","gouFusion(R);btFusion(R);")
r("un('ser',serVal);","un('ser',serVal);if(Array.isArray(Q.bl))o.bl=Q.bl.filter(x=>Array.isArray(x)&&txt(x[0],20)&&/^\\w+$/.test(x[0])&&[0,.5,1].includes(x[1])&&int(x[2],0,1)&&int(x[3],0,1e9)).slice(-200);dic('bt',(x,k)=>/^\\w{1,20}$/.test(k)&&ob(x)&&['w','n','l'].every(q=>int(x[q],0,1e6))&&(x.i===undefined||int(x.i,0,1e6))&&(x.d===undefined||hJ(x.d)));")
i=h.rindex('</style>\n<svg width')
h=h[:i]+"""#panel .lig b,#xmo b{display:inline;font:inherit;font-weight:700}#jt{margin-top:20px}#jt .act{margin:0}.jtc{display:grid;grid-template-columns:auto minmax(0,1fr);gap:16px;align-items:center;padding:16px;border-radius:18px;background:var(--z1);color:var(--zx)}.jtc>svg{width:76px;height:76px}.jtc h3{font-size:21px;outline:none}.jtc small{opacity:.8}.jtc p{margin:6px 0 12px}.btt{display:block;margin-top:3px}.s2d{font-weight:600}
"""+h[i:]
open('studio/app.html','w').write(h)
