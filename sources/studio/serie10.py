"""T2 : la serie de 10, au doigt."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function coachCard(){",open('studio/serie10.js').read()+"function coachCard(){")
r("if(h=='seance')return pageSea();","if(h=='seance')return pageSea();if(h=='serie10')return pageDix();")
r('''<button class="act" id="mix">Problème à mon niveau</button>''','''<button class="act" data-go="serie10">${s10Rep()?'Reprendre la série':'Série de 10'}</button><button class="act sec2" id="mix">Un problème à mon niveau</button>''')
r("'sem','nc','cl','txt','rap'])if","'sem','nc','cl','txt','rap','s10','pas10'])if")
r("un('ser',serVal);","un('ser',serVal);un('s10',x=>ob(x)&&hJ(x.d)&&int(x.n,1,999)&&Array.isArray(x.l)&&x.l.length<=10&&x.l.every(y=>Array.isArray(y)&&txt(y[0],80)&&/^[nfp]$/.test(y[1]))&&int(x.i,0,10)&&Array.isArray(x.r)&&x.r.length<=10&&x.r.every(y=>int(y,0,2))&&(x.c===undefined||ob(x.c)&&txt(x.c.k,80)&&txt(x.c.f,100)&&new Chess().load(x.c.f)&&/^[wb]$/.test(x.c.s)&&(x.c.l===undefined||/^([a-h][1-8]){2}/.test(x.c.l)))&&(x.e===undefined||ob(x.e)&&txt(x.e.k,80)&&['n','m','h'].every(k=>int(x.e[k],0,999))));un('pas10',x=>Array.isArray(x)&&x.length<=30&&x.every(y=>txt(y,80)));")
r("$('#play').classList.toggle('pt',","$('#play').classList.remove('s10');$('#play').classList.toggle('pt',")
i=h.rindex('</style>\n<svg width')
h=h[:i]+"""#play.s10{overflow:hidden}.s10 .main{position:relative;will-change:transform}.s10 .main.part{position:absolute;left:0;right:0;bottom:0;top:auto;height:calc(100% - var(--sat,env(safe-area-inset-top,0px)) - 60px);pointer-events:none}.sw10,.sw10 *{touch-action:none}.sw10{user-select:none;-webkit-user-select:none}.s10p{display:flex;gap:5px;padding:12px 0 2px;width:100%}.s10p i{flex:1;height:5px;border-radius:3px;background:rgb(var(--zxr)/.16)}.s10p .fa{background:rgb(var(--zxr)/.75)}.s10p .pa{background:none;box-shadow:inset 0 0 0 1px rgb(var(--zxr)/.5)}.s10p .ici{outline:2px solid var(--za);outline-offset:1px}.s10t{font-size:19px;font-weight:700;line-height:1.3;margin:0}.s10t small{display:block;font-size:14px;font-weight:500;opacity:.75;margin-top:6px}.s10 .bar h1:focus{outline:none}.s10g{margin:0;font-size:15px;opacity:.75}.s10x{font-weight:700;color:var(--zw);margin:0}.cl .s10x{color:var(--reussite,var(--zx))}.s10 #moves{display:block;padding-top:0;border:0;background:none;min-height:0;overflow:visible}.s10f .cont{margin:14px 0}.s10f>p{font-size:17px}
"""+h[i:]
open('studio/app.html','w').write(h)
