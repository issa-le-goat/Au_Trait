"""Les succes, a la place des cartes et des arenes. Logos : outils/logos.py"""
import json
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
S=json.load(open('studio/succes.json'));D=S.pop('defs')
r("function coachCard(){","const SUC="+json.dumps(S,ensure_ascii=False,separators=(',',':'))+";\n"+open('studio/succes.js').read()+"function coachCard(){")
r("if(h=='film')return pageFilm();","if(h=='succes')return pageSu();if(h=='film')return pageFilm();")
r("""</div></div></header><div class="g"><div class="in"><div class="mn">${[['progres','Mes progrès'""","""</div></div></header><div class="g"><div class="in">${suProfil()}<div class="mn">${[['progres','Mes progrès'""")
r("['positions','Mes positions gardées','Profil','wB'],","['succes','Mes succès','Profil','wQ'],['positions','Mes positions gardées','Profil','wB'],")
r("setTimeout(()=>{try{serNote(nom)}catch(e){}},0);","setTimeout(()=>{try{serNote(nom);if(nom!='succes_gagne')suNote()}catch(e){}},0);")
r("gouFusion(R);","gouFusion(R);if(R.su){const a=P.su||{};P.su={...a};for(const k in R.su)P.su[k]=a[k]===undefined?R.su[k]:a[k]&&R.su[k]?a[k]<R.su[k]?a[k]:R.su[k]:''}")
r("un('ser',serVal);","un('ser',serVal);dic('su',(x,k)=>SUC[k]&&(x===''||hJ(x)));")
i=h.rindex('</style>\n<svg width')
h=h[:i]+""".sul svg,.sui svg,.sup1 svg,#sua svg{overflow:hidden}.lh{fill:var(--lG,var(--lh));stroke:var(--lG,var(--lh));stroke-width:4;stroke-linejoin:round}.lp{stroke-width:1.7;stroke-linejoin:round;stroke-linecap:round}.lus{fill:#ecbd45}
.sul button:not(.fait),.suf:not(.fait) .sui,.sup1 i:not(.fait){--lG:var(--z1);--lW:var(--z1);--lN:var(--z1);--lw:color-mix(in srgb,var(--zx) 62%,var(--lG));--ln:color-mix(in srgb,var(--zx) 62%,var(--lG));--lA:color-mix(in srgb,var(--zx) 20%,var(--lG));--lS:color-mix(in srgb,var(--zx) 9%,var(--lG));--lI:color-mix(in srgb,var(--zx) 36%,var(--lG))}.sul button:not(.fait) .lus,.suf:not(.fait) .lus,.sup1 i:not(.fait) .lus{fill:none}
.sul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(30%,132px),1fr));gap:20px 14px}.sul button{display:block;width:100%;text-align:left;color:var(--zx);padding:0;border-radius:14px}.sug .sec{margin:34px 0 14px}.sul svg{display:block;width:100%;border-radius:11%;margin-bottom:9px;transition:transform .16s var(--e)}.sul button:active svg{transform:scale(.96)}.sul b{display:block;font-size:15px;line-height:1.2}.sul small{display:block;font-size:13px;line-height:1.3;opacity:.8;margin-top:3px}.fait svg{box-shadow:0 0 0 1px rgb(var(--zxr)/.2)}.sul .or:not(.fait) svg{box-shadow:0 0 0 2px #dfa91f}.sul .neuf::after{content:'Nouveau';display:inline-block;margin-top:5px;padding:2px 8px;border-radius:7px;background:var(--zx);color:var(--zq);font-size:12px;font-weight:700}
.suf{width:min(100%,380px);max-height:92dvh;overflow:auto;background:var(--z2);color:var(--zx);border-radius:22px;padding:20px;display:grid;gap:8px}.suf p{margin:0}.suf h2{margin:8px 0 0;font-size:28px;line-height:1.08;outline:none}.sui svg{display:block;width:100%;max-width:300px;margin:0 auto;border-radius:11%}.suf.or:not(.fait) .sui svg{box-shadow:0 0 0 3px #dfa91f}.sud{font-weight:600}.suj{display:grid;grid-template-columns:1fr auto;gap:12px;align-items:center}.suj i{height:10px;border-radius:5px;background:rgb(var(--zxr)/.16);overflow:hidden}.suj u{display:block;height:100%;border-radius:5px;background:var(--zx);transform-origin:0 0}.suf .fd{margin-top:8px}.suf .act{margin:0;flex:1}
#sua{position:fixed;z-index:64;top:calc(var(--sat,env(safe-area-inset-top,0px)) + 10px);left:50%;transform:translateX(-50%);width:min(calc(100vw - 24px),380px)}#sua button{display:flex;align-items:center;gap:14px;width:100%;padding:10px;border-radius:18px;background:#12141b;color:#fff;text-align:left;box-shadow:0 18px 40px -12px rgb(0 0 0/.8),inset 0 0 0 1px rgb(255 255 255/.16)}#sua.or button{background:#2b1d04;box-shadow:0 18px 40px -12px rgb(0 0 0/.8),inset 0 0 0 2px #dfa91f}#sua svg{width:72px;height:72px;flex:none;border-radius:9px}#sua b{display:block;font-size:19px;line-height:1.15}#sua small{display:block;opacity:.85}
.sup{display:grid;gap:12px;width:100%;margin-top:20px;padding:16px;border-radius:18px;background:var(--z1);color:var(--zx);text-align:left}.sup0{display:flex;justify-content:space-between;align-items:baseline}.sup0 b{font-size:20px}.sup1{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;max-width:460px}.sup1 svg{display:block;width:100%;border-radius:11%}.sup1 i:not(.fait){--lG:var(--z2);--lW:var(--z2);--lN:var(--z2)}
"""+h[i:]
i=h.rindex('</style>\n<svg width')+9;h=h[:i]+D+'\n'+h[i:]
open('studio/app.html','w').write(h)
