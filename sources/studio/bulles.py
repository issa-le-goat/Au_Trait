"""Les bulles (XP, serie du jour) : une a la fois, dans la barre du haut entre le titre et les icones pendant qu'on joue. Jamais sur l'echiquier ni sur un bouton."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function gain(n,k,q){","""/* ==== une seule bulle a la fois ==== BUL : la file {k, faire, libre}. faire() rend la bulle deja dans la page. libre() : peut-elle sortir maintenant ? */
const BUL=[],bulLa=()=>document.querySelector('.xpt,#srp'),bulJeu=()=>{const p=$('#play');return!!p&&!p.hidden&&!!p.querySelector('.bar')};let bulT=0,bulXp=0;
function bulle(k,faire,libre){const i=BUL.findIndex(x=>x.k==k);if(i>=0)BUL.splice(i,1);BUL.push({k,faire,libre});bulSuite()}
function bulSuite(){clearTimeout(bulT);if(!BUL.length)return;const i=bulLa()||document.querySelector('#avis')?-1:BUL.findIndex(x=>!x.libre||x.libre());if(i>=0)bulPose(BUL.splice(i,1)[0].faire());if(BUL.length)bulT=setTimeout(bulSuite,300)}
/* pendant le jeu : a la place du titre, entre le bouton retour et la premiere icone */
function bulPose(e){if(!e)return;const j=bulJeu();e.classList.toggle('inb',j);if(!j){e.style.left=e.style.top=e.style.width=e.style.height='';return}const b=$('#play .bar').getBoundingClientRect(),g=$('#bk').getBoundingClientRect().right+4,d=[...$('#play .bar').querySelectorAll('button')].filter(x=>x.id!='bk'&&x.offsetWidth).map(x=>x.getBoundingClientRect().left),D=(d.length?Math.min(...d):b.right)-4;e.style.left=(g+D)/2+'px';e.style.width=Math.min(280,D-g)+'px';e.style.top=b.top+4+'px';e.style.height=b.height-8+'px'}
addEventListener('hashchange',()=>{A.mf=0;for(const t of[60,350])setTimeout(()=>bulPose(bulLa()),t)});
function gain(n,k,q){""")
# l'XP passe par la file ; deux gains de suite s'additionnent au lieu de se couvrir
r("document.querySelector('.xpt')?.remove();const L=need(a),","""bulXp+=n+bonus;const jx=document.querySelector('.xpt');if(jx)jx.remove();bulle('xp',()=>{const tot=bulXp,dans=bulJeu();bulXp=0;const L=need(a),""")
r("""e.innerHTML=`<b>+${n+bonus} XP</b><span>${b>a&&rythme()?`Niveau ${b}. Un coffret t'attend.`:""","""e.innerHTML=`<b>+${tot} XP</b><span>${b>a&&rythme()?dans?'Coffret gagné':`Niveau ${b}. Un coffret t'attend.`:""")
r("m?m.onfinish=()=>e.remove():e.remove()},2100);\n if(rythme())return;","m?m.onfinish=()=>e.remove():e.remove()},2100);return e});\n if(rythme())return;")
r("document.body.append(e);an(e,[{transform:'translate(-50%,-140%) scale(.8,1.2)'},{transform:'translate(-50%,12%) scale(1.08,.9)',offset:.6},{transform:'translate(-50%,0)'}],{duration:420});","document.body.append(e);an(e,dans?[{transform:'translate(-50%,-140%)'},{transform:'translate(-50%,0)'}]:[{transform:'translate(-50%,-140%) scale(.8,1.2)'},{transform:'translate(-50%,12%) scale(1.08,.9)',offset:.6},{transform:'translate(-50%,0)'}],{duration:dans?200:420});")
# en Non-stop, passer au suivant range la bulle : l'XP est deja ecrite dessous
r("function nsEcran(sens){","function nsEcran(sens){if(sens)document.querySelector('.xpt')?.remove();")
# la serie du jour : apres la fete et le moment fort
r("function serDit(){if(document.querySelector('#fin:not([hidden]),.cof,.unl,#emp,#ob'))return void setTimeout(serDit,700);document.querySelector('#srp')?.remove();const S=P.ser,","function serDit(){bulle('jour',serBulle,()=>!document.querySelector('#fin:not([hidden]),.cof,#ob')&&ecLibre()&&!A.ulp&&!(A.mf>Date.now()))}\nfunction serBulle(){const S=P.ser,")
r("m?m.onfinish=()=>e.remove():e.remove()},4200)}","m?m.onfinish=()=>e.remove():e.remove()},4200);return e}")
r("#fvd,.srp,#sua,#cqs","#fvd,#srp,.xpt,#sua,#cqs")
# le moment fort : A.mf, jusqu'a quand le laisser seul
r("if(!z||M.length<8)return;unFort(M,'w',dep,vif).then(r=>{if(!r||!vif())return;","if(!z||M.length<8)return;A.mf=t0+15e3;unFort(M,'w',dep,vif).then(r=>{if(!r||!vif()){if(vif())A.mf=0;return}")
r("q.click();journal('bilan_moment',{type:r.t})","q.click();A.mf=Date.now()+3e3;journal('bilan_moment',{type:r.t})")
r("dit('<p class=\"foot\">Je relis ta partie…</p>');","dit('<p class=\"foot\">Je relis ta partie…</p>');A.mf=t0+15e3;")
r("if(court)return dit(`<p class=\"bip\" role=\"status\">${esc(R.t)}</p>`);","if(court||!mo.length)A.mf=0;if(court)return dit(`<p class=\"bip\" role=\"status\">${esc(R.t)}</p>`);")
r("()=>z.querySelector(`.bim [data-j=\"${au}\"]`).click())","()=>{z.querySelector(`.bim [data-j=\"${au}\"]`).click();A.mf=Date.now()+3e3})")
r("if(au!==undefined&&!G.rp)setTimeout(","if(au===undefined||G.rp)A.mf=0;else setTimeout(")
# le message du bas : au-dessus des boutons quand on joue
r("e.innerHTML=`<span role=\"status\"></span>${f?`<button>${lib}</button>`:''}`;document.body.append(e);","e.innerHTML=`<span role=\"status\"></span>${f?`<button>${lib}</button>`:''}`;document.body.append(e);if(bulJeu()&&$('#ctl')&&$('#ctl').offsetHeight)e.style.bottom=Math.max(8,innerHeight-$('#ctl').getBoundingClientRect().top+8)+'px';")
i=h.rindex('</style>\n<svg width');h=h[:i]+""".xpt.inb,#srp.inb{box-sizing:border-box;min-height:0;max-width:none;padding:3px 12px;gap:0 10px;border-radius:calc(14px*var(--sq,1));display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;overflow:hidden}
.xpt.inb b{font-size:16px;line-height:1.15;padding:0 8px;justify-self:center}.xpt.inb span{font-size:13px;line-height:1.2;max-width:100%;overflow:hidden;text-overflow:ellipsis}.xpt.inb i,#srp.inb .srt{display:none}#srp.inb b{font-size:16px}#srp.inb small{font-size:13px;display:block;white-space:normal;line-height:1.15}
"""+h[i:]
open('studio/app.html','w').write(h)
