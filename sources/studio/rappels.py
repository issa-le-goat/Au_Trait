"""Le rythme des rappels : dans l'agenda du joueur, rien n'est envoye. Remplace l'ancien rendez-vous de « Ma semaine »."""
import re
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function pageU(){",open('studio/rappels-regles.js').read()+open('studio/rappels.js').read()+"function pageU(){")
r("if(h=='semaine')return pageW();","if(h=='semaine')return pageW();if(h=='rappels')return pageRap();if(a[0]=='rappel')return rapOuvre(a[1],decodeURIComponent(a.slice(2).join('-')));")
r("['empreintes','Mes empreintes',(P.em||[]).length?`","['rappels','Mes rappels',rapPhr()],['empreintes','Mes empreintes',(P.em||[]).length?`")
# ma semaine garde le rythme ; l'heure et l'agenda passent dans les rappels
i=h.index('<h2 class="sec"><label for="smh">À quelle heure ?</label></h2>${smHs(S.h||18)}');j=h.index('\n<h2 class="sec">Pause</h2>',i)
h=h[:i]+'\n${on?`<h2 class="sec">Être rappelé</h2><p>${rapPhr()}</p><button class="act sec2" data-go="rappels">Régler mes rappels</button>'+h[j:]
r('<h3><label for="smh">À quelle heure ?</label></h3>${smHs(18)}<div class="fd"><button class="act" id="smo">','<div class="fd"><button class="act sec2" id="smo">')
r("smPose(+$('#smn [aria-pressed=true]').dataset.v,+$('#smh').value)","smPose(+$('#smn [aria-pressed=true]').dataset.v,P.sem&&P.sem.h||18)",2)
i=h.index("$('#smh').onchange=e=>smPose(");j=h.index(" $('#smz').onclick=",i);h=h[:i]+"\n"+h[j:]
r("document.querySelectorAll('#smj button').forEach(b=>b.setAttribute('aria-pressed',P.sem.jours.includes(+b.dataset.v)))","")
r("${bkCarte()}${cuCarte()}","${rapCarte()}${bkCarte()}${cuCarte()}");r("cuBind();smBind();","cuBind();rapBind();smBind();")
r("{const t=performance.now();route();","{const t=performance.now();rapVisite();route();")
r("'cl','txt'])if","'cl','txt','rap'])if");r("un('txt',x=>","un('rap',rapVal);un('txt',x=>")
i=h.rindex('</style>\n<svg width')
h=h[:i]+"""#rpc{margin-top:14px;padding:14px 16px;border-radius:20px;background:var(--z1);color:var(--zx)}#rpc>b{font:700 18px/1.2 Gabarito,Figtree,sans-serif}#rpc p{margin-top:3px;font-size:15px}#rpc .fd{margin-top:10px}#rpc .act{margin:0;flex:1}
#rps{font-size:18px;font-weight:600;padding-top:8px}.rpg .chips{flex-wrap:wrap;overflow:visible}#rpj{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:5px;max-width:460px}#rpj button{padding:0;font-size:14px}.rpg h2.sec{font-size:22px;padding-top:18px}.rpa{display:flex;align-items:center;gap:10px;margin-top:8px;font-size:15px}.rpa select{min-height:44px;padding:0 12px;border-radius:12px;border:1px solid var(--line);background:var(--card);color:var(--ink);font:600 16px Figtree,sans-serif}.rpx{padding:14px 16px;border-radius:18px;background:var(--zk);color:var(--zq)}.rpx p{font-size:17px;font-weight:600;line-height:1.35}.rpx b{font-size:14px;font-weight:600;color:var(--zt)}.rpx small{font-size:14px;color:var(--zt)}.rpg summary{min-height:44px;display:flex;align-items:center;text-decoration:underline}.rpg details p{margin-bottom:8px}.rpg .foot{padding-block:12px 0}
"""+h[i:]
open('studio/app.html','w').write(h)
