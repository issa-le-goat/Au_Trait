"""L'adversaire sort de la ligne : 3 a 5 ecarts frequents par variante, avec la bonne reponse. Et « Que repondre ? » dans Mes parties."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function pageO(o){","const ECA="+open('studio/ecarts.json').read()+";\n"+open('studio/ecarts.js').read()+"function pageO(o){")
r("'Apprendre à la jouer':'Apprendre à la contrer'}</button>`:''}${vids(o)}","'Apprendre à la jouer':'Apprendre à la contrer'}</button>`:''}${ecBloc(o)}${vids(o)}")
r("if(h.startsWith('relire-'))","if(h.startsWith('ecart-'))return pageEc(h.slice(6));if(h.startsWith('repondre-'))return void pageRe(h.slice(9));if(h.startsWith('relire-'))")
r("${I.g.map(g=>`<div><i class=\"${g.r}\">","${I.g.map((g,gi)=>`<div><i class=\"${g.r}\">")
r("au coup ${(g.L.k>>1)+1} avec ${esc(fr(g.L.y))}.`):''}`}</small></span>","au coup ${(g.L.k>>1)+1} avec ${esc(fr(g.L.y))}.`):''}`}</small>${ecPartie(g)?`<button class=\"ecr\" data-go=\"repondre-${g.id||'n'+gi}\" aria-label=\"Que répondre à ${esc(fr(g.L.y))} ?\">Que répondre ?</button>`:''}</span>")
i=h.rindex('</style>\n<svg width');h=h[:i]+"""#list .ecr{display:inline-flex;align-items:center;min-height:44px;margin-top:6px;padding:0 16px;width:auto}.ecl+.foot{margin-top:10px}
"""+h[i:]
open('studio/app.html','w').write(h)
