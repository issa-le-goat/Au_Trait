"""Des couleurs qui ont un sens : une couleur reservee aux reussites, un seul bouton plein par ecran, le theme Bleu vivant."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("const THS=[[",open('studio/couleurs.js').read()+"const THS=[[")
r("'#ff78b7','#5f7de0']];","'#ff78b7','#5f7de0'],['vivant','Bleu vivant','#13234a','#f5f8fc','#1f6bff',null,'#20356a']];")
# derive : la surface peut etre donnee, l'action ressort toujours d'au moins 3, la reussite est calculee
r("function derive(a,b,c,g){const W=","function derive(a,b,c,g,s){const W=")
r("c=till(c,W,x=>con(x,a)>=2.4);","c=till(c,W,x=>con(x,a)>=3);s=s||mx(a,W,.085);const zw=cuW(c,s);")
r("con(x,mx(a,W,.08))>=5)","con(x,s)>=5)")
r("z1:mx(a,W,.085),z2:mx(a,W,.045),z3:mx(a,W,.115),z5:mx(a,W,.2)","zw,zwi:con(zw,'#13234a')>=4.5?'#13234a':K,z1:s,z2:mx(a,s,.53),z3:mx(s,W,.034),z5:mx(s,W,.126)")
r("MB.reset();const y=d.zl==d.za?'#ffffff':'#ffd23f';","MB.reset();const y=d.zl==d.za?'#ffffff':d.zl;PS.v=(PS.v||0)+1;{const m=document.querySelector('meta[name=theme-color]');if(m)m.content=d.zg}")
r("con(x,b)>=4.8)","con(x,mx(b,a,.08))>=4.5&&con(x,b)>=4.8)");r("zs:mx(b,a,.2),","zs:till(mx(b,a,.2),W,x=>con(x,s)>=4.5),")
# les captures d'une empreinte sont neutres ; celles d'une empreinte gagnee prennent la couleur de reussite
r("d.zi=='#ffffff'?d.za:d.zl,'#ffffff',d.zl]","d.zi=='#ffffff'?d.zl:'#ffffff','#ffffff',d.zl]")
r("mx(d.zg,'#ffffff',.2),'#ffffff','#0b0c10',y,","mx(d.zg,'#ffffff',.2),'#ffffff','#0b0c10',mx(d.zl,'#ffffff',.4),")
r("const pv0=c=>","const gagne=(c,w)=>w?[c[0],c[1],c[2],'var(--zw)',c[4],c[5]]:c,pv0=c=>")
r("return anim?tsvg(TRC[id],pal(o.id),o.side=='b',anim):oc[id]=oc[id]||tsvg(TRC[id],pal(o.id),o.side=='b')}","const w=P.o[id]==2,k=id+w+PS.v,c=gagne(pal(o.id),w);return anim?tsvg(TRC[id],c,o.side=='b',anim):oc[k]=oc[k]||tsvg(TRC[id],c,o.side=='b')}")
r("const fulls=e=>({s:e.id?TRC[e.id]:tokens(e.m.split(' ')),c:e.id?pal(e.id.slice(0,e.id.lastIndexOf('-'))):emPal(e),","const fulls=e=>({s:e.id?TRC[e.id]:tokens(e.m.split(' ')),c:e.id?gagne(pal(e.id.slice(0,e.id.lastIndexOf('-'))),P.o[e.id]==2):gagne(emPal(e),e.r=='w'),")
r("const emSvg=e=>e.sv=e.sv||tsvg(tokens(e.m.split(' ')),emPal(e),e.me=='b');","const emSvg=e=>tsvg(tokens(e.m.split(' ')),gagne(emPal(e),e.r=='w'),e.me=='b');")
r("emC=e=>{if(!EMS.has(e.m))EMS.set(e.m,tsvg(tokens(e.m.split(' ')),emPal(e),e.me=='b'));return EMS.get(e.m)}","emC=e=>{const k=e.m+PS.v;if(!EMS.has(k))EMS.set(k,emSvg(e));return EMS.get(k)}")
r("newEm(tsvg(tokens(G.m),emPal(A.em),me=='b',2.6)","newEm(tsvg(tokens(G.m),gagne(emPal(A.em),A.em.r=='w'),me=='b',2.6)")
r("`data-em=\"${i}\"`)}","`data-em=\"${i}\"${e.r=='w'?' data-w':''}`)}")
r("s==2?'Sue par cœur'","s==2?'<span class=\"su\">Sue par cœur</span>'")
# confettis : seulement sur une reussite
r("'var(--bf)','#ffd23f'][i%4]","'var(--bf)','var(--zw)'][i%4]");r("['var(--za)','#fff','var(--zl)'][i%3]","['var(--za)','#fff','var(--zw)'][i%3]");r("['var(--za)','#fff','var(--zl)'][k%3]","['var(--za)','#fff','var(--zw)'][k%3]")
# pastille du coach
r('fill="#0b6b50" stroke="#fff" stroke-width="1.500"/><path d="M35.300 39.200l2.700 2.700 4.800-5.300" fill="none" stroke="#fff"','fill="var(--zw)" stroke="var(--zwi)" stroke-width="1.500"/><path d="M35.300 39.200l2.700 2.700 4.800-5.300" fill="none" stroke="var(--zwi)"')
# seance : ce qui est fini, puis ou on en est
r('<i><u style="transform:scaleX(${(S.i+1)/n})"></u></i></div>`};','<i><u style="transform:scaleX(${(S.i+1)/n})"></u><s style="transform:scaleX(${S.r.slice(0,S.i).filter(x=>x!=null).length/n})"></s></i></div>`};')
# declic : fleches de reussite seulement si le coup est trouve
r("const fl=()=>{B.arrow(...p[5].map(x=>[x.slice(0,2),x.slice(2)]));","const fl=w=>{B.arrow(...p[5].map(x=>[x.slice(0,2),x.slice(2),w?'var(--zw)':'']));")
r("const x=dcT(m,g,p[5]);fl();","const x=dcT(m,g,p[5]);fl(av);")
r("""'<p class="say">Oui, c\\'est ça !</p>';return suite(""","""'<p class="say">Oui, c\\'est ça !</p>';fl(1);return suite(""")
r("""<h2 id="fit" tabindex="-1\"""","""<h2 id="fit"${o.cas=='sans_faute'?' class="gg"':''} tabindex="-1\"""")
# presentation
r("b.classList.add('ok');if(!P.xp)","b.classList.add('ok');d.classList.add('gag');if(!P.xp)")
r("const s3=()=>{const c=()=>okT(P.th)?'':P.th||'bleu',","const s3=()=>{P.nc=1;save();d.classList.toggle('gag',!!up);const c=()=>okT(P.th)?'':P.th||'bleu',")
r("P.th=b.dataset.c;save();setTh();m.querySelectorAll","P.th=b.dataset.c;save();cuFondu(setTh);journal('theme_change',{id:P.th});m.querySelectorAll")
# mes couleurs
r("function pageTh(){",open('studio/couleurs2.js').read()+"function pageTh(){")
r("P.th=b.dataset.th;save();setTh();mark();thOf(P.th).slice(0,3).forEach((c,i)=>$('#tc'+i).value=c);$('#tcx').textContent=''};",
"if(b.dataset.th===cur())return;cuMet(b.dataset.th,()=>{if(!$('.tcs'))return route();mark();thOf(P.th).slice(0,3).forEach((c,i)=>$('#tc'+i).value=c);$('#tcx').textContent=''})};let th0=P.th;$('.tcm').onchange=()=>{const a=th0;journal('theme_change',{id:'perso'});th0=P.th;cuDit(()=>{if(a===undefined)delete P.th;else P.th=a;th0=a;save();setTh();journal('theme_change',{id:cuNow()});if($('.tcs')){mark();thOf(P.th).slice(0,3).forEach((c,i)=>$('#tc'+i).value=c);$('#tcx').textContent=''}})};")
r('<button class="act" data-go="sets">Changer de set','<button class="act sec2" data-go="sets">Changer de set')
r("""'':'<button class="act" id="rnd">""","""'':'<button class="act sec2" id="rnd">""")
# accueil
r("${bkCarte()}</div>","${bkCarte()}${cuCarte()}</div>")
r("bkCBind();smBind();","bkCBind();cuBind();smBind();")
r("'hid','sem'])if","'hid','sem','nc'])if");r("un('ada',x=>int(x,0,1));","un('ada',x=>int(x,0,1));un('nc',x=>int(x,0,1));")
h=h.replace('Six thèmes de couleurs','Sept thèmes de couleurs')
i=h.index('</style>\n<svg width')
h=h[:i]+"""/* couleur de reussite : XP, « Bien joue », rythme, etape finie, empreinte gagnee. Jamais un bouton */
.xpb i,#list .top .xpb i,.xpt u,.fxp u,.seb s,.smr li::before{background:var(--zw)}
.xpt b,.fxp p b,.gg,.good,#panel h2.good,.gag #obh,.gag #ob0 b,#ob.gag p b{color:var(--zw)}
:is(#list .bul,#panel .bul,.unl,#list .pl) .good{display:inline-block;padding:2px 10px;border-radius:10px;background:var(--zw);color:var(--zwi)}
.smr svg{stroke:var(--zwi)}
.seb i{position:relative}.seb u{background:var(--zs)}.seb s{position:absolute;inset:0;border-radius:4px;transform-origin:0 50%}
.dcc.ok,.q0,.gm .g{background:var(--zw);color:var(--zwi)}.q2{background:#e3dccb;color:#2b2200}
#list .it:has(.pips) .st.done{align-self:flex-start;padding:2px 9px;border-radius:8px;background:var(--zw);color:var(--zwi)!important}
.pst:is([data-op],[data-w]){position:relative}.pst:is([data-op],[data-w])::before{content:"";position:absolute;top:10px;right:10px;width:24px;height:24px;border-radius:50%;background:var(--zw)}.pst:is([data-op],[data-w])::after{content:"";position:absolute;top:17px;right:16.500px;width:11px;height:6px;border:solid var(--zwi);border-width:0 0 2.500px 2.500px;transform:rotate(-45deg)}
.su{display:inline-block;padding:2px 9px;border-radius:8px;background:var(--zw);color:var(--zwi)}
#list .pips .s{background:var(--zw);box-shadow:inset 0 0 0 1.5px var(--zg)}
.obb.ok .o4{background:var(--zw)}
body #dw .dj .on{background:var(--zw)}
/* un seul bouton plein par ecran : les choix et le menu sont clairs, pas bleus */
.chips [aria-pressed=true],.chips [aria-pressed=true]:hover{background:var(--zk);color:var(--zg);box-shadow:none}
body #tabs .nth{background:var(--zk)}body .pil :is([aria-current],[data-on]){color:var(--zg)!important}
#list:has(#sea:not(.sec2)) .cont i{background:var(--zg)}#list:has(#sea:not(.sec2)) .cont i::before{border-left-color:#fff}
#list:has(#st) #nw,#bkc .go,#pose .go,#cuc .go{background:var(--zk);color:var(--zg)}
.bl em .on{background:var(--zt)}
#panel .ask.bul{background:var(--zk);color:var(--zg);box-shadow:inset 0 0 0 2px var(--zd)}
.say b{background:var(--zg);color:#fff}
#cuc{display:grid;grid-template-columns:52px minmax(0,1fr);gap:10px 14px;align-items:center;margin-top:14px;padding:14px 16px 8px;border-radius:20px;background:var(--z1);color:#fff}#cuc b{display:block;font:700 18px/1.2 Gabarito,Figtree,sans-serif}#cuc small{display:block;margin-top:3px;font-size:14px;line-height:1.35;color:rgb(255 255 255/.86)}#cuc .go{grid-column:1/-1;min-height:48px;padding:0 16px;border-radius:13px;font-weight:700}#cuc .nn{grid-column:1/-1;justify-self:center;min-height:44px;padding:0 12px;color:rgb(255 255 255/.86);font-size:14px}
.cuv{display:grid;align-content:end;gap:4px;width:52px;height:52px;padding:7px;border-radius:14px;background:var(--zg);box-shadow:inset 0 0 0 1px rgb(255 255 255/.25)}.cuv i{height:9px;border-radius:4px;background:var(--zk)}.cuv i:nth-child(2){background:var(--za)}
#cut{position:fixed;z-index:60;left:50%;bottom:calc(var(--sab,env(safe-area-inset-bottom,0px)) + 92px);transform:translateX(-50%);display:flex;align-items:center;gap:6px;max-width:calc(100vw - 32px);padding:4px 8px 4px 18px;border-radius:16px;background:var(--zk);color:var(--zg);font-weight:600;white-space:nowrap;box-shadow:0 16px 34px -10px rgb(0 0 0/.8)}#cut span{min-height:44px;display:grid;align-items:center;padding-right:10px}#cut button{min-height:44px;padding:0 12px;border-radius:12px;color:var(--zg);text-decoration:underline;font-weight:700}
.fdu::view-transition-old(root),.fdu::view-transition-new(root){animation-duration:.2s}
.obc{flex-wrap:wrap;gap:2px;justify-content:space-between}.obc b{flex:1 0 100%}
"""+h[i:]
open('studio/app.html','w').write(h)
