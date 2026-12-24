h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("/* ==== navigation : dix gestes ==== */","const TRC="+open('traces.json').read()+";\n"+open('studio/em.js').read()+"\n/* ==== navigation : dix gestes ==== */")
# lecon : couleurs + empreinte
r("<p><b>La suite :</b> ${v.plan}</p>`;$('#panel').innerHTML=h;","<p><b>La suite :</b> ${v.plan}</p>`;h=`${newEm(ot(key,1.6),pal(o.id),good&&A.gn==key?'Nouvelle empreinte':v.name,()=>openEm({id:key,t:v.name,u:o.name}))}`+h;$('#panel').innerHTML=h;")
r("const good=mode=='test'&&err==0,was=P.o[key]||0;","const good=mode=='test'&&err==0,was=P.o[key]||0;if(good&&was<2&&!paid)A.gn=key;")
# partie
r("function done(){P.game=null;","function done(){A.em=null;if(G.m.length>=12){const L0=(P.em||[]).slice(-2).map(e=>EMC.indexOf(emPal(e)));let pi;do pi=Math.random()*EMC.length|0;while(L0.includes(pi));A.em={m:G.m.join(' '),o:b.n,r:over,me,d:today(),p:pi};P.em=[...(P.em||[]),A.em].slice(-40)}P.game=null;")
r("||'Bonne partie.'))}\n  else{","||'Bonne partie.'))+(A.em?newEm(tsvg(tokens(G.m),emPal(A.em),me=='b',2.6),emPal(A.em),'L\\'empreinte de cette partie',(e=>()=>openEm(emOf(e)))(A.em)):'')}\n  else{")
r("const E=ERR();(R.err||[])","const Q=[...(P.em||[])];(R.em||[]).forEach(e=>{if(!Q.some(x=>x.m==e.m))Q.push(e)});if(Q.length)P.em=Q.sort((a,b)=>Date.parse(a.d.replace(/-/g,'/'))-Date.parse(b.d.replace(/-/g,'/'))).slice(-40);const E=ERR();(R.err||[])")
# acces
r("if(h=='sets')return pageS();","if(h=='sets')return pageS();if(h=='empreintes')return pageE();")
r("{'reviser','Mes révisions'","") if 0 else None
r("${[['sets','Mes sets',`","${[['empreintes','Mes empreintes',(P.em||[]).length?`${P.em.length} partie${P.em.length>1?'s':''} en images`:'Tes parties transformées en affiches'],['sets','Mes sets',`")
r("['sets','Sets d\\'échiquier','Profil','wR']","['empreintes','Mes empreintes, affiches de parties','Profil','wN'],['sets','Sets d\\'échiquier','Profil','wR']")
r("b.className='';ink()}","b.className='';ink()}")
r("[omsjlei]","[omsjleix]")
# intro : ruban du saut
r("top:${(ey+1.5)*k}px","top:${(ey+3.2)*k}px")
r("</div><svg viewBox=\"0 0 240 306\" width=\"${sw}\"","</div><svg class=\"rb\" width=\"${W}\" height=\"${H}\"></svg><svg class=\"kn\" viewBox=\"0 0 240 306\" width=\"${sw}\"")
r("const N=d.querySelector('svg'),S=","const N=d.querySelector('.kn'),RB=d.querySelector('.rb'),S=")
r(" N.style.transformOrigin='50% 100%';"," N.style.transformOrigin='50% 100%';{const X=a[0]+sw/2,Y=a[1]+s*.93,X2=b[0]+sw/2,Y2=b[1]+s*.93;RB.innerHTML=`<circle cx=\"${X}\" cy=\"${Y}\" r=\"${k*.17}\" fill=\"none\" stroke=\"#ff7d5e\" stroke-width=\"${k*.07}\"/><path pathLength=\"1\" d=\"M${X} ${Y}Q${X} ${Y2} ${X2} ${Y2}\" fill=\"none\" stroke=\"#ff7d5e\" stroke-width=\"${k*.2}\" stroke-linecap=\"round\" stroke-dasharray=\"1.01\"/>`;A(RB.lastChild,[{strokeDashoffset:1.01},{strokeDashoffset:0}],{duration:420,delay:440,easing:'ease-out'});A(RB,[{opacity:0},{opacity:1}],{duration:60,delay:430})}")
r("A(S,[{opacity:1},{opacity:0}],{duration:120});\n","A(S,[{opacity:1},{opacity:0}],{duration:120});A(RB,[{opacity:1},{opacity:0}],{duration:160});\n")
# style
r("/* mouvements */","""/* empreintes */
.tr{display:block;width:100%;overflow:visible}
@keyframes tl{from{stroke-dashoffset:1.02;opacity:0}8%{opacity:1}}@keyframes td{from{transform:scale(0)}70%{transform:scale(1.35)}}
.go .tl{stroke-dasharray:1.02;animation:tl .6s cubic-bezier(.4,0,.2,1) var(--t,0s) backwards}.go .td{transform-box:fill-box;transform-origin:50% 50%;animation:td .34s ease-out calc(var(--t,0s) + .4s) backwards}
.pst{display:flex;flex-direction:column;width:100%;height:100%;padding:12px 12px 14px;border-radius:18px;background:var(--pg);color:var(--pi);text-align:left;overflow:hidden;transition:transform .2s var(--e);box-shadow:0 16px 30px -20px rgb(4 30 33/.9)}.pst:active{transform:scale(.96)}.pst .tr{transition:transform .5s var(--e)}@media(hover:hover){.pst:hover{transform:translateY(-4px)}.pst:hover .tr{transform:scale(1.05) rotate(-2deg)}}
.pt{display:block;margin-top:12px}.pt b{display:block;font:800 21px/1.05 Gabarito,Figtree,sans-serif;letter-spacing:-.01em;text-wrap:balance}.pt small{display:block;font-size:14px;line-height:1.35;margin-top:5px}.pt em{display:block;font-style:normal;font-size:13px;font-weight:700;margin-top:8px}
.pst .pips i{background:color-mix(in srgb,var(--pi) 28%,transparent)}.pst .pips .v{background:linear-gradient(90deg,var(--pi) 50%,color-mix(in srgb,var(--pi) 28%,transparent) 0)}.pst .pips .s{background:var(--pi)}
.pst.off{background:var(--card);color:var(--ink);box-shadow:none}.pst.off .tr{filter:grayscale(1) contrast(.35) brightness(1.15);opacity:.55}
.grid.pg{gap:14px;grid-template-columns:repeat(auto-fill,minmax(min(158px,45%),1fr))}@media(min-width:760px){.grid.pg{grid-template-columns:repeat(auto-fill,minmax(215px,1fr));gap:20px}}
.nem{display:grid;grid-template-columns:104px 1fr;gap:16px;align-items:center;width:100%;padding:10px;border-radius:18px;background:var(--pg);color:var(--pi);text-align:left;transition:transform .15s var(--e)}.nem:active{transform:scale(1.02,.95)}.nem b{display:block;font:800 21px/1.1 Gabarito,Figtree,sans-serif}.nem small{font-size:14px}
#emp{position:fixed;inset:0;z-index:25;background:var(--pg);color:var(--pi);display:grid;grid-template-rows:minmax(0,1fr) auto;gap:18px;padding:calc(env(safe-area-inset-top,0px) + 62px) max(6vw,20px) calc(env(safe-area-inset-bottom,0px) + 26px);overflow:hidden}#emp .big1{display:grid;place-items:center;min-height:0}#emp .big1 .tr{width:auto;max-width:100%;height:100%;max-height:min(88vw,62dvh);aspect-ratio:1}#emp h2{font-size:clamp(34px,9vw,60px);font-weight:800;line-height:.98;letter-spacing:-.02em}#emp p{margin-top:8px;font-size:17px}#emp .tx{width:min(620px,100%);margin:auto}#emp .two{grid-template-columns:repeat(auto-fit,minmax(150px,1fr))}#emp .two button{background:var(--pi);color:var(--pg)}#emp .xx{position:absolute;right:max(4vw,12px);top:calc(env(safe-area-inset-top,0px) + 10px);width:48px;height:48px;padding:0}#emp .xx svg{width:28px;height:28px;margin:auto;display:block;fill:none;stroke:currentColor;stroke-width:2.600;stroke-linecap:round}
/* mouvements */""")
r(",.dam>*{animation:up",",.dam>*{animation:up")
r("on navigue par gestes,","chaque partie devient une empreinte, une affiche unique tracée par les déplacements des pièces, on navigue par gestes,")
open('studio/app.html','w').write(h)
