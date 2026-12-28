"""Lot « l'affichage » : la perte d'Elo alignee comme le gain d'XP, et l'espace normal sous « Ta premiere partie »."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
# « dn » est aussi le champ du prenom des duels : la perte prenait son cadre
r("class=\"${de>0?'up':'dn'}\"","class=\"${de>0?'up':'mo'}\"")
i=h.rindex('</style>\n<svg width');h=h[:i]+""".xca+#jt{margin-top:20px}
"""+h[i:]
open('studio/app.html','w').write(h)
