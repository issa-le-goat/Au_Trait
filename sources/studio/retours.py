"""Retours d'issa, un bloc par point."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
# 1. aucun texte ne cite une couleur qui change avec le theme
r("vers ${last.to}, est en jaune.","vers ${last.to}, est surligné.")
r("Les cases bleues montrent sa cage","Les cases surlignées montrent sa cage")
open('studio/app.html','w').write(h)
