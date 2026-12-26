"""H1 : le bilan de partie, dans l'ecran de resultat."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function coachCard(){",open('studio/bilan-regles.js').read()+open('studio/bilan.js').read()+"function coachCard(){")
# les notes deja faites pendant la partie
r("if(ck&&!over){const loss=c0.s+ck.s","if(ck&&!over){biNote(G,G.m.length-1,f0,c0);biNote(G,G.m.length,f,ck);const loss=c0.s+ck.s")
r("if(G.ok)G.ok=G.ok.filter(e=>e.n<G.m.length);","if(G.ok)G.ok=G.ok.filter(e=>e.n<G.m.length);if(G.ev)G.ev=G.ev.filter(e=>e[0]<=G.m.length);")
r("G.m=[];G.g=[];load();","G.m=[];G.g=[];G.ev=[];load();")
# le resultat
r("(G.rp?'':over=='l'&&A.mo?jeuBien(G)+jeuErr(A.mo.e)+sortieTxt(b):over=='l'?jeuBien(G)+sortieTxt(b):A.mo?'<p>Un coup a fait basculer la partie. Tu veux le rejouer ?</p>':quit||G.m.length<8?'':'<p>Partie propre, rien à corriger.</p>')","(G.rp?'':'<div id=\"bil\"></div>'+(over=='l'?sortieTxt(b):''))")
r("$('#panel').innerHTML=h;$('#panel').scrollTop=0;\n  ctl(over=='l'&&!G.rp&&sortie2()","$('#panel').innerHTML=h;$('#panel').scrollTop=0;const cmd=()=>\n  ctl(over=='l'&&!G.rp&&sortie2()")
r("['Rejouer le moment clé',()=>go('moment'),'pri']]:over?[","['Trouve mieux',()=>go('moment'),'pri']]:over=='l'&&!G.rp?[['Terminer',()=>go('jouer')],['Revanche',()=>{P.game={b:b.id,me:op,m:[]};save();T++;playB()},'pri']]:over?[")
r("T++;over='l';quit=true;done();draw()}]])}\n","T++;over='l';quit=true;done();draw()}]]);cmd();if(over&&!G.rp&&G.m.length&&!G.vu){G.vu=1;bilan(G,b,over=='w'||over=='l'?over:'n',quit?'abandon':g.in_checkmate()?'mat':'nulle',cmd)}}\n")

r("journal('moment_reussi',{essais:miss+1,indice:hint>0});","journal('moment_reussi',{essais:miss+1,indice:hint>0});journal('bilan_corrige',{ok:true});")
r(":[['Terminer',()=>go('jouer')],[hint?'Montrer le coup':'Indice'",":[['Terminer',()=>{journal('bilan_corrige',{ok:false});go('jouer')}],[hint?'Montrer le coup':'Indice'")
r("(x.g===undefined||Array.isArray(x.g)&&","(x.ev===undefined||Array.isArray(x.ev)&&x.ev.length<=300&&x.ev.every(e=>Array.isArray(e)&&int(e[0],0,600)&&Number.isFinite(e[1])&&san(e[2])))&&(x.g===undefined||Array.isArray(x.g)&&")
i=h.rindex('</style>\n<svg width')
h=h[:i]+""".bip{font-size:19px;line-height:1.35;font-weight:600;margin:12px 0 0}#bil{display:grid;gap:12px}#bil:empty{display:none}#bil p{margin:0}.bic{position:relative;height:104px;margin:2px 6px;padding-block:6px}.bic>i,.bic u{display:block;height:92px;overflow:hidden}.bic svg{display:block;width:100%;height:92px}.bic path{fill:none;stroke:currentColor;stroke-width:2.6;stroke-linejoin:round;vector-effect:non-scaling-stroke}.bic .z{stroke-width:1;opacity:.4;stroke-dasharray:4 5}.bic small{position:absolute;left:0;font-size:12px;opacity:.75}.bic small:first-of-type{top:-6px}.bic small:last-of-type{bottom:-6px}
.bic>b{position:absolute;width:14px;height:14px;margin:-1px 0 0 -7px;border-radius:50%;background:var(--zx);box-shadow:0 0 0 3px var(--zq)}.bic>b.tournant,.bic>b.manque{border-radius:2px;transform:rotate(45deg)}.bic>b.beau{background:#dfa91f}.bic>b.la{box-shadow:0 0 0 3px var(--zq),0 0 0 6px var(--zx)}
.bim{display:grid;grid-template-columns:repeat(auto-fit,minmax(96px,1fr));gap:8px}.bim button{min-height:52px;padding:8px 10px;border-radius:12px;background:var(--z1);color:var(--zx);text-align:left;line-height:1.2}.bim b{display:block;font-size:14px}.bim small{font-size:13px;opacity:.8}.bim button[aria-pressed=true]{box-shadow:inset 0 0 0 2px var(--zx)}#bit:empty{display:none}#bil #bit b{display:inline;font-size:inherit}
"""+h[i:]
open('studio/app.html','w').write(h)
