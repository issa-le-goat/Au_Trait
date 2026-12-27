"""La presentation reprend l'accueil : meme damier, meme piece au meme endroit, et on choisit ses raccourcis a la fin."""
import re
h=open('studio/app.html').read()
i=h.index('const OBT=1;\nfunction onboard(');j=h.index("addEventListener('hashchange',()=>{if(skip){skip=false",i)
h=h[:i]+open('studio/accueillir.js').read()+h[j:]
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("rcV(P.imp.g.length,'partie lue','parties lues'):'Chess.com, Lichess'}","rcV(P.imp.g.length,'partie lue','parties lues'):cxOk()?'Lancer l\\'analyse':'Chess.com, Lichess'}")
i=h.rindex('</style>\n<svg width');css=h[:i]
fond=[x for x in re.findall(r'#list \.top::before\{(inset:-60vh[^}]*)\}',css)][-1]
d=re.search(r'(?m)^\.top\{(--d1:[^}]*?);--q:[^}]*\}',css).group(1);dl=re.search(r'\.cl \.top\{(--d1:[^}]*)\}',css).group(1)
R=lambda n:f'calc({n}px*var(--sq,1))'
h=css+"""/* presentation : l'entete de l'accueil, puis le contenu dessous */
#ob{display:block;overflow:hidden auto;overscroll-behavior:none;background:var(--zg)}.obe{"""+d+""";--q:clamp(58px,min(25vw,11.55vh),112px);position:relative;isolation:isolate;overflow-x:clip}.cl .obe{"""+dl+"""}.obe::before{content:"";position:absolute;z-index:-2;"""+fond+"""}
.obi{position:relative;max-width:1200px;margin:auto;height:calc(3*var(--q));padding:0 20px 20px;display:flex;flex-direction:column;justify-content:flex-end}.obe .obt{position:absolute;left:0;right:0;top:0;max-width:none;margin:0}.obt span{max-width:130px}.obe .obs{color:var(--zx)}
#ob #obh{max-width:calc(100% - 172px);font-size:clamp(24px,calc(var(--q)*.34),36px);line-height:1.08}.obk{position:absolute;z-index:-1;right:-6px;bottom:-15px;height:calc(var(--q)*2.975)}.obk .cav,.obr .cav{height:100%!important;width:auto;margin:0}
#ob .obm{max-width:560px;margin:0 auto;padding:14px 20px calc(env(safe-area-inset-bottom,0px) + 20px);max-height:none;overflow:visible}#ob .obm>p{margin-top:0;font-size:16px}#ob #obx{min-height:4.8em}.obb{width:min(100%,max(210px,100vh - 3*min(25vw,11.55vh) - 212px))!important;margin-top:4px}
.oba{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin-top:12px}.oba button{position:relative;display:flex;flex-direction:column;justify-content:space-between;gap:8px;min-height:88px;padding:11px;border-radius:"""+R(14)+""";background:var(--z1);color:var(--zx);text-align:left}.oba svg{width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:2.200;stroke-linecap:round;stroke-linejoin:round}.oba b{font-size:14px;line-height:1.2;overflow-wrap:anywhere}.oba em{position:absolute;top:8px;right:8px;width:24px;height:24px;border-radius:50%;border:2px solid currentColor;display:grid;place-items:center;font:700 13px/1 Figtree,sans-serif}.oba [aria-pressed=true]{background:var(--za);color:var(--zi)}.oba [aria-pressed=true] em{background:#fff;color:#111217;border-color:#fff}.oba [aria-pressed=false]{opacity:.82}.cl .oba [aria-pressed=false]{background:#eef2f8;opacity:1}#ob .obm>#obq{margin-top:10px;font-size:14px}#ob .obv{color:var(--zw)}.cl #ob .obv{color:inherit}
@media(max-height:739px){.oba button{min-height:62px;padding:8px 10px;gap:4px}.oba svg{width:20px;height:20px}.oba b{font-size:13px}#ob .obm{padding-top:10px}#ob .obm>#obq{margin-top:6px}#ob .act{margin-top:8px}}
@media(min-width:760px){#ob .obm{margin-left:max(0px,(100vw - 1200px)/2)}.obk{right:4%}#ob #obh{max-width:60%}.obm{padding-top:22px!important}}
"""+h[i:]
open('studio/app.html','w').write(h)
