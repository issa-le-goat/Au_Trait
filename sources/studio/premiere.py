"""H4 : une premiere partie que l'on peut gagner, contre Pepin."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function coachCard(){",open('studio/premiere.js').read()+"function coachCard(){")
r("if(h=='course')return pageCo();","if(h=='premiere')return pagePr();if(h=='premiere-jeu')return playPr();if(h=='course')return pageCo();")
r("if(this.sel)for(const m of this.legal(this.sel)){","if(this.sel&&!this.nd)for(const m of this.legal(this.sel)){")
r("if(sb)back='ouvertures';B.cr=false;","if(sb)back='ouvertures';B.cr=false;B.nd=0;")
# le parcours du debutant
r("if(!dcV('fourchettes'))return{go:'declic-fourchettes',t:'Une pièce, deux cibles'","if(P.pg&&P.pg.g&&P.pg.g.m.length)return{go:'premiere-jeu',t:'Ta partie contre Pépin',s:'Reprendre',m:mini(PRH[P.pg.g.h][0])};if(!prFait())return{go:'premiere',t:'Ta première partie',s:'Contre Pépin',m:mini(PRH.tf[0])};if(!dcV('fourchettes'))return{go:'declic-fourchettes',t:'Une pièce, deux cibles'")
r("ppNx()?'pas-'+ppNx():dcV('fourchettes')","ppNx()?'pas-'+ppNx():!prFait()?'premiere':dcV('fourchettes')")
r("const last=()=>{const L=P.last;","const last=()=>{const L=P.last;if(P.lvl===0&&P.pg&&P.pg.g&&P.pg.g.m&&P.pg.g.m.length)return ppCarte();")
r("${f?'':jeuCarte()}${f?'':`<button class=\"xca\"","${f?'':P.lvl===0||P.pg&&P.pg.g?`<button class=\"xca\" data-go=\"premiere\">${face(BOTS[0])}<span><b>${P.pg&&P.pg.g&&P.pg.g.m.length?'Reprendre contre Pépin':P.pg&&P.pg.n?'Pépin, avec tes aides':'Ta première partie'}</b><small>${PRH[P.pg&&P.pg.g?P.pg.g.h:prH()][1]}</small></span></button>`:''}${f?'':jeuCarte()}${f?'':`<button class=\"xca\"")
r("un('ser',serVal);","""un('ser',serVal);un('pg',x=>ob(x)&&['n','w','l','x'].every(k=>x[k]===undefined||int(x[k],0,99999))&&(x.a===undefined||ob(x.a)&&Object.entries(x.a).every(([k,v])=>PRA[k]&&int(v,0,1)))&&(!x.g||ob(x.g)&&Object.hasOwn(PRH,x.g.h)&&Array.isArray(x.g.m)&&x.g.m.length<600&&(x.g.k===undefined||ob(x.g.k))&&(g=>x.g.m.every(s=>san(s)&&g.move(s)))(new Chess(PRH[x.g.h][0]))));""")
r("gouFusion(R);","gouFusion(R);if(R.pg&&(!P.pg||(R.pg.n||0)>(P.pg.n||0)))P.pg={...R.pg,...(P.pg&&P.pg.g?{g:P.pg.g}:{})};")
i=h.rindex('</style>\n<svg width')
h=h[:i]+""".cxc2{display:flex;flex-wrap:wrap;gap:8px;align-items:center;padding:12px 14px;border-radius:14px;background:var(--z1);color:var(--zx)}.cxc2 p{width:100%;margin:0}.cxc2 .act{margin:0}.prs{display:grid;gap:10px}.prs p{margin:0}.xca .kv0{width:44px;height:44px;min-width:0;margin:0;stroke:none;grid-row:auto;padding:0}
"""+h[i:]
open('studio/app.html','w').write(h)
