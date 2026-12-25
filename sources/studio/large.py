"""Ecrans larges et panneaux : rien ne se chevauche."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
# deux colonnes en jeu seulement quand l'ecran est plus large que haut
r("@media(min-width:700px) and (min-height:480px){.main{display:grid;","@media(min-width:700px) and (min-height:480px) and (min-aspect-ratio:1/1){.main{display:grid;")
r("@media(min-width:700px) and (min-height:480px){.main{padding-left:20px}","@media(min-width:700px) and (min-height:480px) and (min-aspect-ratio:1/1){.main{padding-left:20px}")
r("@media(max-width:699px){.seb~.main #board{--s:min(100vw,52dvh)}}@media(min-width:700px){.seb~.main{","@media(max-width:699px),(max-aspect-ratio:1/1){.seb~.main #board{--s:min(100vw,52dvh)}}@media(min-width:700px) and (min-aspect-ratio:1/1){.seb~.main{")
i=h.rindex('</style>\n<svg width')
h=h[:i]+""".hjb .cav .gh{stroke:var(--zx);stroke-width:8;stroke-dasharray:none;opacity:.55}
@media(min-width:760px) and (max-width:999px){#jb{--jb:min(100vw - 80px,100dvh - 330px,520px);margin:4px auto 0}}
@media(min-width:1000px){.hjb+.g .h2c{grid-template-columns:min(460px,max(340px,100dvh - 322px)) minmax(0,1fr)}.hjb+.g .hr{margin-top:18px}#jb{--jb:min(460px,max(240px,100dvh - 322px));margin:4px 0 0}}
"""+h[i:]
open('studio/app.html','w').write(h)
