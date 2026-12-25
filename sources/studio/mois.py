"""T8 : le mois en images."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function coachCard(){",open('studio/mois.js').read()+"function coachCard(){")
r("${veCarte(1)}<div id=\"kc\">","<div id=\"moz\">${moisCarte()}</div>${veCarte(1)}<div id=\"kc\">")
r("attente('problemes',A.at.t0);jbPret();","attente('problemes',A.at.t0);if($('#moz'))$('#moz').innerHTML=moisCarte();jbPret();")
r("""<h2 class="sec">À travailler</h2><p>${w?""","""${moisProg()}<h2 class="sec">À travailler</h2><p>${w?""")
# le jour ou une erreur est corrigee, et un journal des signaux plus long
r("gain(miss?8:15,'p');miss?srKo('e:'+id):srOk('e:'+id)","gain(miss?8:15,'p');miss?srKo('e:'+id):srOk('e:'+id);if(hint<2){e.k=jJour();save()}")
r("const i=id();if(i)miss?srKo('e:'+i):srOk('e:'+i)}","const i=id();if(i){miss?srKo('e:'+i):srOk('e:'+i);const z=ERR().find(x=>x.i==i);if(z&&hint<2){z.k=jJour();save()}}}")
r("P.gl=P.gl.slice(-300)","P.gl=P.gl.slice(-1000)");r(".slice(-300);if(z)P.glz=z",".slice(-1000);if(z)P.glz=z");r("txt(x[3],80)).slice(-300)","txt(x[3],80)).slice(-1000)")
r("&&txt(e.c,40)&&g.move(e.b)","&&txt(e.c,40)&&(e.k===undefined||hJ(e.k))&&g.move(e.b)")
r("un('ser',serVal);","un('ser',serVal);un('moisV',x=>typeof x=='string'&&MOK.test(x));")
r("'s10','pas10'])if","'s10','pas10','moisV'])if")
i=h.rindex('</style>\n<svg width')
h=h[:i]+"""#moi{position:fixed;inset:0;z-index:65;background:var(--z2);color:var(--zx);display:flex;flex-direction:column;padding:calc(12px + var(--sat,env(safe-area-inset-top,0px))) max(20px,env(safe-area-inset-right,0px)) calc(14px + var(--sab,env(safe-area-inset-bottom,0px))) max(20px,env(safe-area-inset-left,0px));user-select:none;-webkit-user-select:none}.mop{display:flex;gap:6px}.mop i{flex:1;height:4px;border-radius:2px;background:rgb(var(--zxr)/.22)}.mop .on{background:var(--zx)}#moi .xx{position:static;align-self:flex-end;width:48px;height:48px;margin:6px -10px 0 0;color:var(--zx);display:grid;place-items:center;background:none}#moi .xx svg{width:26px;height:26px;fill:none;stroke:currentColor;stroke-width:2.2}
.moc{flex:1;min-height:0;display:flex;flex-direction:column;justify-content:center;gap:10px;max-width:520px;width:100%;margin:auto}.moc h2{font-size:clamp(28px,8vw,40px);line-height:1.08;margin:0;outline:none}.moc p{margin:0;font-size:17px}.mot{opacity:.8;font-weight:600}.mobs{display:flex;gap:14px;margin:8px 0}.mob{flex:1;min-width:0}.mob>b{display:block;margin-bottom:6px}.mob>div{position:relative}.mob svg{display:block;width:100%;border-radius:8px}.mob>div>svg+svg{position:absolute;inset:0;height:100%}.mobs.n1 .mob{max-width:min(100%,46dvh)}.moe svg{width:min(100%,44dvh);display:block;margin:8px 0}.mof{max-width:520px;width:100%;margin:0 auto}.mof .fd{margin-top:6px}.mof .act{margin:0;flex:1}.mof p{min-height:24px;margin:0}.mok{display:flex;align-items:center;gap:10px;min-height:44px}.mok input{width:22px;height:22px;accent-color:var(--za)}
"""+h[i:]
open('studio/app.html','w').write(h)
