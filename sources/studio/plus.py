import re
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
# styles
r("/* mouvements */","""/* sets, coach, xp */
.fix{--wf:#fff;--wo:#111;--bf:#111;--bo:#000;--bl:#fff}
.xpb{height:14px;width:min(260px,60%);border-radius:8px;background:rgb(255 255 255/.18);overflow:hidden;margin-top:16px}.xpb i{display:block;height:100%;background:var(--co);border-radius:8px;transform-origin:0 50%;animation:ar .7s var(--e)}
.lvb{padding:0;display:grid;grid-template-columns:auto 1fr;align-items:center;gap:0 12px;width:min(190px,48%);min-height:44px;margin-bottom:auto;text-align:left;font-weight:700;font-size:15px;color:#fff}.lvb .xpb{width:100%;height:10px;margin:0}
.pv{display:block;position:relative;aspect-ratio:1;border-radius:10px;overflow:hidden;background:var(--tx),conic-gradient(var(--sqd) 25%,var(--sql) 0 50%,var(--sqd) 0 75%,var(--sql) 0) 0 0/50% 50%;box-shadow:0 10px 22px -14px rgb(4 30 33/.7)}.pv svg,.it .pv svg{position:absolute;width:25%;height:25%;box-shadow:none;border-radius:0}
.lk .pv{filter:grayscale(1) brightness(.62)}.lk::after{content:"";position:absolute;left:50%;top:0;width:44px;aspect-ratio:1;margin:calc(50% - 22px) -22px;background:#fff;-webkit-mask:var(--ld) center/contain no-repeat;mask:var(--ld) center/contain no-repeat;--ld:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M6 10V8a6 6 0 0 1 12 0v2h1a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V11a1 1 0 0 1 1-1zm3 0h6V8a3 3 0 0 0-6 0z'/%3E%3C/svg%3E")}.lk{position:relative;cursor:default}
.sets [aria-pressed=true] .pv{outline:4px solid var(--co);outline-offset:3px}
.co{display:grid;grid-template-columns:58px minmax(0,1fr);gap:12px;align-items:end}.co .kv0{width:58px;height:58px;display:block}
.bul{position:relative;background:var(--card);border-radius:16px 16px 16px 4px;padding:12px 14px;font-size:15px;line-height:1.45}.ask.bul{background:light-dark(#ffe6de,#45241b);font-size:16px}
@keyframes kin{from{transform:translateY(30%) scale(1.1,.6)}60%{transform:translateY(-6%) scale(.95,1.08)}}.kv0.in{animation:kin .42s ease-out;transform-origin:50% 100%}
.big0{grid-template-columns:84px minmax(0,1fr);margin-top:22px}.big0 .kv0{width:84px;height:84px}
.lv{display:grid;gap:8px;margin-top:10px}.lv button{min-height:46px;border-radius:12px;background:var(--btn);color:var(--bti);font-weight:600;transition:transform .15s var(--e)}.lv button:active{transform:scale(1.03,.92)}
.pl{margin-top:12px;display:grid;gap:2px}.pl button{display:grid;grid-template-columns:28px minmax(0,1fr) auto;gap:12px;align-items:center;text-align:left;min-height:60px;padding:8px 4px;border-bottom:1px solid var(--line)}.pl b{display:block;line-height:1.25}.pl small{display:block;font-size:14px;color:var(--soft);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.pl em{font-style:normal;font-weight:700;font-variant-numeric:tabular-nums}
.pl i{width:26px;height:26px;border-radius:6px;box-shadow:inset 0 0 0 2px var(--soft)}.pl .ok i{background:var(--ok);box-shadow:none;position:relative}.pl .ok i::after{content:"";position:absolute;left:9px;top:4px;width:6px;height:12px;border:solid var(--bg);border-width:0 3px 3px 0;transform:rotate(42deg)}
.chg{min-height:44px;font-size:14px;color:var(--soft);text-decoration:underline;padding:0}
.xpt{position:fixed;z-index:30;left:50%;top:calc(env(safe-area-inset-top,0px) + 8px);transform:translateX(-50%);background:#0b2224;color:#fff;border-radius:16px;padding:9px 16px 11px;display:grid;grid-template-columns:auto auto;gap:4px 14px;align-items:baseline;box-shadow:0 14px 30px -10px rgb(0 0 0/.6),0 0 0 1px rgb(255 255 255/.15);pointer-events:none;white-space:nowrap}.xpt b{font:800 20px/1 Gabarito,Figtree,sans-serif;color:#ff9a80}.xpt span{font-size:14px}.xpt i{grid-column:1/-1;height:6px;border-radius:3px;background:rgb(255 255 255/.18);overflow:hidden}.xpt u{display:block;height:100%;background:#ff7d5e;transform-origin:0 50%}
.unl{position:fixed;inset:0;z-index:31;background:rgb(3 18 20/.72);display:grid;place-items:center;padding:20px}.unl>div{background:var(--bg);border-radius:24px;padding:20px;width:min(340px,100%);text-align:center}.unl .kv0{width:92px;height:92px;margin:-66px auto 4px;display:block}.unl h2{font-size:32px;font-weight:800}.unl p{margin:6px 0 14px}.two{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:16px}.two button{min-height:50px;border-radius:14px;background:var(--card);font-weight:700}.two .pri{background:var(--co);color:#1d0d08}
.chips{display:flex;gap:8px;overflow-x:auto;padding-block:14px 4px;scrollbar-width:none}.chips button{flex:none;min-height:44px;padding:0 16px;border-radius:22px;background:var(--card);font-weight:600;font-size:15px;transition:transform .15s var(--e)}.chips button:active{transform:scale(1.06,.9)}.chips [aria-pressed=true]{background:var(--btn);color:var(--bti)}
.vd{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));column-gap:24px}.vd a{display:grid;grid-template-columns:48px minmax(0,1fr);gap:14px;align-items:center;min-height:68px;color:inherit;text-decoration:none;border-bottom:1px solid var(--line)}.vd i{width:48px;height:48px;border-radius:14px;display:grid;place-items:center;color:#fff;font:800 24px/1 Gabarito,Figtree,sans-serif}.vd b{display:block;font-size:17px}.vd small{font-size:14px;color:var(--soft)}
.thumb{position:absolute;inset:4px auto 4px 4px;border-radius:12px;background:var(--btn);width:calc((100% - 8px)/var(--n));transform:translateX(calc(var(--i)*100%))}
#tabs .thumb{inset:6px auto 6px 6px;width:calc((100% - 12px)/5);border-radius:18px;background:var(--co)}
.ply{background:var(--co)!important}.ply::before{content:"";border:solid transparent;border-width:9px 0 9px 15px;border-left-color:#1d0d08;margin-left:4px}.vd b{line-height:1.25}.vd a{padding-block:10px}.cha{display:block;font-weight:600;font-size:15px;color:var(--acc)}
.bl{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,320px),1fr));column-gap:26px;margin-top:8px}.bl button{display:grid;grid-template-columns:68px minmax(0,1fr);gap:14px;align-items:center;text-align:left;padding:12px 0;border-bottom:1px solid var(--line);transition:transform .15s var(--e)}.bl button:active{transform:scale(1.02,.95)}.bl .kv0{width:68px;height:68px}.bl b{display:block;font:800 21px/1.1 Gabarito,Figtree,sans-serif}.bl small{display:block;font-size:14px;color:var(--soft);line-height:1.35;margin-top:2px}.bl em{display:flex;align-items:center;gap:3px;font-style:normal;font-size:13px;font-weight:600;margin-top:6px}.bl em i{width:9px;height:9px;border-radius:2px;background:light-dark(#c3d5d1,#2a4d50)}.bl em .on{background:var(--acc)}.bl em span{margin-left:7px}
.fm{display:grid;justify-items:start;padding-block:20px}.fm label,.fm .lb{font-weight:600;margin-top:16px}.fm input:not([type=range]){width:100%;min-height:48px;font:inherit;font-size:16px;color:var(--ink);background:var(--card);border:1px solid var(--line);border-radius:12px;padding:0 14px;margin-top:6px}.fm input[type=range]{width:100%;height:44px;accent-color:var(--co)}.fm .kv0{width:96px;height:96px}.fm .chips{max-width:100%}#bp button{padding:0 8px;min-height:52px;background:#4f8b8d}#bp [aria-pressed=true],#bcl [aria-pressed=true]{outline:3px solid var(--acc);outline-offset:2px}#bcl{padding:14px 4px 6px}#bcl button{width:44px;padding:0}
#panel .bul .say+.say,#panel .bul p+p{margin-top:8px}.bul .say.o b{background:light-dark(#fff,#24464a)}.say em{font-style:normal;font-weight:700;font-size:13px;padding:2px 8px;border-radius:7px;margin-right:4px;white-space:nowrap}.q0{background:#0b6b50;color:#fff}.q1{background:#2f7d86;color:#fff}.q2{background:#ffd23f;color:#2b2200}.q3{background:#e8762c;color:#1d0d00}.q4{background:#c22a1c;color:#fff}
#vo{margin-left:auto;margin-right:-8px;display:grid;place-items:center}.bar>div{flex:1}
#panel .co{align-items:start}#panel .co .kv0{align-self:start}
/* mouvements */""")
r("""
.seg::before{content:"";position:absolute;inset:4px auto 4px 4px;width:calc((100% - 8px)/3);border-radius:12px;background:var(--btn);transform:translateX(calc(var(--i)*100%));transition:transform .28s var(--e)}""","\n.seg{touch-action:pan-y}")
r("grid-template-columns:repeat(3,1fr);z-index:5;","grid-template-columns:repeat(5,1fr);z-index:5;touch-action:pan-y;")
r("width:min(360px,calc(100% - 32px))","width:min(500px,calc(100% - 20px))")
r("font-size:13px;transition:background .2s}","font-size:13px;position:relative;z-index:1;padding:0}")
r("#tabs [aria-current]{color:#1d0d08;background:var(--co)}","#tabs [aria-current]{color:#1d0d08}.seg button{transition:color .3s}")
r("background:conic-gradient(var(--sqd) 25%,var(--sql) 0 50%,var(--sqd) 0 75%,var(--sql) 0) 0 0/25% 25%}","background:var(--tx,none),conic-gradient(var(--sqd) 25%,var(--sql) 0 50%,var(--sqd) 0 75%,var(--sql) 0) 0 0/25% 25%}")
r("background:#e3ece6;border-radius:10px;aspect-ratio:1}","background:var(--sqd);border-radius:10px;aspect-ratio:1}")
# pieces variables : le bloc @@PIECES@@ est traite au build
r("path fill=\"#5b9294\" d=","path fill=\"var(--sqd)\" d=");r("fill=\"#e3ece6\"/><path","fill=\"var(--sql)\"/><path")
r("""h+=`<use href="#${c<'a'?'w':'b'}${c.toUpperCase()}" x""","""h+=`<use href="#${H((c<'a'?'w':'b')+c.toUpperCase())}" x""")
r('<use href="#${want[s]}"/>','<use href="#${H(want[s])}"/>')
r('<use href="#${g.turn()}${k.toUpperCase()}"/>','<use href="#${H(g.turn()+k.toUpperCase())}"/>')
r("${i%2?'#e3ece6':'#1f5557'}","${i%2?'var(--sql)':'color-mix(in srgb,var(--sqd) 62%,#000)'}");r("${i%2?'#1f5557':'#e3ece6'}","${i%2?'color-mix(in srgb,var(--sqd) 62%,#000)':'var(--sql)'}")
r("background:${['#ff7d5e','#fff','#0c3a3e','#ffd23f'][i%4]}","background:${['#ff7d5e','var(--wf)','var(--bf)','#ffd23f'][i%4]}")
r(" /* eclats de cases depuis"," redo(){for(const s in this.ps)this.ps[s].e.firstChild.firstChild.setAttribute('href','#'+H(this.ps[s].k));this.paint()},\n /* eclats de cases depuis")
r("shake(){","shake(){mood='oups';")
# module plus
r("const B={flip:false,",open('studio/engine.js').read().split('if(typeof module')[0]+open('studio/plus.js').read()+"\nwear(P.set);\nconst B={flip:false,")
# onglets
r("['mats','Mats','wK']]","['jouer','Jouer','wP'],['mats','Mats','wK'],['sets','Sets','wR']]")
r("$('#tabs').innerHTML=TABS.map(","const ti=TABS.findIndex(t=>t[0]==tab),t0=A.ti??ti;A.ti=ti;$('#tabs').className='fix';$('#tabs').innerHTML=`<span class=\"thumb\" style=\"--i:${ti}\"></span>`+TABS.map(")
r("</svg>${t[1]}</button>`).join('')}","</svg>${t[1]}</button>`).join('');const th=$('#tabs .thumb');slide(th,t0,ti);drag($('#tabs'),th,5,()=>ti,(b,p)=>{A.ti=p;if(b==ti)slide(th,p,ti);else go(TABS[b][0])})}")
r("document.addEventListener('click',e=>{","document.addEventListener('click',e=>{if(e.target.closest('[data-mv]'))return;")
r("if(h=='mats')return pageM();","if(h=='mats')return pageM();if(h=='sets')return pageS();if(h=='jouer')return pageJ();if(h=='partie')return playB();if(h=='mon-bot')return pageMB();")
r("aK:'0 0 240 382'}","aK:'0 0 240 382',aR:'0 0 240 332'}");r("aK:360}","aK:360,aR:310}");r("aK:376}","aK:376,aR:326}")
r('<symbol id="aK"','<symbol id="aR" viewBox="20 0 240 326"><use href="#socle"/><path d="M80 250Q98 170 96 108H174Q172 170 190 250Q135 262 80 250z" fill="url(#ib)"/><path d="M78 112q57 14 114 0l-6-14q-51 10-102 0z" fill="url(#ib)"/><path d="M72 34H98V52H121V34H149V52H172V34H198V98Q135 112 72 98z" fill="url(#ib)"/><path d="M72 98q63 14 126 0" fill="none" stroke="#2f6467" stroke-width="3" opacity=".6"/></symbol>\n<symbol id="aK"')
r("<p>${sub}</p></div></header>","<p>${sub}</p></div>${window.speechSynthesis?`<button id=\"vo\" aria-pressed=\"${!!P.vo}\" aria-label=\"Voix du coach\">${vicon()}</button>`:''}</header>")
r("$('#bk').onclick=()=>go(back);","$('#bk').onclick=()=>go(back);if($('#vo'))$('#vo').onclick=()=>{P.vo=P.vo?0:1;save();$('#vo').innerHTML=vicon();$('#vo').setAttribute('aria-pressed',!!P.vo);sp0='';if(P.vo)speak();else speechSynthesis.cancel()};")
r("function route(){T++;","function route(){T++;if(window.speechSynthesis)speechSynthesis.cancel();")
# coach dans le panneau
r("const w=$('#panel h2.good');if(w&&","coach();const w=$('#panel h2.good');if(w&&")
# gains
r("const good=mode=='test'&&err==0;P.o[key]=","const good=mode=='test'&&err==0,was=P.o[key]||0;if(!paid){paid=1;gain(good?(was<2?50:10):was?5:20,'v')}P.o[key]=")
r("let ply=0,err=0,","let paid=0,ply=0,err=0,")
r("const fin=()=>{done=true;","const fin=()=>{done=true;gain(P.p[p.k]?2:Math.round((10+10*LV(p))*(help?.5:1)),'p');")
r("state='fini';P.p[p.k]=1;save();","state='fini';gain(P.p[p.k]?3:15+5*LV(p),'m');P.p[p.k]=1;save();")
r("if(!helped){P.m[id]=","if(!demo)gain(helped?5:P.m[id]?15:60,'m');if(!helped){P.m[id]=")
# accueil
r("'Apprends chaque coup, et pourquoi on le joue.','','aN','home')","'Apprends chaque coup, et pourquoi on le joue.',`<button class=\"lvb\" data-go=\"sets\">Niveau ${lvOf(P.xp)}<span class=\"xpb\"><i style=\"display:block;transform:scaleX(${lvOf(P.xp)<SETS.length?(P.xp-need(lvOf(P.xp)))/(need(lvOf(P.xp)+1)-need(lvOf(P.xp))):1})\"></i></span></button>`,'aN','home')")
r('<i aria-hidden="true"></i></button><div class="nums">','<i aria-hidden="true"></i></button><div id="kc">${coachCard()}</div><div class="nums">')
r(".map(([v,t])=>`<button data-v=\"${v}\">${t}</button>`).join('')}</div>",".map(([v,t])=>`<button data-v=\"${v}\">${t}</button>`).join('')}<span class=\"thumb\" style=\"--n:3\"></span></div>")
r("$('.seg').style.setProperty('--i',SG.findIndex(s=>s[0]==P.seg));","")
r("}[P.seg]};sg();","}[P.seg]};sg();const si=()=>SG.findIndex(s=>s[0]==P.seg),th=$('.seg .thumb');th.style.setProperty('--i',si());const sw=(b,p)=>{const a=p??si();P.seg=SG[b][0];save();sg();slide(th,a,b)};drag($('.seg'),th,3,si,sw);const kc=()=>{$('#kc').onclick=e=>{const b=e.target.closest('[data-lvl]');if(b){P.lvl=+b.dataset.lvl;save()}else if(e.target.id=='chg')P.lvl=null;else return;$('#kc').innerHTML=coachCard()}};kc();")
r("const b=e.target.closest('button');if(b){P.seg=b.dataset.v;save();sg()}};$('#re')","const b=e.target.closest('button');if(b&&!$('.seg').dataset.mv)sw(SG.findIndex(s=>s[0]==b.dataset.v))};$('#re')") if h.count("const b=e.target.closest('button');if(b){P.seg=b.dataset.v;save();sg()}};$('#re')") else r("const b=e.target.closest('button');if(b){P.seg=b.dataset.v;save();sg()}};","const b=e.target.closest('button');if(b&&!$('.seg').dataset.mv)sw(SG.findIndex(s=>s[0]==b.dataset.v))};")
r("ctl([['Revoir',()=>playO(o,vi,'learn')],","ctl([['Revoir',()=>playO(o,vi,'learn')],['Jouer la suite',()=>{A.from={o:o.id,n:vi};go('jouer')}],")
r("D[k]++;","D[k]=(D[k]||0)+1;")
r("${coachCard()}</div>","${coachCard()}</div>") if 0 else None
# videos
r("'Apprendre à la contrer'}</button>`:''}</div></div>`)}","'Apprendre à la contrer'}</button>`:''}${vids(o)}</div></div>`)}")
r('<div class="dam">','<div class="dam fix">')
r("(P.last&&P.last.p&&!/^#[om]/","(!/^#[oms]/")
r("on s'entraîne aux mats de base","on débloque 50 sets d'échiquier avec de l'expérience, guidé par un coach dessiné, et on joue contre des bots de huit niveaux, et on s'entraîne aux mats de base") if h.count("on s'entraîne aux mats de base")==1 else None
open('studio/app.html','w').write(h)
