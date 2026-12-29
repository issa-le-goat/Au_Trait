"""Les mots d'echecs et les coups s'expliquent au toucher, partout ou il y a un texte sous l'echiquier. Reglage dans les parametres."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function pbJeu(p,o){let vu=0;",open('studio/lexique.js').read()+"function pbJeu(p,o){let vu=0;")
r("${txSet()}${cchSet()}","${txSet()}${lxSet()}${cchSet()}");r("txBind();cchBind();qmBind()","txBind();lxBind();cchBind();qmBind()")
i=h.rindex('</style>\n<svg width');h=h[:i]+""".mot{text-decoration:underline dotted;text-decoration-thickness:1.5px;text-underline-offset:3px;cursor:pointer;border-radius:4px;padding:4px 0}.mot:focus-visible{outline:2px solid var(--zw);outline-offset:2px}
#lx{position:fixed;z-index:90;left:12px;right:12px;bottom:calc(12px + env(safe-area-inset-bottom,0px));max-width:520px;margin:0 auto;display:flex;align-items:center;gap:12px;padding:14px 14px 14px 16px;border-radius:16px;background:color-mix(in srgb,var(--c60),var(--zx) 14%);color:var(--zx);box-shadow:0 10px 30px rgba(0,0,0,.35)}
#lx div{flex:1;min-width:0}#lx b{display:block;font-size:17px}#lx p{margin:4px 0 0;font-size:16px;line-height:1.4}#lx button{min-width:52px;min-height:44px;border:0;border-radius:11px;background:var(--za);color:var(--zi);font:inherit;font-weight:700;cursor:pointer}
"""+h[i:]
open('studio/app.html','w').write(h)
