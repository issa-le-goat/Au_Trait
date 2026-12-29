"""Ce que Kavi dit d'une faute : cause() recoit aussi ce que le coup coute."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("cause(f0,ls.san,ck.m,ck.s,'',{grave:1,pv:ck.pv})","cause(f0,ls.san,ck.m,ck.s,'',{grave:1,pv:ck.pv,l:loss})")
r("{grave:bad,pv:ck.pv,pv0:c0.pv}","{grave:bad,pv:ck.pv,pv0:c0.pv,l:loss}")
r("-(x.c=='w'?1:-1)*y.s,x.b,{grave:p>=170})","-(x.c=='w'?1:-1)*y.s,x.b,{grave:p>=170,l:Math.max(0,rlB(x.s*(x.c=='w'?1:-1))-rlB(y.s*(x.c=='w'?1:-1)))})")
# une carte plus haute que la place restante defile, elle ne s'ecrase plus
i=h.rindex('</style>\n<svg width');h=h[:i]+"#panel{grid-auto-rows:max-content}\n"+h[i:]
open('studio/app.html','w').write(h)
