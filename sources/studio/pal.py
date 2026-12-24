h=open('studio/app.html').read();a='</style>\n<svg width="0"';assert h.count(a)==1
h=h.replace(a,open('studio/pal.css').read()+a)
i=h.index('id="socle"');j=h.index('</svg>',i);h=h[:i]+h[i:j].replace('="#2f6467"','="var(--pl,#2f6467)"')+h[j:]
def r(a,b):
    global h
    assert h.count(a)==1,a;h=h.replace(a,b)
r('function homeO(){',"document.body.dataset.pal='lin';\nfunction homeO(){")
# cavalier marine : copie du cavalier avec ses propres degrades
import re
def gr(i,c):
    g=re.search(r'<linearGradient id="%s".*?</linearGradient>'%i,h,re.S).group(0).replace('id="%s"'%i,'id="%sM"'%i);n=iter(c)
    return re.sub(r'stop-color="[^"]+"',lambda m:'stop-color="%s"'%next(n),g)
so=re.search(r'<g id="socle">.*?</g>',h,re.S).group(0);cn=re.search(r'<symbol id="aN".*?</symbol>',h,re.S).group(0)
cp=so.replace('id="socle"','id="socleM"')+cn.replace('id="aN"','id="aM"').replace('#socle','#socleM')
cp=cp.replace('url(#ivn)','url(#ivnM)').replace('url(#ib)','url(#ibM)').replace('var(--pl,#2f6467)','#8494ad').replace('#0b2224','#111217').replace('#e8f3f0','#ffffff')
c=['#fbfbff','#ffffff','#f6f8ff','#cdd6e2'];r(cn,cn+'<defs>'+gr('ivn',c)+gr('ib',c)+'</defs>'+cp)
r("aN:'0 0 240 312',","aN:'0 0 240 312',aM:'0 0 240 312',");r("{aN:290,","{aN:290,aM:290,");r("height=\"${{aN:306,","height=\"${{aN:306,aM:306,")
i=h.index('function homeO(){');j=h.index("'aN','home')",i);h=h[:j]+"'aM','home')"+h[j+len("'aN','home')"):]
r('height="${s}"><use href="#aN"','height="${s}"><use href="#aM"')
i=h.index('function intro()');j=h.index('/',h.index('bye,1420',i)-1) if 0 else h.index('bye,1420',i);h=h[:i]+h[i:j].replace('#ff7d5e','#1f6bff')+h[j:]
a='Grandes pièces éclairées sur fond pétrole,';assert h.count(a)==1
h=h.replace(a,'Accueil noir obsidienne avec un cavalier blanc, des cartes gris glacé et des boutons bleu vif, autres pages avec de grandes pièces éclairées sur fond pétrole,');open('studio/app.html','w').write(h)
