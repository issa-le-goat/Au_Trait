"""Balayage entre onglets : l'apercu de la page voisine restait dans la page si un deuxieme doigt touchait l'ecran, ou si le geste se perdait. Il ressortait par-dessus le menu."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("addEventListener('touchstart',e=>{A.hz=0;g=null;if(e.touches.length>1||","addEventListener('touchstart',e=>{if(g&&g.on){g.X=0;end()}A.hz=0;g=null;balNet();if(e.touches.length>1||")
r("const end=()=>{const q=g;g=null;","const end=()=>{const q=g;g=null;if(q&&q.n)q.n.dataset.f=1;")
r("function drawer(o){","/* un apercu dont le geste est perdu ne reste jamais (data-f : geste fini, il s'en va tout seul) */\nconst balNet=()=>document.querySelectorAll('.nxt:not([data-f]),.bka:not([data-f])').forEach(e=>e.remove());\nfunction drawer(o){balNet();")
r("const q=g;g=null;if(q&&q.n)q.n.dataset.f=1;","const q=g;g=null;for(const e of[q&&q.n,q&&q.a])if(e)e.dataset.f=1;")
r("function list(tab,html){","function list(tab,html){balNet();")
open('studio/app.html','w').write(h)
