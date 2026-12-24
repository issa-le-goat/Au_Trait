h=open('studio/app.html').read()
i=h.index("</style>\n<svg width")
h=h[:i]+"#list .home h1+p{min-height:5.8em}\n"+h[i:]
open('studio/app.html','w').write(h)
