"""Mode clair : jetons de couleur separes (texte pose sur la page, encre des cartes), et le curseur avec la tour."""
import re,json,subprocess
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
j=h.index('</style>\n<svg width');i=h.rindex('<style>',0,j);c=h[i:j]
# --zx : texte sur la page ; --zq : encre, toujours sombre ; --zg ne sert plus qu'au fond
FIXE=re.compile(r'\.q0|\.q1|\.q4|\.gm i|\.bul \.id|\.joue|#cr\[|\.say b$|\.nxt|\.dn|\.fni button|#fid|\.tcp')
def regle(m):
    s,b=m.group(1),m.group(2);t=s.strip()
    b=b.replace('rgb(255 255 255/','rgb(var(--zxr)/')
    b=re.sub(r'(?<![-\w])(color|--ink|--btn|--bti-|border-left-color):var\(--zg\)',r'\1:var(--zq)',b)
    if not FIXE.search(t):
        b=re.sub(r'(?<![-\w])(color|--ink|outline-color):#fff\b',r'\1:var(--zx)',b)
        if re.search(r'\.hg|#fix0|\.pti',t):b=re.sub(r'(fill|stroke):#fff\b',r'\1:var(--zx)',b)
    if re.search(r'\.say b$|\.cont i$|\.pips \.s',t):b=b.replace('var(--zg)','var(--zq)')
    if '.obc' in t:b=b.replace('6px #fff','6px var(--zx)')
    return s+'{'+b+'}'
