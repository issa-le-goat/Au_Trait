"""C1 : le duel express."""
import json
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
E=json.load(open('studio/express.json'))
r("function coachCard(){","/* positions du duel express : coups depuis le debut, ouverture, note du moteur */\nconst EXP="+json.dumps([{'o':x['o'],'m':x['m'],'e':x['e']} for x in E],separators=(',',':'))+";\n"+open('studio/express.js').read()+"function coachCard(){")
r("if(h=='defier')return pageDefier();","if(h=='express')return pageX();if(h=='express-duel')return playX();if(h=='defier')return pageDefier();")
r("${G?'<button class=\"act\" id=\"res\">Reprendre ma partie</button>':''}</div></header><div class=\"g\"><div class=\"in\">${f?","${G?'<button class=\"act\" id=\"res\">Reprendre ma partie</button>':''}</div></header><div class=\"g\"><div class=\"in\">${f?'':`<button class=\"xca\" data-go=\"${xOk()?'express-duel':'express'}\"><svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><circle cx=\"12\" cy=\"13.500\" r=\"7.500\"/><path d=\"M12 9.500v4l2.500 1.500M9.500 2.500h5\"/></svg><span><b>${xOk()?'Reprendre le duel express':'Duel express'}</b><small>Une bataille de trois minutes au plus</small></span></button>`}${f?")
# reprise depuis l'accueil
r(" const d=typeof s10Rep=='function'&&s10Rep();if(d)return d;"," if(xOk()){const Q=P.xq,g=new Chess();let l=null;for(const s of Q.m)if(!(l=g.move(s)))break;const b=bots().find(x=>x.id==Q.b);if(l)return{go:'express-duel',f:g.fen(),l,flip:Q.me=='b',t:`Ton duel contre ${b.n}`,b:'Reprendre le duel'}}\n const d=typeof s10Rep=='function'&&s10Rep();if(d)return d;")
r("un('ser',serVal);","un('ser',serVal);un('xh',x=>int(x,0,1));un('xb',x=>txt(x,20)&&/^\\w+$/.test(x));un('xs',x=>ob(x)&&hJ(x.j)&&int(x.n,0,999));un('xv',x=>Array.isArray(x)&&x.length<=40&&x.every(y=>int(y,0,99)));")
i=h.rindex('</style>\n<svg width')
h=h[:i]+""".xca{display:flex;align-items:center;gap:16px;width:100%;margin-top:20px;padding:16px 18px;border-radius:18px;background:var(--z1);color:var(--zx);text-align:left}.xca svg{width:40px;height:40px;flex:none;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}.xca b{display:block;font-size:19px}.xca small{font-size:14px;opacity:.8}
#xl button[aria-pressed=true]{box-shadow:inset 0 0 0 3px var(--za)}.xgo{position:sticky;bottom:calc(var(--sab,env(safe-area-inset-bottom,0px)) + 96px);margin-top:18px;z-index:2}.xgo .act{margin:0;width:100%;max-width:420px}
#moves.xmo{display:block;border:0;background:none;overflow:visible;min-height:0;padding-block:10px 0}.xho{display:grid;grid-template-columns:1fr 1fr;gap:10px;width:100%}.xh{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:8px 14px;border-radius:12px;background:var(--z1);color:var(--zx);min-width:0}.xh span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-size:14px}.xh b{font-size:24px;font-variant-numeric:tabular-nums}.xh.va{box-shadow:inset 0 0 0 2px var(--zx)}.xh.bas{background:#c22a1c;color:#fff}.xh.bas b::before{content:'! '}
.xvs{position:absolute;inset:0;z-index:6;display:grid;grid-template-columns:1fr auto 1fr;align-items:center;justify-items:center;background:rgb(12 13 18/.86);color:#fff;overflow:hidden;font-size:18px}.xvs div{display:grid;justify-items:center;gap:8px;text-align:center}.xvs svg{width:84px;height:84px}.xvs i{font-style:normal;opacity:.8}
.xfin{display:grid;gap:10px}.xfin p{margin:0}#xmo{display:grid;grid-template-columns:auto minmax(0,1fr);gap:14px;align-items:center}#xmo>:only-child{grid-column:1/-1}.xmi{width:104px;padding:0}.xmi svg{display:block;width:100%;border-radius:8px}.xpa{display:flex;flex-wrap:wrap;gap:8px;align-items:center}.xpa p{width:100%}.xpa .act{margin:0}#ctl.egal button{flex:1 1 0}
"""+h[i:]
open('studio/app.html','w').write(h)
