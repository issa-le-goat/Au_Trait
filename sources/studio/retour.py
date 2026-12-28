"""Lot « le retour » : l'accueil dit une chose vraie, selon le moment."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function homeO(){",open('studio/retour.js').read()+"function homeO(){")
r("${bj}${ps}.<br>${cvMaj(cvTon(D))} t'attend.","${bj}${ps}.<br>${retMot()||cvMaj(cvTon(D))+\" t'attend.\"}")
open('studio/app.html','w').write(h)