c=re.sub(r'([^{}]*)\{([^{}]*)\}',regle,c)
h=h[:i]+c+h[j:]
r("const THS=[[",open('studio/clair.js').read()+"const THS=[[")
r("Object.entries(derive(...thOf(t)))","Object.entries(teinte(t))")
r("function setTh(){const d=derive(...thOf(P.th));for(const k in d)document.documentElement.style.setProperty('--'+k,d[k]);","function setTh(){const d=derive(...thOf(P.th)),D=teinte(P.th);for(const k in D)document.documentElement.style.setProperty('--'+k,D[k]);document.documentElement.classList.toggle('cl',!!P.cl);")
r("if(m)m.content=d.zg","if(m)m.content=D.zg")
r("function pageTh(){",open('studio/clair2.js').read()+"function pageTh(){")
r('''<button class="back" data-go="profil">‹ Profil</button>','aP')+`</div></header><div class="g"><div class="in">''','''<button class="back" data-go="profil">‹ Profil</button>','aP')+`</div></header><div class="g"><div class="in"><div class="tml"><span><b class="tmx">${P.cl?'Mode clair':'Mode sombre'}</b><small>Touche la tour pour changer.</small></span>${tour()}</div>''')
r('list(\'ouvertures\',top_("Au trait",','list(\'ouvertures\',trTop(top_)("Au trait",')
r("'sem','nc'])if","'sem','nc','cl'])if");r("un('nc',x=>int(x,0,1));","un('nc',x=>int(x,0,1));un('cl',x=>int(x,0,1));")
r("g('#fff','3')","g('var(--zx)','3')")
# valeurs de depart
i=h.rindex('</style>\n<svg width')
h=h[:i]+""":root{--zx:#fff;--zxr:255 255 255;--zq:#111217}
.tour{position:relative;display:block;flex:none;width:98px;height:50px;padding:0;border-radius:14px;box-shadow:0 0 0 1px rgb(var(--zxr)/.3);-webkit-tap-highlight-color:transparent}.tour:focus-visible{outline:3px solid var(--zx);outline-offset:3px}
.tour>i{position:absolute;top:1px;width:48px;height:48px;background:var(--zn)}.tour .ca{left:1px;border-radius:13px 0 0 13px}.tour .cb{left:49px;border-radius:0 13px 13px 0;background:var(--zm)}
.tour span{position:absolute;left:3px;top:0;width:44px;height:46px;transform-origin:50% 96%;pointer-events:none}.tour svg{position:absolute;inset:0;width:44px;height:46px;--wf:#fff;--wo:#14161c;--bf:#1d2029;--bo:#0b0c10}
.tour[aria-checked=true] .tr0{left:51px}
.tour .tr0 .b,.tour .rn .n,.tour[aria-checked=true] .tr0 .n,.tour[aria-checked=true] .rn .b{opacity:0}.tour[aria-checked=true] .tr0 .b,.tour[aria-checked=true] .rn .n{opacity:1}
.tour .trc{left:1px;top:1px;width:96px;height:48px;overflow:hidden;border-radius:13px}.tour .rn{left:50px;top:-1px}.tour[aria-checked=true] .rn{left:2px}.tour .pr{top:0;z-index:0}.tour .tr0{z-index:2}
.tour :is(.trw,.tre){opacity:0}.tour .trw{position:absolute;top:22px;width:60px;height:46px;margin-left:-30px;border-radius:50%;border:3px solid var(--zx);z-index:1;pointer-events:none}.tour .tre{position:absolute;top:36px;width:8px;height:8px;margin-left:-4px;border-radius:2px;border:1px solid;z-index:3;pointer-events:none}
.top>.tour{position:absolute;z-index:3;right:max(16px,env(safe-area-inset-right,0px));top:calc(var(--sat,env(safe-area-inset-top,0px)) + 18px)}
.tml{display:flex;align-items:center;justify-content:space-between;gap:16px;margin:18px 0 20px}.tml b{display:block;font:700 20px/1.2 Gabarito,Figtree,sans-serif}.tml small{display:block;margin-top:2px;font-size:14px;color:var(--zs)}
.fdt::view-transition-old(root),.fdt::view-transition-new(root){animation-duration:.34s;animation-timing-function:linear}.fdt::view-transition-old(tour){display:none}.fdt::view-transition-new(tour){animation:none;opacity:1}.fdt::view-transition-group(tour){animation:none}
/* le jour */
.cl :is(.cof,#emp){--zx:#fff;--zxr:255 255 255;--zs:#cfd9ea;--zl:#a9c6ff;--zg:var(--zq);--z1:color-mix(in srgb,var(--zq) 82%,#fff)}
.cl body #pose,.cl body #pose :is(small,.nn),.cl body :is(#bkc,#cuc) :is(small,.nn){color:var(--zx)}.cl #play .bar p{color:var(--zs)}
.cl body #dw button:is(:hover,:active,:focus-visible),.cl body #dw button:is(:hover,:active,:focus-visible) :is(b,small,em){color:var(--zi)}
.cl body :is(.pil button:not([aria-current],[data-on]),.qs small,.qs p,.sh input::placeholder,#dw button:not(:hover,:active,:focus-visible) small){color:var(--zx)}
.cl :is(.top .art,.crew .rl,.nxt .rl){--ls:var(--zq)}
:root.cl,:root.cl[data-theme],.cl body{color-scheme:light}
.cl :is(.xpt b,.fxp p b,.gg,.good,#panel h2.good,.gag #obh,#ob.gag p b){display:inline-block;padding:2px 10px;border-radius:10px;background:var(--zw);color:var(--zwi)}
.cl :is(.xpt i,.fxp i,.seb i),.cl .xpb,.cl #list .top .xpb{background:rgb(var(--zxr)/.62)}.cl .seb u{background:rgb(255 255 255/.5)}
.cl :is(.lgx,.lgm,.tcp svg){--ls:var(--zq)}.cl .smr .f{box-shadow:0 0 0 1.5px var(--zq)}
.cl :is(.fni button,#fid){background:var(--zq);color:#fff}
.cl :is(.act.sec2,#list .act.sec2,.chips [aria-pressed=true],#bkc .go,#pose .go,#cuc .go){box-shadow:inset 0 0 0 1.5px rgb(var(--zxr)/.3)}
.cl body #tabs>*{box-shadow:0 14px 30px -14px rgb(var(--zxr)/.55),inset 0 0 0 1px rgb(var(--zxr)/.12)}
"""+h[i:]
open('studio/app.html','w').write(h)
