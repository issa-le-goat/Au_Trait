"""Pendule facultative contre les bots (5, 10, 15+10) et Elo estime pour chacun."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
import re
m=re.search(r"LNM=\[[^\]]*\]",h);assert m
h=h.replace(m.group(0),"LNM=[['Premier pas',700],['Débutant',900],['Amateur',1200],['Joueur du dimanche',1370],['Régulier',1630],['Solide',1700],['Fort',1900],['Très fort',2000],['Redoutable',2300],['Implacable',2500],['Presque imbattable',2800],['Force réelle inconnue',3000],['Imbattable',3100]].map(([n,e])=>`${n}, Elo estimé ${e}`)",1)
r("function pageJ(){",open('studio/pendule.js').read()+"function pageJ(){")
r("${[['Adversaires',b=>b.l<8]","${pdChoix()}<p class=\"foot\">15 + 10 : dix secondes de plus à chaque coup. Avec la pendule, on ne reprend pas ses coups. Elle s'arrête si tu quittes la partie.</p>${[['Adversaires',b=>b.l<8]")
r("'<p class=\"foot\">Ceux-là jouent avec Stockfish. Leur niveau Elo est celui des classements de moteurs, il ne correspond pas exactement à chess.com.</p>':''","'<p class=\"foot\">Ceux-là jouent avec Stockfish.</p>':'<p class=\"foot\">Leur Elo est une estimation, pas un classement Chess.com. Sous 1700, les écarts viennent de parties jouées entre eux.</p>'")
r(" jeuBind();odBind();cxBind();"," jeuBind();odBind();cxBind();pdBind();")
r("m:f?f.vars[A.from.n].mv.map(x=>x[0]):[]};A.from=null;","m:f?f.vars[A.from.n].mv.map(x=>x[0]):[],...pdNeuf()};A.from=null;")
i=h.index("function playB(){");j=h.index("/* ---- effet ressort en bout de page",i);b=h[i:j]
def q(a,c,n=1):
    global b
    assert b.count(a)==n,(a[:90],b.count(a));b=b.replace(a,c)
q("P.game={b:b.id,me:op,m:[]};save();T++;playB()","P.game={b:b.id,me:op,m:[],...pdDe(G)};save();T++;playB()",3)
q("B.flip=me=='b';B.init();","B.flip=me=='b';B.init();let tps=0;const PD=pdPose(G,{me,op,nom:esc(b.n),tour:()=>g.turn(),fini:()=>!!over,tombe:c=>{T++;busy=false;tps=1;over=xMat(g,c=='w'?'b':'w')?c==me?'l':'w':'n';done();draw()}});")
q("quit?'abandon':g.in_checkmate()?'mat':'nulle'","quit?'abandon':tps?'temps':g.in_checkmate()?'mat':'nulle'",2)
q("function done(){","function done(){PD.stop();")
q("function draw(){","function draw(){PD.va();")
q("${quit?'Partie abandonnée':","${quit?'Partie abandonnée':tps?over=='l'?'Ton temps est écoulé':over=='w'?'Gagné au temps !':'Temps écoulé, partie nulle':")
q("' Tu peux reprendre ton coup.'","(G.pd?'':' Tu peux reprendre ton coup.')")
q(":[['Reprendre',undo,'',busy||G.m.length<2],['Indice',hint,'',busy||!my],['Abandonner'",":[...(G.pd?[]:[['Reprendre',undo,'',busy||G.m.length<2],['Indice',hint,'',busy||!my]]),['Abandonner'")
h=h[:i]+b+h[j:]
r("'game',x=>ob(x)&&txt(x.b,20)","'game',x=>ob(x)&&(x.pd===undefined||ob(x.pd)&&int(x.pd.b,1,36e5)&&int(x.pd.i,0,6e4)&&ob(x.pd.t)&&['w','b'].every(k=>x.pd.t[k]>=0&&x.pd.t[k]<=72e5))&&txt(x.b,20)")
r("Bot très fort, pour rire.","Bot très fort, pour rire. Elo estimé 3000.",h.count("Bot très fort, pour rire."))
i=h.rindex('</style>\n<svg width');h=h[:i]+""".pdb{padding-top:10px}.pdb .xh{min-height:44px;padding-block:6px}
"""+h[i:]
open('studio/app.html','w').write(h)
