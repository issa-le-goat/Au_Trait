import re,json,subprocess,os,time
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
# 1. echiquiers en canvas
r('function mini(fen,flip){let h=','const mini=(fen,flip)=>`<canvas class="mb" width="1" height="1" data-f="${fen.split(\' \')[0]}" data-r="${flip?1:0}" aria-hidden="true"></canvas>`;\nfunction miniS(fen,flip){let h=')
r("b.matches('.it,.cont')&&b.querySelector('svg')","b.matches('.it,.cont')&&b.querySelector('svg,.mb')")
i=h.index("const fenOf=(mv,n)=>");j=h.index('\n',i)
h=h[:i]+"""const FT=@@FT@@,fk=s=>{let h=5381;for(let i=0;i<s.length;i++)h=(h*33^s.charCodeAt(i))>>>0;return h.toString(36)+s.length};
const fenOf=(mv,n)=>{const L=mv.slice(0,n).map(m=>m[0]),k=fk(L.join(' '));if(FT[k])return FT[k];const g=new Chess();L.forEach(m=>g.move(m));return FT[k]=g.fen()};"""+h[j:]
r("(()=>{const g=new Chess();s.m.split(' ').forEach(m=>g.move(m));return g.fen()})()","fenOf(s.m.split(' ').map(m=>[m]),999)")
r("PUZZLES.forEach(p=>{const g=p.fen?new Chess(p.fen):new Chess();if(p.m)p.m.split(' ').forEach(s=>g.move(s));p.start=g.fen();","const PST=@@PST@@;PUZZLES.forEach((p,i)=>{if(PST[i])p.start=PST[i];else{const g=p.fen?new Chess(p.fen):new Chess();if(p.m)p.m.split(' ').forEach(s=>g.move(s));p.start=g.fen()}")
# 2. mode leger
import re
n=len(re.findall(r"const calm=\(\)=>matchMedia\('\(prefers-reduced-motion:reduce\)'\)\.matches\|\|",h));assert n==1
h=h.replace("const calm=()=>matchMedia('(prefers-reduced-motion:reduce)').matches||","const calm=()=>matchMedia('(prefers-reduced-motion:reduce)').matches)||")
r("const calm=()=>matchMedia(","let LITE=false,ANIM='';try{const L=localStorage;/* l'ancien reglage « Toujours » se lisait a l'envers */if(L.getItem('lt')){if(L.getItem('anim')==null)L.setItem('anim','1');L.removeItem('lt')}ANIM=L.getItem('anim')||'';LITE=ANIM=='0'}catch(e){}\nconst calm=()=>LITE||(ANIM!='1'&&matchMedia(")
r("document.documentElement.style.setProperty(k,v)}\nconst pv","document.documentElement.style.setProperty(k,v);MB.reset()}\nconst pv") if "setProperty(k,v)}\nconst pv" in h else None
i=h.index('function wear(i)');h=h[:i]+open('studio/opt.js').read()+"setLite(ANIM);\n"+h[i:]
i=h.index("for(const k in d)document.documentElement.style.setProperty('--'+k,d[k]);");L="for(const k in d)document.documentElement.style.setProperty('--'+k,d[k]);";h=h[:i]+L+'MB.reset();'+h[i+len(L):]
r("matchMedia('(prefers-reduced-motion:reduce)').matches||!document.body.animate||$('#intro'))return;","calm()||$('#intro'))return;")
r("route();if(!window.claude?.hot?.data)intro();","{const t=performance.now();route();if(!LITE&&ANIM=='')try{localStorage.setItem('lents',performance.now()-t>260?+(localStorage.getItem('lents')||0)+1:0)}catch(e){}}if(!window.claude?.hot?.data)intro();")
r("<h2 class=\"sec\">Compte et sauvegarde</h2>","<h2 class=\"sec\">Animations</h2><p class=\"foot\" id=\"ltt\">${animTxt()}</p><div class=\"chips\" id=\"ltc\">${[['','Auto'],['1','Activées'],['0','Coupées']].map(([v,t])=>`<button data-v=\"${v}\" aria-pressed=\"${v==ANIM}\">${t}</button>`).join('')}</div><h2 class=\"sec\">Compte et sauvegarde</h2>")
r("$('#fps').onsubmit=","$('#ltc').onclick=e=>{const b=e.target.closest('[data-v]');if(!b)return;setLite(b.dataset.v);$('#ltt').textContent=animTxt();document.querySelectorAll('#ltc button').forEach(x=>x.setAttribute('aria-pressed',x==b))};\n $('#fps').onsubmit=")
# 3. ne pas redessiner tout l'accueil quand les problemes arrivent
r("(!/^#[omsjleix]/.test(location.hash)&&!$('#list').hidden&&scrollY<40&&!$('#intro')))route()","(!/^#[omsjleix]/.test(location.hash)&&!$('#list').hidden&&scrollY<40&&!$('#intro')&&!(location.hash.length<2&&!(P.last&&P.last.p)&&!Object.keys(P.p).length)))route()")
# 4. memoire du moteur
r('TT.size>4e5','TT.size>1.5e5')
# premiere visite
i=h.index("addEventListener('hashchange',()=>{if(skip)");h=h[:i]+open('studio/ob.js').read()+h[i:]
r("if(!window.claude?.hot?.data)intro();","if(OBT)onboard();if(!window.claude?.hot?.data)intro();")
r("wear(P.set);setTh()}","wear(P.set);setTh();if(R.ob||R.lvl!=null||R.xp>0){P.ob=1;if($('#ob')&&A.obx&&!A.obf)A.obx()}}")
r("Revoir l'animation d'ouverture</button><br>","Revoir l'animation d'ouverture</button><br><button id=\"rob\" style=\"text-decoration:underline;min-height:44px\">Revoir la présentation</button><br>")
r("$('#re').onclick=","$('#rob').onclick=()=>onboard(1);$('#re').onclick=")
# 5. polices sans bloquer l'affichage
r('&display=swap" rel="stylesheet">','&display=swap" rel="stylesheet" media="print" onload="this.media=\'all\'">')
# 6. anciens dessins jamais affiches
for k in ['aN','aQ','aK','aR','aB','aP','aM']:h=re.sub(r'<symbol id="%s"[ >].*?</symbol>'%k,'',h,flags=re.S)
if '#socle"' not in h:h=re.sub(r'<g id="socle">.*?</g>','',h,flags=re.S)
if '#socleM"' not in h:h=re.sub(r'<g id="socleM">.*?</g>','',h,flags=re.S)
# 7. vieux navigateurs : une valeur simple avant chaque valeur moderne
i=h.index('<style>');j=h.index('</style>',i);c=h[i:j]
def fb(m):
    p,v,e=m.group(1),m.group(2),m.group(3)
    if p.startswith('--'):return m.group(0)
    w=v
    for _ in range(4):
        w=re.sub(r'color-mix\(in srgb,\s*(var\(--[\w]+\)|#\w+)[^()]*(?:var\([^)]*\))?[^()]*\)',r'\1',w)
        w=re.sub(r'light-dark\(((?:[^(),]|\([^()]*\))*),((?:[^(),]|\([^()]*\))*)\)',r'\2',w)
    w=re.sub(r'([\d.]+)dvh',r'\1vh',w)
    return f'{p}:{w};{p}:{v}{e}' if w!=v and 'color-mix' not in w and 'light-dark' not in w else m.group(0)
