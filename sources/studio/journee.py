"""Ma journee et le plan du jour : une ligne courte par etape, la raison derriere « Pourquoi ? », aucun zero, et « Commencer » dans la couleur d'action."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("else{L.push(E.length?[`${E.length} de tes erreurs`,","else{if(E.length)L.push([`${E.length} de tes erreurs`,")
r(":'Les plus anciennes à revoir.']:['Tes erreurs','Aucune pour l\\'instant. Ajoute tes parties pour en trouver.','importer']);",":'Les plus anciennes à revoir.']);")
r("L.push([`5 problèmes : ${pjNom(f.c).toLowerCase()}`,f.p]);if(O)L.push([`1 ouverture : ${nomO}`,`${O.name}. ${o.p}`])}","L.push(['5 problèmes',`${pjNom(f.c)}. ${f.p}`]);if(O)L.push(['1 ouverture',`${nomO}, ${O.name[0].toLowerCase()+O.name.slice(1)}. ${o.p}`])}")
r("""`<li${x===true?' class="ok"':''}><b>${esc(t)}</b><small>${esc(p)}${x===true?' Fait.':''}</small>${x=='importer'?'<button data-go="importer">Mes parties</button>':''}</li>`""","""cours?`<li${x===true?' class="ok"':''}><b>${esc(t)}</b><small>${esc(p)}${x===true?' Fait.':''}</small></li>`:`<li><details class="pjq"><summary><b>${esc(t)}</b><span>Pourquoi ?</span></summary><small>${esc(p)}</small></details></li>`""")
r("""<button class="act${pri?'':' sec2'}" id="sea" data-go="seance">${cours""","""<button class="act" id="sea" data-go="seance">${cours""")
r("""<div class="nums"><div><b>${a}</b>variante${s(a)} par cœur, sur ${rcTo}</div><div><b>${b}</b>problème${s(b)} résolu${s(b)}</div><div><b>${m}</b>mat${s(m)} réussi${s(m)}, sur ${MATES.length}</div></div>""","""${a+b+m?`<div class="nums">${a?`<div><b>${a}</b>variante${s(a)} par cœur, sur ${rcTo}</div>`:''}${b?`<div><b>${b}</b>problème${s(b)} résolu${s(b)}</div>`:''}${m?`<div><b>${m}</b>mat${s(m)} réussi${s(m)}, sur ${MATES.length}</div>`:''}</div>`:''}""")
i=h.rindex('</style>\n<svg width');h=h[:i]+""".pjq summary{display:flex;align-items:baseline;gap:10px;min-height:32px;cursor:pointer;list-style:none}.pjq summary::-webkit-details-marker{display:none}.pjq summary b{flex:1;min-width:0}.pjq summary span{flex:none;font-size:14px;text-decoration:underline;color:var(--soft)}.pj li:has(.pjq){padding-block:4px;display:grid;align-items:center}.pj li:has(.pjq)::before{top:8px}.pjq summary{min-height:44px;align-items:center}.pjq small{padding-bottom:8px}
"""+h[i:]
open('studio/app.html','w').write(h)
