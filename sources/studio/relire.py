"""Relire ses vraies parties : bilan complet, chaque coup explique, et les positions gardees en problemes."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function coachCard(){",open('studio/relire-regles.js').read()+open('studio/relire.js').read()+"function coachCard(){")
# les coups sont gardes avec la partie
r("const{m,...x}=R[0],I2=","const x=R[0],I2=")
r("Array.isArray(x.g)&&x.g.length>0&&x.g.length<=60&&x.g.every(e=>ob(e)&&/^[wb]$/.test(e.me)","Array.isArray(x.g)&&x.g.length>0&&x.g.length<=60&&x.g.every(e=>ob(e)&&(e.m===undefined||txt(e.m,6000)&&(e.m===''||e.m.split(' ').every(san)))&&(e.ev===undefined||e.m&&Array.isArray(e.ev)&&e.ev.length==e.m.split(' ').length+1&&e.ev.every(y=>Array.isArray(y)&&Number.isFinite(y[0])&&(y[1]===''||san(y[1]))))&&(e.br===undefined||Array.isArray(e.br)&&e.br.every(y=>int(y,0,600)))&&/^[wb]$/.test(e.me)")
# la liste des parties
r("`Ton adversaire en sort au coup ${(g.L.k>>1)+1} avec ${esc(fr(g.L.y))}.`):''}`}</small></span></div>`","`Ton adversaire en sort au coup ${(g.L.k>>1)+1} avec ${esc(fr(g.L.y))}.`):''}`}</small></span>${I.demo?'':rlLien(g)}</div>`")
r('<h2 class="sec">Tes parties</h2><div class="gm">${I.g.map','<h2 class="sec">Tes parties</h2>${I.demo?\'\':\'<p class="foot">Touche « Bilan » pour revoir une partie coup par coup.</p>\'}<div class="gm cxo rlp">${I.g.map')
# les positions gardees
r("x.t=='var'?x.n||'Fin de variante':'Moment clé'","x.t=='var'?x.n||'Fin de variante':x.n||'Moment clé'")
r("k=='mo'?'Moments clés'","k=='mo'?'Mes parties'")
r("""data-go="serie10">${s10Rep()?'Reprendre la série':'Série de 10'}</button>""","""data-go="serie10">${s10Rep()?'Reprendre la série':'Série de 10'}</button>${favN()?'<button class="act sec2" data-go="positions">Mes problèmes gardés</button>':''}""")
# les pages, la confidentialite
r("if(h=='importer')return pageI();","if(h=='importer')return pageI();if(h.startsWith('relire-'))return pageRl(h.slice(7));")
r("Seulement quand tu appuies sur « Analyser »,","Seulement quand tu appuies sur « Analyser » ou « Retrouver les coups »,")
r("Ton pseudo, le site et la liste des parties déjà lues restent sur cet appareil.","Ton pseudo, le site, tes parties et leurs bilans restent sur cet appareil.")
i=h.rindex('</style>\n<svg width')
h=h[:i]+""".gm.rlp>div{grid-template-columns:36px minmax(0,1fr) auto}.rlb{background:var(--line);width:100%}
.rlc{display:block;width:100%;text-align:inherit;color:inherit;border-radius:12px}.rlt{width:100%;border-collapse:collapse;font-size:16px}.rlt th,.rlt td{padding:7px 0;border-bottom:1px solid rgb(var(--zxr)/.12);text-align:right;font-variant-numeric:tabular-nums}.rlt th:first-child{text-align:left}.rlt thead th{font-size:14px;font-weight:600;opacity:.85}.rlt td{font-weight:700;width:72px}.rlt em{font-style:normal;font-weight:700;font-size:14px;padding:3px 9px;border-radius:7px}
.rll{display:grid;grid-template-columns:repeat(auto-fill,minmax(140px,1fr));gap:8px}.rll button{min-height:52px;padding:8px 12px;border-radius:12px;background:var(--z1);color:var(--zx);text-align:left;line-height:1.25}.rll b{display:block;font-size:15px}.rll span{font-size:14px;opacity:.85}
.rln i{font-style:normal;white-space:nowrap}.rln{display:flex;gap:7px;align-items:baseline;margin:0;font-size:15px;min-width:0}.rln b{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.rln span{margin-left:auto;font-weight:700;white-space:nowrap}#panel #rlg{margin:0;justify-self:start}
"""+h[i:]
open('studio/app.html','w').write(h)
