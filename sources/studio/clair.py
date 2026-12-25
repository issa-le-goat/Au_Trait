"""Mode clair : jetons de couleur separes (texte pose sur la page, encre des cartes), et le curseur avec la tour."""
import re,json,subprocess
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
j=h.index('</style>\n<svg width');i=h.rindex('<style>',0,j);c=h[i:j]
# --zx : texte sur la page ; --zq : encre, toujours sombre ; --zg ne sert plus qu'au fond
FIXE=re.compile(r'\.q0|\.q1|\.q4|\.gm i|\.bul \.id|\.joue|#cr\[|\.say b$|\.nxt|\.dn|\.fni button|#fid')
def regle(m):
    s,b=m.group(1),m.group(2);t=s.strip()
    b=b.replace('rgb(255 255 255/','rgb(var(--zxr)/')
    b=re.sub(r'(?<![-\w])(color|--ink|--btn|--bti-|border-left-color):var\(--zg\)',r'\1:var(--zq)',b)
    if not FIXE.search(t):
        b=re.sub(r'(?<![-\w])(color|--ink|outline-color):#fff\b',r'\1:var(--zx)',b)
        if re.search(r'\.hg|#fix0|\.pti',t):b=re.sub(r'(fill|stroke):#fff\b',r'\1:var(--zx)',b)
    if '--ink:var(--zq)' in b:b=b.replace('--bti:#fff','--bti:var(--zk)')
    if re.search(r'\.say b$|\.cont i::before$',t):b=b.replace('#fff','var(--zk)')
    if re.search(r'\.say b$|\.cont i$|\.pips \.s',t):b=b.replace('var(--zg)','var(--zq)')
    if '.obc' in t:b=b.replace('6px #fff','6px var(--zx)')
    return s+'{'+b+'}'
c=re.sub(r'([^{}]*)\{([^{}]*)\}',regle,c)
h=h[:i]+c+h[j:]
PAL={}
for n,cl,b in re.findall(r'^\.(\w+)(\.cl)?\{([^}]*)\}',open('couleurs.css').read(),re.M):
    v=dict(re.findall(r'--(\w+):\s*(#[0-9a-fA-F]{6})\b',b));assert {'c60','c30','c10'}<=set(v),f'couleurs.css, {n} : il manque une couleur'
    PAL[n+(cl and '.cl')]=[v[k].lower() for k in('c60','c30','c10')]+([v['lueur'].lower()] if 'lueur' in v else [])
    if cl and 'reussite' in v:PAL[n+'.cl']=(PAL[n+'.cl']+[None])[:4]+[v['reussite'].lower()]
BASE=''.join(f":root{'.cl' if i else ''}{{--c60:{t[0]};--c30:{t[1]};--c10:{t[2]}}}\n" for i,t in enumerate((PAL['bleu'],PAL['bleu.cl'])))
JS=open('studio/clair.js').read().replace('@@J',json.dumps({k[:-3]:t for k,t in PAL.items() if k.endswith('.cl')}))
def theme(m):
    t=PAL.pop(m.group(1));assert m.group(1)+'.cl' in PAL,m.group(1)
    q=m.group(3).split(',')  # surface propre au theme, gardee telle quelle
    return f"['{m.group(1)}','{m.group(2)}',"+','.join(f"'{x}'" for x in t[:3])+(f",'{t[3]}'" if len(t)>3 else ',null' if len(q)>4 else '')+(','+q[4] if len(q)>4 else '')+']'
