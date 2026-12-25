import re
exec(open('studio/logo.py').read().split('# cheval :')[0])
h=open('studio/app.html').read()
i=h.index('/* ouverture : le plan se trace');j=h.index("addEventListener('hashchange',()=>{if(skip)",i)
keep=h[i:j];k=keep.find('/* ==== premiere visite')
J=open('studio/nom.js').read()
for a,b in(('@@B@@',B),('@@M@@',M),('@@E@@',E+N)):J=J.replace(a,b)
h=h[:i]+J+(keep[k:] if k>=0 else '')+h[j:]
a="const go2=()=>{if($('#intro'))return setTimeout(go2,400);";assert h.count(a)==1
h=h.replace(a,"const go2=()=>{const I=$('#intro');if(I&&I.dataset.o)return setTimeout(go2,400);if(I&&A.lgu)setTimeout(()=>A.lgu(),0);")
i=h.index('<title>');j=h.index('</title>');h=h[:i]+'<title>Au trait'+h[j:]
i=h.index('claude:search" content="')+24;j=h.index('">',i)
m=h[i:j].replace("Atelier d'échecs","Au trait, application pour apprendre les échecs").replace("animation d'ouverture où le plan se trace","animation d'ouverture où un trait se tire, le cheval du logo se dessine dessus et devient le cavalier de l'accueil")
h=h[:i]+m+h[j:]
h=h.replace("Atelier d'échecs","Au trait")
i=h.index('</style>\n<svg width')
h=h[:i]+"""
@media(min-width:760px){.home .in{min-height:376px}}@media(max-width:359px){#list .cvb{height:244px;right:-22px}}
/* ===== ouverture ===== */
#intro.lg0{display:block;background:none!important;z-index:20}.lgb{position:absolute;inset:0;overflow:hidden}.lgc{position:absolute;inset:0;display:grid;place-content:center;justify-items:center;gap:6px}
#intro .lgm{position:static;height:min(44vh,340px);width:auto;margin:0 0 calc(-1*min(5.2vh,40px)) min(3.4vh,26px);overflow:visible}.lgx{transform-box:view-box;transform-origin:141px 318px}.lac{transform-box:fill-box;transform-origin:50% 50%}.so,.lat,.lac{opacity:0}.lgo{position:absolute;overflow:visible;transform-origin:0 0;opacity:0}.lgo path{fill:none;stroke:var(--za);stroke-width:3.5}.lgw i{display:inline-block;font-style:normal}.lgb>div{position:absolute;background:var(--zg)}.lgb u{position:absolute;inset:0;background:var(--za);opacity:0}.lgn{position:fixed;border-radius:999px;background:var(--za)}.lgn.b{box-shadow:0 14px 30px -14px #000}.lgt{fill:var(--za);transform-box:fill-box;transform-origin:50% 50%}
.lgw{font:800 clamp(52px,15vw,76px)/1 Gabarito,Figtree,sans-serif;letter-spacing:-.02em;color:#fff;white-space:nowrap;will-change:transform}
"""+h[i:]
open('studio/app.html','w').write(h)
