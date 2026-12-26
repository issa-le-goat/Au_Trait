"""H3 : la course aux problemes."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function coachCard(){",open('studio/course.js').read()+"function coachCard(){")
r("if(h=='succes')return pageSu();","if(h=='course')return pageCo();if(h=='course-jeu')return playCo();if(h=='course-erreurs')return playCoR();if(h=='succes')return pageSu();")
r("""'Série de 10'}</button><button class="act sec2" id="mix">""","""'Série de 10'}</button><button class="act sec2" data-go="course">Course</button><button class="act sec2" id="mix">""")
r("['succes','Mes succès','Profil','wQ'],","['succes','Mes succès','Profil','wQ'],['course','Course aux problèmes','Problèmes','wQ'],")
r("SERX=/^(probleme_fini|","SERX=/^(probleme_fini|course_fin|")
r("un('ser',serVal);","un('ser',serVal);un('co',x=>ob(x)&&Object.keys(x).every(k=>/^(r|d|j|n|a|e|vu)$/.test(k))&&(x.r===undefined||ob(x.r)&&Object.entries(x.r).every(([k,v])=>/^[ts]$/.test(k)&&int(v,0,2000)))&&(x.d===undefined||ob(x.d)&&Object.entries(x.d).every(([k,v])=>/^[ts]$/.test(k)&&hJ(v)))&&(x.j===undefined||hJ(x.j))&&['n','a'].every(k=>x[k]===undefined||int(x[k],0,9999))&&['e','vu'].every(k=>x[k]===undefined||Array.isArray(x[k])&&x[k].length<=150&&x[k].every(s=>txt(s,90))));")
r("gouFusion(R);","gouFusion(R);if(R.co){const a=P.co||{};P.co={...R.co,...a,r:mx(a.r||{},R.co.r),d:{...(R.co.d||{}),...(a.d||{})}};for(const k of['t','s'])if(R.co.r&&R.co.r[k]>((a.r||{})[k]||0)&&R.co.d)P.co.d[k]=R.co.d[k]}")
i=h.rindex('</style>\n<svg width')
h=h[:i]+""".cobt{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin-top:20px}.cobt button{min-height:112px;padding:16px 18px;border-radius:18px;background:var(--z1);color:var(--zx);text-align:left;display:grid;align-content:space-between}.cobt b{font:700 24px/1.1 Gabarito,Figtree,sans-serif}.cobt small{font-size:15px;opacity:.85}
.xho.cor{grid-template-columns:.8fr 1.2fr 1fr}.xho.cor.de{grid-template-columns:1fr 1fr}.cor .xh{display:grid;justify-content:start;align-content:center;gap:2px;padding:8px 14px;min-height:62px}.cor .xh span{font-size:13px;opacity:.8}.cor .xh b{line-height:1.1;min-height:26px;align-items:center}.coi{display:flex;gap:5px}.coi i{width:13px;height:13px;border-radius:50%;box-shadow:inset 0 0 0 2px var(--zx)}.coi .x{border-radius:3px;background:var(--zx);transform:rotate(45deg)}.cocache>*{visibility:hidden}
.cor2{margin-top:14px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;max-width:460px}.cor2 button{padding:0}.cor2 svg{display:block;width:100%;border-radius:10px}.cop{font-size:17px;margin:18px 0 0}
"""+h[i:]
open('studio/app.html','w').write(h)