a=h.index('const THS=[[');b=h.index(']];',a)+3;h=h[:a]+re.sub(r"\['(\w+)','([^']+)',([^\]]*)\]",theme,h[a:b])+h[b:];assert not [k for k in PAL if not k.endswith('.cl')],PAL
# l'ancien calcul disparait : une seule table, pour le CSS et pour le secours
k=h.index("function derive(a,b,c,g,s){");m=h.index("const thOf=",k);h=h[:k]+h[m:]
r("const thOf=t=>okT(t)?t:","const thOf=t=>Array.isArray(t)?t:")
r("Object.entries(derive(...thOf(t)))","Object.entries(teinte(t))")
r("function setTh(){const d=derive(...thOf(P.th));for(const k in d)document.documentElement.style.setProperty('--'+k,d[k]);",JS+"let thK=[];function setTh(){const d=derive(...thOf(P.th)),D=teinteR(P.th),st=document.documentElement.style;thK.forEach(k=>st.removeProperty('--'+k));thK=Object.keys(D);for(const k of thK)st.setProperty('--'+k,D[k]);document.documentElement.classList.toggle('cl',!!P.cl);")
r("if(m)m.content=d.zg","if(m)m.content=P.cl?palette(P.th,1).d.zg:d.zg")
r('<button class="it" data-th=','<button class="it tm" data-th=')
r("function pageTh(){",open('studio/clair2.js').read()+"function pageTh(){")
r('''<button class="back" data-go="profil">‹ Profil</button>','aP')+`</div></header><div class="g"><div class="in">''','''<button class="back" data-go="profil">‹ Profil</button>','aP')+`</div></header><div class="g"><div class="in"><div class="tml"><span><b class="tmx">${P.cl?'Mode clair':'Mode sombre'}</b><small>Touche la tour pour changer.</small></span>${tour()}</div>''')
r('list(\'ouvertures\',top_("Au trait",','list(\'ouvertures\',trTop(top_)("Au trait",')
r("'sem','nc'])if","'sem','nc','cl'])if");r("un('nc',x=>int(x,0,1));","un('nc',x=>int(x,0,1));un('cl',x=>int(x,0,1));")
r("g('#fff','3')","g('var(--zx)','3')")
# le CSS des melanges vient de la table de clair.js
o=json.loads(subprocess.run(['node','-e',JS[:JS.index('/*FIN*/')]+';console.log(JSON.stringify([MEL,MELS,MELC]))'],capture_output=True,text=True,check=True).stdout)
v=lambda n:n if n[0]=='#' else f'var(--{n})'
css=lambda T:';'.join(f"--{n}:"+(v(x[0]) if len(x)<2 else f"color-mix(in srgb,{v(x[0])},{v(x[1])} {x[2]}%)") for n,x in T.items())
c=h[h.rindex('<style>',0,h.rindex('</style>\n<svg width')):h.rindex('</style>\n<svg width')];a=re.search(r'\n:root\{--zg:[^}]*\}\n',c);assert a
h=h.replace(a.group(0),"""
"""+BASE+"""/* tout le reste en est un melange */
:root,.tm{--zx:#fff;--zi:#fff;--zw:#ffc933;--zwi:#13234a;"""+css({**o[0],**o[1]})+"""}
:root.cl,.cl .tm{--zx:var(--c30);"""+css(o[2])+"""}
""",1)
i=h.rindex('</style>\n<svg width')
h=h[:i]+""":root{--zxr:255 255 255}:root.cl{--zxr:17 18 23}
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
#list .tcs .tm .st{color:var(--zt)}#list .tcs .tm h3{color:var(--zq)}
/* le jour */
.cl :is(.th svg,.it.th svg){--bf:#2a2e39;--bo:#dfe5eb}
.cl :is(.cof,#emp){--zx:#fff;--zxr:255 255 255;--zs:#cfd9ea;--zl:#a9c6ff;--zg:var(--c30);--z1:color-mix(in srgb,var(--c30) 82%,#fff)}
.cl body #pose,.cl body #pose :is(small,.nn),.cl body :is(#bkc,#cuc) :is(small,.nn){color:var(--zx)}.cl #play .bar p{color:var(--zs)}
.cl body #dw button:is(:hover,:active,:focus-visible),.cl body #dw button:is(:hover,:active,:focus-visible) :is(b,small,em){color:var(--zi)}
.cl body :is(.pil button:not([aria-current],[data-on]),.qs small,.qs p,.sh input::placeholder,#dw button:not(:hover,:active,:focus-visible) small){color:var(--zx)}
.cl :is(.top .art,.crew .rl,.nxt .rl){--ls:var(--zx)}
:root.cl,:root.cl[data-theme],.cl body{color-scheme:light}
.cl :is(.xpt b,.fxp p b,.gg,.good,#panel h2.good,.gag #obh,#ob.gag p b){display:inline-block;padding:2px 10px;border-radius:10px;background:var(--zw);color:var(--zwi);width:fit-content;justify-self:start}.cl .gg{justify-self:center}
.cl :is(.xpt i,.fxp i,.seb i),.cl .xpb,.cl #list .top .xpb{background:rgb(var(--zxr)/.62)}.cl .seb u{background:rgb(255 255 255/.5)}
.cl :is(.lgx,.lgm,.tcp svg){--ls:var(--zx)}.cl .smr .f{box-shadow:0 0 0 1.5px var(--zx)}
.cl :is(.fni button,#fid){background:var(--zk);color:var(--zq)}
.cl body #tabs>*{box-shadow:0 14px 30px -14px rgb(var(--zxr)/.55),inset 0 0 0 1px rgb(var(--zxr)/.12)}
"""+h[i:]
open('studio/app.html','w').write(h)
