"""T1 : l'accueil s'ouvre sur une position a jouer, ou sur ce qui est en cours."""
import re
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function coachCard(){",open('studio/jeu.js').read()+open('studio/accueil.js').read()+"function coachCard(){")
# gabarit de l'accueil
r("P.seg=P.seg||'w';\n","P.seg=P.seg||'w';const J=jbOk();\n")
r("'aM','home')","'aM',J?'home hjb':'home')")
r('<div class="hl"><button class="cont" data-go="${c.go}">${c.m}<span><small>${c.s}</small><b>${c.t}</b></span><i aria-hidden="true"></i></button>${neuf()?','<div class="hl">${J?jbHtml():`<button class="cont" data-go="${c.go}">${c.m}<span><small>${c.s}</small><b>${c.t}</b></span><i aria-hidden="true"></i></button>`}${neuf()&&!J?')
r("${(n=>n?`<button class=\"rv\"","${(n=>n&&(!J||seOk()&&P.sea.f)?`<button class=\"rv\"")
r('<div id="kc">${coachCard()}</div>','<div id="kc">${J?jbLiens():coachCard()}</div>')
r("else return;$('#kc').innerHTML=coachCard()}","else return;if(jbOk()!=J)return route();$('#kc').innerHTML=J?jbLiens():coachCard()}")
r("cuBind();rapBind();smBind();","jbBind();cuBind();rapBind();smBind();")
r("const no='.chips,.seg,","const no='#board,.sw10,.chips,.seg,")
# l'echiquier de l'accueil s'efface quand une autre page prend l'echiquier
r("$('#list').hidden=true;$('#tabs').hidden=true;$('#play').hidden=false;","document.querySelector('#jb')?.remove();$('#list').hidden=true;$('#tabs').hidden=true;$('#play').hidden=false;")
r("!$('#list').hidden&&scrollY<40&&","!$('#list').hidden&&!$('#jb')&&scrollY<40&&")
r(".then(()=>{const maj=()=>{",".then(()=>{jbPret();const maj=()=>{")
# une lecon arretee en route reprend au bon coup
r("busy=false,msg='',hint=0,R=null,rv=null;const fx=new Set();","busy=false,msg='',hint=0,R=null,rv=null;const fx=new Set(),EN=P.enc;if(!nc&&EN&&EN.h=='o-'+key&&EN.n>0&&EN.n<L.length&&EN.m==mode&&!A.neufL){ply=EN.n;err=EN.e||0;av=EN.a||0;jo=EN.c||0;(EN.x||[]).forEach(x=>fx.add(x))}A.neufL=0;")
r("function draw(){if(rv)return relu();const[g,l]=G(ply),end=ply>=L.length,","function draw(){if(rv)return relu();if(!nc){if(ply>0&&ply<L.length&&(!P.enc||P.enc.h!='o-'+key||P.enc.n!=ply)){P.enc={h:'o-'+key,n:ply,m:mode,d:jJour(),e:err,a:av,c:jo,x:[...fx]};rawSave()}else if(ply>=L.length&&P.enc){delete P.enc;rawSave()}}const[g,l]=G(ply),end=ply>=L.length,")
r("'De mémoire':'Avec flèches',()=>playO(o,vi,mode=='learn'?'test':'learn',nc)]","'De mémoire':'Avec flèches',()=>{A.neufL=1;playO(o,vi,mode=='learn'?'test':'learn',nc)}]")
# la position de l'accueil compte dans la seance du jour
h,n=re.subn(r"l=seFais\(5,dc&&!dc\.m\?2:3,1\)","l=seFais(5,(dc&&!dc.m?2:3)-(P.jbf==jJour()?1:0),1)",h);assert n==1,n
r("un('ser',serVal);","un('ser',serVal);un('jb',x=>0);")
i=h.rindex('</style>\n<svg width')
h=h[:i]+"""#avis{position:fixed;z-index:60;left:50%;bottom:calc(var(--sab,env(safe-area-inset-bottom,0px)) + 92px);transform:translateX(-50%);display:flex;align-items:center;gap:6px;width:max-content;max-width:calc(100vw - 24px);padding:4px 10px 4px 18px;border-radius:16px;background:var(--zk);color:var(--zq);font-weight:600;box-shadow:0 16px 34px -10px rgb(0 0 0/.8)}#avis span{min-height:44px;display:grid;align-items:center;padding-right:8px;line-height:1.3}#avis button{min-height:44px;padding:0 12px;text-decoration:underline;font-weight:700;flex:none}
.top.hjb{padding-top:calc(var(--sat,env(safe-area-inset-top,0px)) + 10px);padding-bottom:0}.hjb .in{min-height:98px!important;padding-bottom:0!important;display:grid;grid-template-columns:auto auto;justify-content:start;align-content:end;column-gap:18px}.hjb h1{grid-column:1/-1;grid-row:1;margin:0 0 6px 46px!important;font-size:25px!important;line-height:44px}.hjb h1+p{display:none}.hjb .lvb{grid-row:2;width:auto;grid-template-columns:auto 64px;margin:0}.hjb .srb{grid-row:2;margin:0}#list .hjb .cvb{right:126px;top:-4px;bottom:auto;height:62px}.hjb .cav g[stroke-width="3"]{stroke-width:9}.hjb .cav g[stroke-width="1"]{display:none}.hjb .cvb .ct,.hjb .cvb .cg{display:none}.hjb>.tour{top:calc(var(--sat,env(safe-area-inset-top,0px)) + 7px)}.hjb::after{display:none}
#jb{--jb:min(100vw - 32px,100dvh - var(--sat,0px) - var(--sab,0px) - 312px,520px);width:var(--jb);margin:4px auto 0}#jb #board{--s:var(--jb);border-radius:6px;touch-action:none}#jb #board.jbr{cursor:pointer}#jbt{min-height:44px;display:grid;align-items:center;font-size:17px;font-weight:700;line-height:1.25}#jbt.ok{color:var(--zx)}#jbt.ok::before{content:none}#jbt.oups{color:var(--zx)}.jbb{display:flex;align-items:center;gap:14px;margin-top:10px}.jbb .act{flex:1;margin:0}.jbl{min-height:48px;padding:0 4px;color:var(--zx);font-weight:600;text-decoration:underline;text-underline-offset:3px}
@media(min-width:760px){.hjb .in{min-height:120px!important}#jb{--jb:min(46vw,100dvh - 322px,520px);margin:4px 0 0}#list .hjb .cvb{right:150px;height:84px}}
@media(max-height:480px){#jb{--jb:min(58vw,100dvh - 40px)}}
"""+h[i:]
open('studio/app.html','w').write(h)
