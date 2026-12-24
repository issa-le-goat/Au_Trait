h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
# coffret a la place de l'ancienne fenetre
i=h.index("function unlock(a,b){");j=h.index("function pageS(){",i);h=h[:i]+h[j:]
r("setTimeout(()=>unlock(a1,b),900)","setTimeout(()=>unlock(a1,b),1900)")
r("function speak(){",open('studio/son.js').read()+"function speak(){")
# echiquier
r("  const free=[];for(const s in this.ps)if(want[s]!=this.ps[s].k){","  {const a={};for(const s in this.ps)a[s]=this.ps[s].k;sMove(g,last,a,want)}\n  const free=[];for(const s in this.ps)if(want[s]!=this.ps[s].k){")
r("shake(){mood='oups';","shake(){mood='oups';snd('non',.1);buzz(35);")
r("if(w&&!$('#board').classList.contains('win')&&B.last)B.bits(B.last.to,30,2.6);","if(w&&!$('#board').classList.contains('win')){if(B.last)B.bits(B.last.to,30,2.6);sWin()}")
# la note monte a chaque bon coup
r("k++;if(k>=L.length){fin();return draw()}\n","k++;if(k>=L.length){fin();return draw()}snd('pas',.05,(k>>1)*2);\n")
r("ply++;msg='';hint=0;tries=0;return draw()}","ply++;msg='';hint=0;tries=0;if(mode=='test'&&ply<L.length)snd('pas',.05,ply>>1);return draw()}")
r("const cl=!help&&!miss,d=rate(p,cl)","const cl=!help&&!miss;if(!cl)A.st=0;const d=rate(p,cl)")
# barre du haut : le haut-parleur regle les sons, la bulle regle la voix du coach
r("${window.speechSynthesis?`<button id=\"vo\"","<button id=\"so\" class=\"mu\" aria-pressed=\"${!!VOL}\" aria-label=\"Sons\">${sicon()}</button>${window.speechSynthesis?`<button id=\"vo\"")
r("$('#bk').onclick=()=>go(back);if($('#vo'))","$('#bk').onclick=()=>go(back);$('#so').onclick=()=>{if(VOL)A.vl=VOL;setVol(VOL?0:A.vl||.7);$('#so').innerHTML=sicon();$('#so').setAttribute('aria-pressed',!!VOL);snd('pas',.05,4)};if($('#vo'))")
i=h.index("const vicon=()=>");j=h.index("\n",i)
h=h[:i]+"""const vicon=()=>`<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4.500h14a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2h-7L7.500 20v-3.500H5a2 2 0 0 1-2-2v-8a2 2 0 0 1 2-2z" ${P.vo?'fill="currentColor"':''}/>${P.vo?'<path d="M8 9.500v2M12 8v5M16 9.500v2" stroke="var(--zg)"/>':'<path d="M9.500 8l5 5M14.500 8l-5 5"/>'}</svg>`;"""+h[j:]
# reglages
r('<h2 class="sec">Animations</h2>','${sSet()}<h2 class="sec">Animations</h2>')
r(" $('#ltc').onclick="," sBind();$('#ltc').onclick=")
# les sets a venir restent une surprise
r("Encore ${b-P.xp} XP pour «\\u00a0${SETS[l][0]}\\u00a0».","Encore ${b-P.xp} XP avant ton prochain coffret.")
r("<h3>${s[0]}</h3><span class=\"st ${P.set==i?'done':''}\">${i<l?(P.set==i?'Équipé':rar(i+1)):`Niveau ${i+1}, ${rar(i+1).toLowerCase()}`}</span>","<h3>${i<l?s[0]:'Surprise'}</h3><span class=\"st ${P.set==i?'done':''}\">${i<l&&P.set==i?'Équipé':rar(i+1)}</span>")
if 'id="tsb"' in h:
    r('<button id="tsb" type="button">Mon vrai niveau</button>','<button id="tsb" type="button">Mon vrai niveau</button><button id="tsc" type="button">Tester le coffret</button>')
    r("if(e.target.id=='tsb'){","if(e.target.id=='tsc'){const l=Math.max(2,Math.floor(+$('#tsr').value));unlock(l-1,l)}if(e.target.id=='tsb'){")
i=h.index('</style>\n<svg width');h=h[:i]+open('studio/son.css').read()+(".tst #tsc{grid-column:1/-1;justify-self:start}.tst #tsb{justify-self:end}\n" if 'id="tsc"' in h else '')+h[i:]
r("on débloque 50 sets d'échiquier avec de l'expérience","on débloque 50 sets d'échiquier en ouvrant un coffret à chaque niveau, avec des sons à chaque coup et à chaque mat")
open('studio/app.html','w').write(h)
import shutil;shutil.copy('studio/sons.json','studio/maquette/sons.json')
