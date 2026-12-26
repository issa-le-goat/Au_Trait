"""Les logos des succes. python3 outils/logos.py -> studio/succes.json  (120 x 120, aplats, 3 couleurs)
Meme grammaire partout : les pieces de l'appli en gros plan, le geste de l'ouverture, rien d'autre."""
import re,json,math,sys
T=open('studio/app.html').read()
PC={}
for k in 'KQRBNP':
    s=re.search(r'<symbol id="aw%s".*?</symbol>'%k,T,re.S).group(0)
    PC[k]=[(re.sub(r'\d+\.\d{3,}',lambda m:str(round(float(m.group(0)),2)),d),'none' in a,'wo' in a) for d,a in re.findall(r'<path d="([^"]+)"([^>]*)>',s)]
SCH={'w':dict(G='#eef1f5',W='#ffffff',w='#12141b',N='#12141b',n='#eef1f5',A='#1f6bff',S='#ccd6e6',I='#12141b'),
     'b':dict(G='#12141b',W='#f2f4f7',w='#12141b',N='#12141b',n='#f2f4f7',A='#1f6bff',S='#262c3d',I='#f2f4f7'),
     'c':dict(G='#1f6bff',W='#ffffff',w='#12141b',N='#12141b',n='#ffffff',A='#ffffff',S='#1553d4',I='#12141b'),
     'm':dict(G='#17337d',W='#ffffff',w='#0b1226',N='#0b1226',n='#ffffff',A='#5e95ff',S='#0f2459',I='#0b1226'),
     'o':dict(G='#dfa91f',W='#fff4d2',w='#2b1d04',N='#2b1d04',n='#ffe9ad',A='#fff4d2',S='#c18a10',I='#2b1d04')}
V=lambda c,k:f"var(--l{k},{c[k]})" if k in c else k
class L:
    def __init__(s,sch,id):s.c=SCH[sch];s.sch=sch;s.o=[];s.d='';s.id=id;s.n=0
    def add(s,x):s.o.append(x);return s
    def p(s,d,c,**k):return s.add(f'<path d="{d}" fill="{V(s.c,c)}"'+''.join(f' {a.replace("_","-")}="{b}"' for a,b in k.items())+'/>')
    def li(s,d,c,w=3,**k):return s.add(f'<path d="{d}" fill="none" stroke="{V(s.c,c)}" stroke-width="{w}"'+''.join(f' {a.replace("_","-")}="{b}"' for a,b in k.items())+'/>')
    def pc(s,k,x,y,h,col,r=0,fl=0):
        """piece posee par le milieu de sa base en (x,y), hauteur h, penchee de r degres"""
        z=h/42;f,l=('W','w') if col=='w' else ('N','n')
        t=f'translate({x} {y})'+(f' rotate({r})' if r else '')+f' scale({(-z if fl else z):.3f} {z:.3f}) translate(-22.5 -42.5)'
        return s.add(f'<g transform="{t}"><use href="#lh{k}"/><use href="#lp{k}" style="fill:{V(s.c,f)};stroke:{V(s.c,l)};color:{V(s.c,l)}"/></g>')
    def ray(s,x1,y1,x2,y2,a,b,c='A'):
        q=math.atan2(y2-y1,x2-x1)+math.pi/2;u,v=math.cos(q),math.sin(q)
        return s.p('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in((x1+u*a/2,y1+v*a/2),(x2+u*b/2,y2+v*b/2),(x2-u*b/2,y2-v*b/2),(x1-u*a/2,y1-v*a/2)))+'Z',c)
    def til(s,x,y,n,c='S'):return s.p(f'M{x} {y}h{n}v{n}h{-n}z',c)
    def ecl(s,x,y,r,n=8,c='A',a0=0,t=.42):
        P=[];
        for i in range(n*2):
            q=math.radians(a0)+math.pi*i/n;R=r if i%2==0 else r*t;P.append(f'{x+math.cos(q)*R:.1f} {y+math.sin(q)*R:.1f}')
        return s.p('M'+'L'.join(P)+'Z',c)
    def svg(s):
        return f'<svg viewBox="0 0 120 120" aria-hidden="true" style="--lh:{s.c["G"]}"><path d="M0 0H120V120H0z" style="fill:var(--lG,{s.c["G"]})"/>{"<path class='lus' d='M52 0H96L0 96V52Z'/>" if s.sch=="o" else ""}{"".join(s.o)}</svg>'
R={}
def logo(id,sch):
    def w(f):
        q=L(sch,re.sub(r'\W','',id));f(q);R[id]=q.svg();return f
    return w
exec(open('outils/logos-dessins.py').read())
D=''.join(f'<g id="lh{k}" class="lh">'+''.join(f'<path d="{d}"/>' for d,n,e in v if not n and not e)+f'</g><g id="lp{k}" class="lp">'+''.join(f'<path d="{d}"'+(' fill="none"' if n else ' fill="currentColor" stroke="none"' if e else '')+'/>' for d,n,e in v)+'</g>' for k,v in PC.items())
R={'defs':'<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>'+D+'</defs></svg>',**R}
json.dump(R,open('studio/succes.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(R)-1,'logos',sum(map(len,R.values()))//1024,'Ko')
