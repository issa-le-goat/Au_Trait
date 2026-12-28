"""Une lecon peut expliquer un mauvais coup precis (nd : {coup : phrase}), au lieu du message commun."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("<b>${fr(v.san)}</b> ${s.no}</p>","<b>${fr(v.san)}</b> ${(s.nd||{})[v.san]||s.no}</p>")
open('studio/app.html','w').write(h)
