"""Le coffret de niveau ne s'ouvre jamais par-dessus une correction : il attend le retour a une page de liste, dans tous les exercices."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("const rythme=()=>!!(A.ch||A.rev||enSea()||enNs())||!$('#play').hidden&&/^#(serie10|course|enprise|p-|c-|e-|l-|finale-|ecart-|repondre-|pas-|oc-|declic-)/","/* A.jbx : l'explication de la position du jour est a l'ecran, sur l'accueil ou dans Ma journee */\nconst rythme=()=>!!(A.ch||A.rev||enSea()||enNs()||A.jbx)||!$('#play').hidden&&/^#(serie10|course|enprise|critique-|calcul-|menace-|derniere|moment|vendredi-|garde-|position-|p-|c-|e-|l-|finale-|ecart-|repondre-|pas-|oc-|declic-)/")
r("fin:r=>{pbCompte(p,r,'accueil');","fin:r=>{A.jbx=1;pbCompte(p,r,'accueil');")
r("function route(){","function route(){A.jbx=0;")
open('studio/app.html','w').write(h)
