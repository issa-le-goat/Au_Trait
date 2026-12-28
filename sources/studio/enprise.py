"""« En prise ? » : toucher les pieces attaquees ou sans defenseur, puis choisir un coup sur. Series de 10, de plus en plus dur."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function pageC([c,n,d]){","const EPR="+open('studio/enprise.json').read()+";\n"+open('studio/enprise.js').read()+"function pageC([c,n,d]){")
r("${paL([['serie10','Série de 10',","${paL([['enprise','En prise ?',epEn()?`À reprendre : position ${epEn().m.length+1} sur ${EPN}`:'Trouve les pièces en danger, puis un coup sûr'],['serie10','Série de 10',")
r("if(h=='serie10')return pageDix();","if(h=='serie10')return pageDix();if(h=='enprise')return pageEp();")
# toucher une case sans jouer
r("b.append(this.o);let d=null,z=null,lp=0;this.pm=[];","b.append(this.o);let d=null,z=null,lp=0;this.tp=null;this.pm=[];")
r("const s=at(e);if(!s)return;\n   if(e.button==2","const s=at(e);if(!s)return;if(this.tp)return e.button?0:this.tp(s);\n   if(e.button==2")
r(" tap(s){if(!this.on){"," tap(s){if(this.tp)return this.tp(s);if(!this.on){")
r("un('s10',x=>","un('epz',x=>ob(x)&&int(x.n,0,1e5)&&int(x.d,0,2)&&(x.s===undefined||int(x.s,0,10))&&Array.isArray(x.v)&&x.v.length<=400&&x.v.every(y=>int(y,0,EPR.length-1))&&(x.c===undefined||ob(x.c)&&Array.isArray(x.c.l)&&x.c.l.length==10&&x.c.l.every(y=>int(y,0,EPR.length-1))&&['p','m'].every(k=>Array.isArray(x.c[k])&&x.c[k].length<=10&&x.c[k].every(y=>int(y,0,1)))));un('s10',x=>")
r("'rap','s10',","'rap','epz','s10',")
i=h.rindex('</style>\n<svg width');h=h[:i]+""".epl{margin-top:12px}.epl small{display:block;font-size:14px;font-weight:700;color:var(--soft)}#panel .epl p{margin:6px 0 0;font-size:16px}
"""+h[i:]
open('studio/app.html','w').write(h)
