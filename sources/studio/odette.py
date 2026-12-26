"""H5 : Mamie Odette, un defi a raconter."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function coachCard(){",open('studio/odette.js').read()+"function coachCard(){")
r("if(h=='premiere')return pagePr();","if(h=='odette')return pageOd();if(h=='premiere')return pagePr();")
r("const face=(b,m='ok')=>b.id=='kavi'?kavi(m,'in'):","const face=(b,m='ok')=>b.id=='kavi'?kavi(m,'in'):b.id=='odette'?odFace():")
r("xBots=()=>bots().filter(b=>b.id!='perso')","xBots=()=>bots().filter(b=>b.id!='perso'&&!OD(b))")
# Jouer : sa carte a part
r("${bots().filter(ff).map(b=>","${bots().filter(b=>ff(b)&&!OD(b)).map(b=>")
r("${f?`<p class=\"trap\" style=\"margin-top:20px\">Position de départ","${f||P.lvl===0?'':odCarte()}${f?`<p class=\"trap\" style=\"margin-top:20px\">Position de départ")
r("<p class=\"foot\">Stockfish 10, version","${!f&&P.lvl===0?odCarte():''}<p class=\"foot\">Stockfish 10, version")
r("jeuBind();if(G)$('#res')","jeuBind();odBind();if(G)$('#res')")
# la partie
r("if(!G.rp)btNote(b.id,over=='w'?1:over=='l'?0:.5,help>2);","if(OD(b)&&!G.rp)odFin(G,over,quit);else if(!G.rp)btNote(b.id,over=='w'?1:over=='l'?0:.5,help>2);")
r("d:today(),p:pi};P.em=","d:today(),p:pi};if(A.od)A.od.p=pi;P.em=")
r("h=`<h2 class=\"${over=='w'?'good':''}\">${quit?'Partie abandonnée':T[over]}</h2>`+row(face(b,over=='l'?'yes':'ok'),","h=OD(b)&&!G.rp?odTexte(b):`<h2 class=\"${over=='w'?'good':''}\">${quit?'Partie abandonnée':T[over]}</h2>`+row(face(b,over=='l'?'yes':'ok'),")
r("(over=='l'?sortieTxt(b):''))","(over=='l'&&!OD(b)?sortieTxt(b):''))")
r("$('#panel').scrollTop=0;const cmd=()=>\n  ctl(over=='l'&&!G.rp&&sortie2()","$('#panel').scrollTop=0;if($('#ods'))$('#ods').onclick=odPartage;const cmd=()=>\n  ctl(over&&OD(b)&&!G.rp?[['Terminer',()=>go('jouer')],...(A.mo&&over!='w'?[['Comprendre une erreur',()=>go('moment')]]:[]),['Encore une',()=>{P.game={b:b.id,me:op,m:[]};save();journal('odette_debut',{source:'encore'});T++;playB()},'pri']]:over=='l'&&!G.rp&&sortie2()")
r("row(face(b),esc(said||(busy?'…':'À toi.')))","row(OD(b)?odFace(busy):face(b),esc(said||(busy?'…':'À toi.')))")
r("async function hint(){if(busy)return;help++;","async function hint(){if(busy)return;help++;G.he=1;")
r("busy=false;help++;G.m.pop();","busy=false;help++;G.he=1;G.m.pop();")
r("un('ser',serVal);","un('ser',serVal);un('od',x=>ob(x)&&['r','n','v'].every(k=>x[k]===undefined||int(x[k],0,9999))&&(x.d===undefined||hJ(x.d)));")
r("gouFusion(R);","gouFusion(R);if(R.od){const a=P.od||{},b=R.od,m=(b.r||0)>(a.r||0)?b:a;P.od={...b,...a,...(m.r?{r:m.r}:{}),...(m.d?{d:m.d}:{}),n:Math.max(a.n||0,b.n||0),v:Math.max(a.v||0,b.v||0)}}")
i=h.rindex('</style>\n<svg width')
h=h[:i]+""".odc{display:grid;grid-template-columns:112px minmax(0,1fr);gap:18px;align-items:center;width:100%;margin-top:14px;padding:16px 18px;border-radius:22px;background:var(--z1);color:var(--zx);text-align:left}.odc .odi{display:block;width:112px;height:112px}.odc b{display:block;font:800 25px/1.1 Gabarito,Figtree,sans-serif}.odc i{display:block;font-style:normal;font-size:17px;margin-top:4px}.odc small{display:block;font-size:14px;margin-top:5px;opacity:.85}
.odg1,.odg2{transform-box:view-box}.odg1{transform-origin:20px 35px}.odg2{transform-origin:28px 35px}.odp .odg1{animation:odt .5s ease-in-out infinite alternate}.odp .odg2{animation:odt .5s ease-in-out -.5s infinite alternate-reverse}@keyframes odt{from{transform:rotate(-7deg)}to{transform:rotate(7deg)}}@media(prefers-reduced-motion:reduce){.odp .odg1,.odp .odg2{animation:none}}
.odq{display:grid;gap:8px}.odq p{margin:0}
"""+h[i:]
open('studio/app.html','w').write(h)
