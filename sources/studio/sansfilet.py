"""Sans filet : une partie contre un bot avec pendule, sans indice, sans reprise et sans un mot du coach. Le bilan s'ouvre a la fin. P.sf 1 : reglage ; P.game.sf 1 : la partie."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("pdNeuf=()=>pdDe({pd:P.pd?{b:P.pd*6e4,i:P.pd==15?1e4:0}:null}),pdDe=G=>G.pd?{pd:{b:G.pd.b,i:G.pd.i,t:{w:G.pd.b,b:G.pd.b}}}:{},",
"/* sans pendule choisie, « Sans filet » prend 10 minutes */\npdNeuf=()=>{const m=P.pd||(P.sf?10:0);return pdDe({sf:P.sf,pd:m?{b:m*6e4,i:m==15?1e4:0}:null})},pdDe=G=>G.pd?{pd:{b:G.pd.b,i:G.pd.i,t:{w:G.pd.b,b:G.pd.b}},...(G.sf?{sf:1}:{})}:{},\nsfChoix=()=>`<h2 class=\"sec\">Sans filet</h2><p class=\"foot\">Comme une vraie partie : la pendule, aucun indice, aucune reprise, et Kavi se tait. Le bilan s'ouvre à la fin.</p><div class=\"chips\" id=\"sfc\" role=\"group\" aria-label=\"Sans filet\">${[[0,'Non'],[1,'Oui']].map(([v,t])=>`<button data-v=\"${v}\" aria-pressed=\"${v==(P.sf?1:0)}\">${t}</button>`).join('')}</div><p class=\"foot\" id=\"sfd\" role=\"status\">${sfDit()}</p>`,sfDit=()=>P.sf?`Choisis ton adversaire. ${P.pd?'':'Sans pendule choisie, tu as 10 minutes.'}`:'',\n")
r("P.pd=+b.dataset.v;save();document.querySelectorAll('#pdc button').forEach(x=>x.setAttribute('aria-pressed',x==b))}};","P.pd=+b.dataset.v;save();document.querySelectorAll('#pdc button').forEach(x=>x.setAttribute('aria-pressed',x==b));if($('#sfd'))$('#sfd').textContent=sfDit()};if($('#sfc'))$('#sfc').onclick=e=>{const b=e.target.closest('[data-v]');if(!b)return;P.sf=+b.dataset.v;save();document.querySelectorAll('#sfc button').forEach(x=>x.setAttribute('aria-pressed',x==b));$('#sfd').textContent=sfDit()}};")
r("Elle s'arrête si tu quittes la partie.</p>${[['Adversaires'","Elle s'arrête si tu quittes la partie.</p>${sfChoix()}${[['Adversaires'")
i=h.index("function playB(){");j=h.index("/* ---- effet ressort en bout de page",i);b=h[i:j]
def q(a,c,n=1):
    global b
    assert b.count(a)==n,(a[:90],b.count(a));b=b.replace(a,c)
q("shell(esc(b.n),LNM[b.l],'jouer')","shell(esc(b.n),G.sf?'Sans filet':LNM[b.l],'jouer')")
q("const tais=cchG()&&","const tais=G.sf||cchG()&&")
q("const kt=ht?","const kt=G.sf?'':ht?")
q("${OD(b)?'':`<button class=\"txj\"","${OD(b)||G.sf?'':`<button class=\"txj\"")
q("const finL=()=>{if(!debutant()","const finL=()=>{if(G.sf||!debutant()")
q("qf!=G.m.length&&G.m.length>1&&qnPose","!G.sf&&qf!=G.m.length&&G.m.length>1&&qnPose")
q("if(warn&&!G.pd)cj=","if(warn&&!G.pd&&!G.sf)cj=")
# en parties normales, « Tu es en echec » aide : ici, l'echiquier suffit
q("g.in_check()&&my?'Tu es en échec.':''","g.in_check()&&my&&!G.sf?'Tu es en échec.':''")
h=h[:i]+b+h[j:]
r("'game',x=>ob(x)&&(x.pd===undefined","'game',x=>ob(x)&&(x.sf===undefined||x.sf===1)&&(x.pd===undefined")
r("un('hb',x=>","un('sf',x=>int(x,0,1));un('hb',x=>")
r("'pvu','hb','cch','kv',","'pvu','hb','sf','cch','kv',")
r("['jour','Mon habitude de la semaine',","['jouer','Sans filet, comme une vraie partie','Jouer','wK'],['jour','Mon habitude de la semaine',")
open('studio/app.html','w').write(h)
