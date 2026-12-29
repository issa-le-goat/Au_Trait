"""Balayer vers le haut pour passer a la suite, partout ou des choses s'enchainent."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function pbJeu(p,o){let vu=0;",open('studio/enchainer.js').read()+"function pbJeu(p,o){let vu=0;")
r("function shell(title,sub,back){","function shell(title,sub,back){A.nx=0;")
r("else h='p-'+PUZZLES.find(p=>p.k==v).i;if(location.hash=='#'+h)route()","else h='p-'+PUZZLES.find(p=>p.k==v).i;A.rvk=k;A.rvh='#'+h;if(location.hash=='#'+h)route()")
# bilan d'une partie : tant qu'on cherche, balayer mene a l'erreur suivante
r("const dr=()=>{const l=k?new Chess(E[k-1].f)","const dr=()=>{A.nx=!ok&&su!==undefined?()=>rejV(su):0;const l=k?new Chess(E[k-1].f)")
r("function pasV(k){","function pasV(k){A.nx=0;")
r("function bilanV(){","function bilanV(){A.nx=0;")
r("$('#board').classList.toggle('win',!!w)};","$('#board').classList.toggle('win',!!w);setTimeout(enAstuce,60)};")
i=h.rindex('</style>\n<svg width');h=h[:i]+"@media(pointer:coarse){#play:not(.s10) #panel,#fin .fic{overscroll-behavior:contain}}\n"+h[i:]
open('studio/app.html','w').write(h)
