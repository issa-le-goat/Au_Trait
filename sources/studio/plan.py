import re
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:80],h.count(a));h=h.replace(a,b)
i=h.index("/* ouverture : un saut de cavalier");j=h.index("addEventListener('hashchange',()=>{if(skip)",i)
h=h[:i]+open('studio/plan.js').read()+h[j:]
i=h.index('function homeO(){');j=h.index("'aM','home')",i);h=h[:j]+"'aM','home').replace(/<div class=\"fl\"><\\/div><svg class=\"art\".*?<\\/svg>/s,cvHome)"+h[j+len("'aM','home')"):]
i=h.index("Apprends chaque coup, et pourquoi on le joue.',",h.index('function homeO(){'));h=h[:i-1]+"cvT(P.xp)"+h[i+len("Apprends chaque coup, et pourquoi on le joue.'"):]
r("avec un cavalier blanc,","avec un cavalier tracé comme un plan d'architecte, qui se dessine un peu plus à chaque niveau,")
r("animation d'ouverture avec un saut de cavalier","animation d'ouverture où le plan se trace")
i=h.index("</style>\n<svg width")
G="linear-gradient(rgb(125 176 255/.1) 1px,transparent 1px) 0 0/100% 22px,linear-gradient(90deg,rgb(125 176 255/.1) 1px,transparent 1px) 0 0/22px 100%"
h=h[:i]+"""
/* plan du cavalier */
#list .home{background:radial-gradient(min(380px,88vw) 300px at 88%% 0,#17275a,transparent),#111217}.home::before,#intro.pl0::before,#cvo::before{content:"";position:absolute;inset:0;z-index:-2;pointer-events:none;-webkit-mask:conic-gradient(#000 25%%,transparent 0 50%%,#000 0 75%%,transparent 0) 100%% 0/216px 216px;mask:conic-gradient(#000 25%%,transparent 0 50%%,#000 0 75%%,transparent 0) 100%% 0/216px 216px;background:radial-gradient(min(400px,92vw) 330px at 88%% 0,#3f78ff,#1c3f9c 40%%,#101d42 68%%,transparent 100%%)}#list .home::after{content:"";position:absolute;inset:auto 0 0;height:30%%;z-index:-1;background:linear-gradient(transparent,#111217);pointer-events:none}
.cvb{position:absolute;right:-18px;bottom:62px;height:288px;padding:0;transition:transform .15s var(--e)}.cvb:active{transform:scale(.97)}.cvb .cav{height:100%%;width:auto;display:block}.home p{max-width:46%%}
.cav{overflow:visible}.cav .cg{stroke:rgb(125 176 255/.42)}.cav .cg path{stroke-dasharray:none}.cav .gh{stroke:rgb(200 215 240/.5);stroke-width:1.3;stroke-dasharray:4 5}.cav .ct path{stroke:rgb(125 176 255/.7);stroke-width:1}.cav .ct text{fill:#9fc2ff;font:600 11px Figtree,sans-serif;text-anchor:middle}
@keyframes dr{from{stroke-dasharray:0 2;opacity:0}8%%{opacity:1}}.cav .dr{animation:dr .55s cubic-bezier(.4,0,.2,1) var(--w) backwards}@keyframes fdw{from{opacity:0}}.cav .fd{animation:fdw .4s var(--w) backwards}
#intro.pl0{display:grid;grid-template-columns:none;place-items:center;background:#111217!important;isolation:isolate}#intro.pl0 .cav{position:static;height:min(52dvh,430px);width:auto;display:block;margin:auto;filter:none}#intro.pl0 p{position:static;margin-top:22px;color:#fff;animation:up .4s var(--e) .35s backwards}
#intro .an .cg :is(path,circle){stroke-dasharray:1.01;animation:cgd .7s ease-out backwards}@keyframes cgd{from{stroke-dashoffset:1.01}}
#cvo{position:fixed;inset:0;z-index:25;isolation:isolate;background:#111217;color:#fff;display:grid;grid-template-rows:minmax(0,1fr) auto;gap:14px;padding:calc(env(safe-area-inset-top,0px) + 58px) max(6vw,20px) calc(env(safe-area-inset-bottom,0px) + 26px);animation:fdi .2s}#cvo .cvd{min-height:0;display:grid;place-items:center}#cvo .cav{height:100%%;width:auto;max-width:100%%;min-height:0}#cvo .tx{width:min(520px,100%%);margin:auto}#cvo h2{font-size:30px;font-weight:800}#cvo p{margin:6px 0 14px;color:#ccd4de;font-size:17px;min-height:3em}#cvo label{font-weight:600}#cvo input{display:block;width:100%%;height:44px;accent-color:#1f6bff}#cvo .xx{position:absolute;right:max(4vw,12px);top:calc(env(safe-area-inset-top,0px) + 10px);width:48px;height:48px;padding:0}#cvo .xx svg{width:28px;height:28px;margin:auto;display:block;fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round}
@media(max-width:759px){.cvb .r2{display:none}}@media(min-width:760px){.home::before{background:radial-gradient(760px 420px at 88%% 0,#3f78ff,#1c3f9c 38%%,#101d42 66%%,transparent 100%%)!important}}#cvo::before,#intro.pl0::before{background:radial-gradient(110vw 62dvh at 85%% 0,#3f78ff,#1c3f9c 38%%,#101d42 66%%,transparent 100%%)}
@media(min-width:760px){.home .in{min-height:350px}.cvb{right:4%%;height:330px}.home p{max-width:40ch}}
"""%()+h[i:]
open('studio/app.html','w').write(h)
