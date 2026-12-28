"""Le plan du jour sur l'accueil : 3 de mes erreurs, 5 problemes sur ma faiblesse, 1 ouverture, avec la raison de chaque choix."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function seGo(){A.rev=null;",open('studio/planjour.js').read()+"function seGo(){A.rev=null;")
r("const dc=dcSe(),l=seFais(5,(dc&&!dc.m?2:3)-(P.jbf==jJour()?1:0),1);if(dc)l.unshift(dc);if(!l.length)return go('problemes');P.sea={d:jJour(),t:Date.now(),l,i:0,r:[]}","const l=pjFais();if(!l.length)return go('problemes');P.sea={d:jJour(),t:Date.now(),l,i:0,r:[],c:pjFaible().c}")
# le nouveau motif et sa verification passent dans « Encore un peu »
r("const S=P.sea,l=seFais(2,2,0,S.l);if(!l.length)","const S=P.sea,dc=dcSe(),l=seFais(2,2,0,S.l);if(dc&&!S.l.some(s=>s.t=='dec'))l.unshift(dc);if(!l.length)")
i=h.index("function seCarte(){");j=h.index("\n\n/* ==== le premier declic",i);h=h[:i]+"const seCarte=()=>pjCarte();"+h[j:]
r("/* sur l'accueil */\nconst seCarte","const seCarte")
r("${rcT(rcL(),'Mes raccourcis')}\n","${nv||P.lvl==null?'':pjCarte()}\n ${rcT(rcL(),'Mes raccourcis')}\n")
r("seance:['Ma séance',","seance:['Plan du jour',")
r("${seOk()&&P.sea.f?'Séance finie':'Ma séance'}","${seOk()&&P.sea.f?'Plan du jour : fait':'Plan du jour'}")
r("La position du jour, ta séance et tes chiffres","La position du jour, ton plan et tes chiffres")
r("top_('Ma journée','Une position et ta séance du jour.'","top_('Ma journée','Une position et ton plan du jour.'")
r("const n=due().length;return rapCarte()||bkCarte()||(n?","const n=due().length;return rapCarte()||bkCarte()||(n&&seOk()&&P.sea.f?")
r("const b=$('#sea');if(b)b.textContent='Je prépare ta séance…'","const b=$('#sea');if(b)b.textContent='Je prépare ton plan…'")
r("'Séance terminée.'","'Plan du jour terminé.'")
r("#list :is(.cont,.bul,.seg,.pl,.it,.bl button,.mn,","#list :is(.cont,.bul,.seg,.pl,.pj,.it,.bl button,.mn,",2)
r("#list :is(.cont,.pl,.it,.mn,.vd,.gm,.rapc,","#list :is(.cont,.pl,.pj,.it,.mn,.vd,.gm,.rapc,")
r("`Ta séance, étape ${i+1}","`Ton plan, étape ${i+1}")
r("if(s&&!$('#jb')&&!H.querySelector('.rpr')){","if(s&&!H.querySelector('.pj')&&!$('#jb')&&!H.querySelector('.rpr')){")
i=h.rindex('</style>\n<svg width');h=h[:i]+"""#list .pj{margin-top:18px;padding:18px;border-radius:calc(20px*var(--sq,1));max-width:760px}.pj h2{margin:0;font-size:20px}.pj>p{margin:2px 0 0;font-size:15px;color:var(--soft)}.pj ol{list-style:none;margin:12px 0 0;padding:0;counter-reset:j}.pj li{counter-increment:j;position:relative;padding:9px 0 9px 38px;min-height:44px}.pj li::before{content:counter(j);position:absolute;left:0;top:10px;width:26px;height:26px;border-radius:9px;display:grid;place-items:center;font-size:14px;font-weight:800;background:var(--zk);color:var(--zq)}.pj li.ok::before{content:"✓"}.pj li b{display:block;font-size:17px;line-height:1.3}.pj li small{display:block;font-size:14px;line-height:1.4;color:var(--soft)}#list .pj .act{margin:12px 0 0;width:100%}.pj li button{min-height:44px;text-decoration:underline;font-weight:600}.pj.fini{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px}#list .pj.fini .act{margin:0;width:auto}
"""+h[i:]
open('studio/app.html','w').write(h)
