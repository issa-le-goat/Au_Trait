"""Quatre lecons de finales, chacune finie par une position a jouer contre le moteur."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function playL(i,j=0){",open('studio/finales.js').read()+"function playL(i,j=0){")
r("[end?(LESS[i+1]?'Leçon suivante':'Toutes les leçons'):'Suivant',()=>end?go(LESS[i+1]?'l-'+(i+1):'mats'):playL(i,j+1),ok?'pri':'',!ok]","[end?(l.jeu?'Jouer la position':LESS[i+1]?'Leçon suivante':'Toutes les leçons'):'Suivant',()=>end?go(l.jeu?'finale-'+(i-FIN0):LESS[i+1]?'l-'+(i+1):'mats'):playL(i,j+1),ok?'pri':'',!ok]")
r("if(h=='jouer')return pageJ();","if(a[0]=='finale'&&LESS[FIN0+ +a[1]])return pageFi(+a[1]);if(h=='jouer')return pageJ();")
r("""<h2 class="sec">Stratégie</h2><div class="grid">${LESS.map((l,i)=>{""","""${[['Stratégie',0],['Finales à connaître',1]].map(([ti,fi])=>`<h2 class="sec">${ti}</h2>${fi?'<p class="foot">Chaque leçon finit par une position à jouer contre le moteur.</p>':''}<div class="grid">${LESS.map((l,i)=>{if(!!l.fi!=!!fi)return'';""")
r("(P.ls||{})[i]?'Terminée':'À faire',(P.ls||{})[i])}).join('')}</div><h2 class=\"sec\">Mats de base","l.jeu&&(P.fle||{})[i-FIN0]?'Position réussie':(P.ls||{})[i]?'Terminée':'À faire',l.jeu?(P.fle||{})[i-FIN0]:(P.ls||{})[i])}).join('')}</div>`).join('')}<h2 class=\"sec\">Mats de base")
r("un('epz',x=>","un('fle',x=>ob(x)&&Object.keys(x).every(k=>/^[0-3]$/.test(k)&&x[k]===1));un('epz',x=>")
r("'rap','epz','rep',","'rap','epz','fle','rep',")
open('studio/app.html','w').write(h)
