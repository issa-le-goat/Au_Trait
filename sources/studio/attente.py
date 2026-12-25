"""T6 : zero attente."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function coachCard(){",open('studio/attente.js').read()+"function coachCard(){")
r("const mix=(d=0)=>{const p=mixPick(d);","const mix=(d=0)=>{const p=suivant(d)||mixPick(d);")
r("const Q=A.ch,rz0=","const Q=A.ch;if(A.mix)avance(p.k);const rz0=")
# le son se prepare juste apres la reponse a l'appui, plus pendant
r("addEventListener('pointerdown',sWake,{capture:true,passive:true});","addEventListener('pointerdown',()=>requestAnimationFrame(()=>setTimeout(sWake)),{capture:true,passive:true});addEventListener('pointerup',sWake,{capture:true,passive:true});")
# le bot repond plus vite
r("const w=750-(Date.now()-t0);","const w=450-(Date.now()-t0);")
# chargements : meme place, forme grise, Annuler
r("list('problemes',top_('Problèmes','Chargement des problèmes…','','aQ')+'</div></header>')","(list('problemes',top_('Problèmes','Chargement des problèmes…','','aQ')+'</div></header><div class=\"g\"><div class=\"in\" id=\"grz\"></div></div>'),grise('#grz',()=>go('ouvertures')))")
r("top_('Série de 10','Je prépare ta série…','','aQ')+'</div></header>')","top_('Série de 10','Je prépare ta série…','','aQ')+'</div></header><div class=\"g\"><div class=\"in\" id=\"grz\"></div></div>'),grise('#grz',()=>go('ouvertures'))",1)
r("ready=true}).catch(()=>{failed=true}).then(()=>{jbPret();","ready=true}).catch(()=>{failed=true}).then(()=>{if(A.at&&A.at.t==T)attente('problemes',A.at.t0);jbPret();")
r("try{r=await askSF({fen:f,...L})}","A.lg=setTimeout(()=>{if(t==T&&!$('#sfx')){$('#panel').insertAdjacentHTML('beforeend','<button class=\"act sec2\" id=\"sfx\">Annuler</button>');$('#sfx').onclick=()=>go('jouer')}},3000);try{r=await askSF({fen:f,...L})}")
r("async function reply(t){const f=g.fen(),","async function reply(t){const pt0=performance.now(),f=g.fen(),")
r("if(!r)r=await ask({fen:f,...(L.sf?LVL[7]:L),h:hs()});","if(L.sf){clearTimeout(A.lg);if(t==T)$('#sfx')?.remove()}if(!r)r=await ask({fen:f,...(L.sf?LVL[7]:L),h:hs()});attente('bot',pt0);")
i=h.rindex('</style>\n<svg width')
h=h[:i]+""".gris{width:min(100%,46dvh,420px);aspect-ratio:1;border-radius:10px;background:rgb(var(--zxr)/.12);margin:20px 0}
"""+h[i:]
open('studio/app.html','w').write(h)
