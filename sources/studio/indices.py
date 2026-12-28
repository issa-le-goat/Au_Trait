"""Ouvertures de memoire : des indices de plus en plus precis (l'idee si elle n'est pas deja la, la piece, puis la case)."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("if(mode=='learn'||hint>1){B.arrow([m.from,m.to])}else if(hint)B.arrow([m.from]);","if(mode=='learn'||hint>2){B.arrow([m.from,m.to])}else if(hint>1)B.arrow([m.from]);")
r("${mode=='learn'||hint>1?`Joue ${fr(L[ply][0])}, de ${m.from} vers ${m.to}.`:'Retrouve ton coup.'}","${mode=='learn'?`Joue ${fr(L[ply][0])}, de ${m.from} vers ${m.to}.`:'Retrouve ton coup.'}")
r("${mode=='learn'||hint>1?`À toi : joue ${fr(L[ply][0])}, de ${m.from} vers ${m.to}.`:'À toi de jouer.'}","${mode=='learn'?`À toi : joue ${fr(L[ply][0])}, de ${m.from} vers ${m.to}.`:'À toi de jouer.'}")
r("if(mode=='test'&&hint)h+=`<p class=\"say o\">Indice : ${L[ply][1]}</p>`}","if(mode=='test'&&hint){const idee=/data-idee/.test(msg)?'':`<p class=\"say o\">L'idée : ${L[ply][1]}</p>`,pc=/^O/.test(m.san)?'ton roi':PM[m.piece];h+=hint>2?`<p class=\"say\" role=\"status\">Joue <b>${fr(m.san)}</b>, de ${m.from} vers ${m.to}.</p>`:hint>1?`<p class=\"say\" role=\"status\">La pièce à jouer : ${pc} en ${m.from}.</p>`:idee}}")
r("'',!turn||hint>1],[mode=='learn'?'De mémoire'","'',!turn||hint>2],[mode=='learn'?'De mémoire'")
r("['Indice',()=>{if(!hint)err++;","[hint>1?'Montrer la case':hint?'Montrer la pièce':'Indice',()=>{msg='';if(!hint)err++;")
r("if(tries>1&&mode=='test')hint=2;","if(mode=='test')hint=Math.max(hint,Math.min(3,tries));")
r("${mode=='test'&&hint?'':`<p class=\"say\">Voici l'idée. ${L[ply][1]}</p>`}","${mode=='test'&&hint>1?'':`<p class=\"say\"${mode=='test'?' data-idee':''}>Voici l'idée. ${L[ply][1]}</p>`}")
open('studio/app.html','w').write(h)
