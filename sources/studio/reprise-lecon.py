"""Lecons : quand le message parle de la reponse adverse (champ r), elle se joue sur l'echiquier."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("${s.ok}</p>`;return draw(w)}B.shake();","${s.ok}</p>`;draw(w);if(s.r){const K=++playL.k,T1=T;setTimeout(()=>{if(playL.k!=K||T!=T1)return;const x=g.move(s.r);if(x)B.show(g,x,null)},calm()?300:900)}return}B.shake();")
r(" playL.p=0;\n"," playL.p=0;playL.k=(playL.k||0)+1;\n")
# jamais « : » ou « ? » seul en debut de ligne
r("`<p class=\"say\">${s.x}</p>`)+(msg||'')","`<p class=\"say\">${s.x}</p>`)+(msg||'')).replace(/ ([:;?!»])/g,'\\u00a0$1')")
r("$('#panel').innerHTML=(msg?'':`<p class=\"say\">${s.x}","$('#panel').innerHTML=((msg?'':`<p class=\"say\">${s.x}")
open('studio/app.html','w').write(h)
