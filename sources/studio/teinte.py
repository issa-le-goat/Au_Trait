"""Les ouvertures reviennent en bas de l'accueil, et rien de ce qui se touche n'est blanc : une nuance du fond."""
import re
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
# la liste des ouvertures devient un bloc commun : accueil et page Ouvertures
i=h.index("function pageRep(){const all=");j=h.index("\n const sec=s=>OPENINGS",i)
r(h[i:j],"function pageRep(){const all=OPENINGS.flatMap(o=>o.vars.map((v,i)=>o.id+'-'+i));")
i=h.index("\n const sec=s=>OPENINGS");j=h.index("\n",i+1);sec=h[i+1:j];h=h[:i]+h[j:]
B='<div class="seg" role="group" aria-label="Choisir un camp">${SG.map(([v,t])=>`<button data-v="${v}">${t}</button>`).join(\'\')}<span class="thumb" style="--n:3"></span></div><p class="foot" id="sgt"></p><div class="grid" id="og"></div>'
r(B,"${ovBloc()}")
i=h.index("\n const sg=()=>{$('#og')");j=h.index("\n if($('#rnd'))",i);lie=h[i:j];h=h[:i]+"\n ovLie();"+h[j:]
r("function pageRep(){","/* les ouvertures : le choix du camp, puis les cartes */\nconst ovBloc=()=>`"+B+"`;\nfunction ovLie(){P.seg=P.seg||'w';\n"+sec+lie+"}\nfunction pageRep(){")
a="${rcL().includes('repertoire')?'':`<button data-go=\"repertoire\">";i=h.index(a);e="</button>`}";j=h.index(e,i)+len(e);h=h[:i]+h[j:]
r("tes chiffres</small></span><i aria-hidden=\"true\">›</i></button></div></div></div></div>`);\n dpVeille();","tes chiffres</small></span><i aria-hidden=\"true\">›</i></button></div></div><section class=\"ovh\" aria-label=\"Les ouvertures\"><h2 class=\"sec g\">Les ouvertures</h2>${ovBloc()}</section></div></div>`);\n ovLie();dpVeille();")
i=h.rindex('</style>\n<svg width')
h=h[:i]+"""/* tout ce qui se touche prend une nuance du fond : plus claire en sombre, bleutee en clair. Le choix en cours est bleu */
body{--sh:var(--z1);--sh2:var(--z5);--shx:var(--zx);--shs:var(--zs);--sha:color-mix(in srgb,var(--c10),#fff 45%);--shl:rgb(var(--zxr)/.16);--shb:var(--za);--shi:var(--zi)}
.cl body{--sh:#eef2f8;--sh2:#dfe7f4;--shs:color-mix(in srgb,var(--zx),#fff 26%);--sha:color-mix(in srgb,var(--c10),#000 28%)}
#list :is(.cont,.bul,.seg,.pl,.it,.bl button,.mn,.vd,.gm,.trap,.act.sec2,.th,.th:nth-child(n),.rpx),#play .act.sec2,#panel .bul,#panel .ask,#panel .ask.bul,.tcm label,.obl button,.unl>div,#hold>div,#list #bkc .go,#list #pose .go,#list #cuc .go,#list:has(#st) #nw{color-scheme:inherit;--zk:var(--sh);--zk2:var(--shl);--zk3:var(--sh2);--zk4:rgb(var(--zxr)/.26);--zq:var(--shx);--zt:var(--shs);--zd:var(--sha);--ink:var(--shx);--soft:var(--shs);--line:var(--shl);--acc:var(--sha);--ok:var(--sha);--card:var(--sh2);--btn:var(--shb);--bti:var(--shi);--bg:var(--sh);--pip:rgb(var(--zxr)/.26);background:var(--sh);color:var(--shx)}
#list :is(.cont,.pl,.it,.mn,.vd,.gm,.rapc,.bul,#une) :is(.act.sec2,.go),#list .bul .say b,#panel .bul .say b:not([class^=id]),#panel .bul .say b:is(.idQ,.idD),.unl .two button:not(.pri){background:var(--sh2);color:var(--shx)}
#list :is(.th,.obl button,.it):hover,.tcm label:hover{background-color:var(--sh2)}
.chips [aria-pressed=true],.chips [aria-pressed=true]:hover,#list .chips [aria-pressed=true]{background:var(--shb);color:var(--shi)}
.seg [aria-pressed=true],#list .seg [aria-pressed=true]{color:var(--shi)}
#list .it.tm .st{color:var(--shs)}
.ovh .sec{margin:34px 0 0;padding:0}.ovh .seg{margin-top:14px}
"""+h[i:]
open('studio/app.html','w').write(h)
