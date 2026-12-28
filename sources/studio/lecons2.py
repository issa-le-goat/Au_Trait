"""Six lecons de plus (5 a 7 etapes) : menaces, compter, echanges, plan, roi roque, finales de tours."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("/* la position a jouer : le moteur defend",open('studio/lecons2.js').read()+"/* la position a jouer : le moteur defend")
r("const sv=LESS[FIN0+i+1];","const sv=(LESS[FIN0+i+1]||{}).jeu;")
open('studio/app.html','w').write(h)
