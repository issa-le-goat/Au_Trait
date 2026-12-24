import re,json,sys
sys.path.insert(0,'studio')
exec(open('studio/sil-etroit.py').read().split("if __name__")[0])
def sx(d,k,c=141):
    out=[]
    for m in re.finditer(r'([MCLHVZ])([^MCLHVZ]*)',d):
        cmd,a=m.groups();n=[float(v) for v in re.findall(r'-?[\d.]+',a)];f=lambda v:c+(v-c)*k
        if cmd=='H':n=[f(v) for v in n]
        elif cmd!='V':n=[f(v) if i%2==0 else v for i,v in enumerate(n)]
        out.append(cmd+' '.join(f'{v:.1f}' for v in n))
    return ''.join(out)
K=1.18;B,M,E,N=sx(BODY,K),sx(MANE,K),sx(EYE,K),sx(NAS,K)
# cheval : x 24..225, y 3..228 ; le trait dessous
def mark(fg,ac,eye):return f'<g><path d="{B}{M}" fill="{fg}"/><path d="{E}{N}" fill="{eye}"/><rect x="24" y="246" width="202" height="22" rx="11" fill="{ac}"/></g>'
# mots en traces
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import os
F=TTFont(os.path.expanduser('~/.fonts/gabarito-800.ttf'));gs=F.getGlyphSet();cm=F.getBestCmap();up=F['head'].unitsPerEm
def word(t,size,x=0,y=0,tr=-.018):
    s=size/up;p=SVGPathPen(gs,ntos=lambda v:f'{v:.2f}'.rstrip('0').rstrip('.'));X=x
    for c in t:
        g=cm[ord(c)];gs[g].draw(TransformPen(p,(s,0,0,-s,X,y)));X+=(gs[g].width*s)+tr*size
    return p.getCommands(),X-x-tr*size-(0)
D='studio/logo/'
def sv(n,w,h,b):open(D+n+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{b}</svg>')
def icon(bg,fg,ac,eye,r=0,s=3.05):
    ox=512-125*s;oy=512-135.5*s
    return f'<rect width="1024" height="1024" rx="{r}" fill="{bg}"/><g transform="translate({ox:.1f} {oy:.1f}) scale({s})">{mark(fg,ac,eye)}</g>'
sv('icone',1024,1024,icon('#111217','#fff','#1f6bff','#111217'))
sv('icone-or',1024,1024,icon('#0b0b0d','#fff','#d4a72c','#0b0b0d'))
sv('icone-bleue',1024,1024,icon('#1f6bff','#fff','#111217','#1f6bff'))
sv('symbole-noir',250,271,mark('#111217','#111217','#fff'))
sv('symbole-blanc',250,271,mark('#fff','#fff','#111217'))
def full(fg,ac,eye,bg=None):
    p,w=word('Au trait',168,300,212);W=int(300+w+24)
    return W,288,(f'<rect width="{W}" height="288" fill="{bg}"/>' if bg else '')+f'<g transform="translate(8 10)">{mark(fg,ac,eye)}</g><path d="{p}" fill="{fg}"/>'
for n,a in(('logo-fond-sombre',('#fff','#1f6bff','#111217')),('logo-fond-clair',('#111217','#1f6bff','#fff'))):sv(n,*full(*a))
# planche
ic=lambda x,y,s,a,r=230:f'<g transform="translate({x} {y}) scale({s/1024})"><clipPath id="c{x}{y}"><rect width="1024" height="1024" rx="{r}"/></clipPath><g clip-path="url(#c{x}{y})">{icon(*a)}</g></g>'
T=('#111217','#fff','#1f6bff','#111217');O=('#0b0b0d','#fff','#d4a72c','#0b0b0d');BL=('#1f6bff','#fff','#111217','#1f6bff')
W1,H1,b1=full('#fff','#1f6bff','#111217');W2,H2,b2=full('#111217','#1f6bff','#dfe5eb')
sq=''.join(f'<rect x="{x*170}" y="{y*170}" width="170" height="170" fill="#fff" opacity="{max(0,.05-.005*(9-x)-.008*y):.3f}"/>' for x in range(10) for y in range(6) if (x+y)%2)
P=f'<rect width="1600" height="1300" fill="#111217"/>{sq}<g transform="translate({800-W1*1.25/2:.0f} 200) scale(1.25)">{b1}</g><rect y="820" width="1600" height="480" fill="#dfe5eb"/>'
P+=f'<g transform="translate(100 1010) scale(.62)">{b2}</g>'
P+=ic(820,940,230,T)+ic(1090,940,230,O)+ic(1360,940,150,BL)+ic(1360,1110,60,T)+ic(1440,1118,44,T)+ic(1500,1126,28,T)
sv('planche',1600,1300,P)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch()
    def png(n,w,h,out,sc=1,tr=False):
        g=b.new_page(viewport={'width':w,'height':h},device_scale_factor=sc);g.set_content(f'<style>body{{margin:0}}svg{{display:block;width:{w}px;height:{h}px}}</style>'+open(D+n+'.svg').read());g.screenshot(path=D+out,omit_background=tr);g.close()
    png('planche',1600,1300,'planche.png');png('icone',1024,1024,'icone-1024.png');png('icone-or',1024,1024,'icone-or-1024.png');png('icone-bleue',1024,1024,'icone-bleue-1024.png')
    png('logo-fond-sombre',W1,H1,'logo-fond-sombre.png',2,True);png('logo-fond-clair',W1,H1,'logo-fond-clair.png',2,True)