c=re.sub(r'(?<=[{;])([\w-]+):([^;{}]*(?:color-mix|light-dark|dvh)[^;{}]*)([;}])',fb,c)
c+="""
/* ===== vitesse ===== */
.mb{display:block;width:100%;aspect-ratio:1;border-radius:10px;background:var(--sqd)}#list .it>.mb{margin-left:0}
.grid .it{content-visibility:auto;contain-intrinsic-size:auto 170px auto 260px}.grid.tcs .it{content-visibility:visible}
.lite *,.lite *::before,.lite *::after{animation:none!important;transition:none!important;text-shadow:none!important}.lite :is(.it,.cont,.mn,.vd,.gm,.bl button,.act,#tabs>*,.pv,#board,.kv0,.sh,.unl>div){box-shadow:none!important}.lite .lk .pv{filter:none;opacity:.45}
"""
c+=open('studio/hover.css').read()+open('studio/ob.css').read()
h=h[:i]+c+h[j:]
open('studio/app.html','w').write(h.replace('@@FT@@','{}').replace('@@PST@@','[]'))
subprocess.run(['python3','studio/build.py'],check=True)
# table des positions, calculee une fois ici plutot que sur le telephone
g=open('studio/maquette/index.html').read()
a="function wear(i)";assert g.count(a)==1
g=g.replace(a,"window.__PS=PUZZLES.map(p=>p.start);window.__FT=()=>{for(const o of OPENINGS){fenOf(o.vars[0].mv,parse(o.trunk).length);fenOf(o.vars[0].mv,5);for(const v of o.vars)fenOf(v.mv,99)}for(const l of LESS)for(const s of l.s)if(s.m)fenOf(s.m.split(' ').map(m=>[m]),999);return FT};\n"+a)
os.makedirs('studio/tmp',exist_ok=True);open('studio/tmp/x.html','w').write('<!doctype html><meta charset=utf-8>'+g)
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8177','-d','studio/tmp'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(.8)
try:
    with sync_playwright() as p:
        b=p.chromium.launch();q=b.new_page();q.route('**/*googleapis*',lambda x:x.abort());q.on('pageerror',lambda e:print('ERR',e));q.goto('http://localhost:8177/x.html');q.wait_for_timeout(800);T=q.evaluate('window.__FT()');PS=q.evaluate('window.__PS')
finally:s.kill()
print(len(T),'positions',len(json.dumps(T,separators=(',',':'))))
open('studio/app.html','w').write(h.replace('@@FT@@',json.dumps(T,separators=(',',':'))).replace('@@PST@@',json.dumps(PS,separators=(',',':'))))
