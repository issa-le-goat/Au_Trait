"""Vitesse : ce que l'appli prepare pour s'ouvrir plus vite la fois d'apres."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
# la couleur du fond est gardee : la page suivante s'affiche tout de suite dans la bonne couleur
r("if(m)m.content=P.cl?palette(P.th,1).d.zg:d.zg}","const f=P.cl?palette(P.th,1).d.zg:d.zg;if(m)m.content=f;try{if(localStorage.getItem('fond')!=f)localStorage.setItem('fond',f)}catch(e){}}")
# les problemes arrivent apres le premier affichage, sauf si la page demandee en a besoin
r("\nPromise.all([fetch('problemes.json')","\nnew Promise(o=>{if(/^#(?!ouvertures|jouer|mats|profil|o-|l-|m-|raccourcis|repertoire)/.test(location.hash))return o();const f=()=>setTimeout(o,60);requestAnimationFrame(()=>requestAnimationFrame(f));setTimeout(o,900)}).then(()=>Promise.all([fetch('problemes.json')")
r(".catch(()=>[])]).then(([d,e])=>{PUZZLES.push",".catch(()=>[])])).then(([d,e])=>{PUZZLES.push")
open('studio/app.html','w').write(h)
