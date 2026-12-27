"""Finitions : nom des cartes pour les lecteurs d'ecran, description a jour, sauvegarde facile a trouver, classement cache tant qu'il est vide."""
import json,re,subprocess
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
# --- content-visibility cache le texte des cartes hors ecran aux lecteurs d'ecran. Il ne sert que dans les 50 sets : la seulement, et avec un nom ecrit
r('.grid .it{content-visibility:auto;contain-intrinsic-size:auto 170px auto 260px}.grid.tcs .it{content-visibility:visible}','#setn .it{content-visibility:auto;contain-intrinsic-size:auto 170px auto 260px}')
r("""<button class="it${i<l?'':i==l?' nx':' lk'}" ${i<l?""","""<button class="it${i<l?'':i==l?' nx':' lk'}" aria-label="${s[0]}, ${i<l?(!P.so&&P.set==i?'équipé':'débloqué'):`à débloquer au niveau ${i+1}`}" ${i<l?""")
# --- sauvegarde : sa page, en tete des reglages
i=h.index("<p class=\"foot\" id=\"cvi\"></p>\n ${bkHtml()}");i=h.index("${bkHtml()}",i);j=h.index('${rcPied()}',i);bloc=h[i:j];h=h[:i]+h[j:]
assert bloc.endswith('<div id="cz"></div>')
bloc=bloc.replace('<h3 style="margin-top:18px">',"""<p class="foot" id="cst" role="status"></p><h2 class="sec">""").replace('avec un code</h3>','avec un code</h2>')
i=h.index(" $('#cp').onclick=async()=>{const c=b64(");j=h.index("\n/* ==== journal : quelques lignes",i);k=h.rindex('}',i,j);actes=h[i:k];h=h[:k-0][:i]+h[k:]
r(" bkBind();\n txBind();"," txBind();")
r("function pageParam(){","function pageSauv(){list('profil',top_('Ma progression','Garde une copie de côté.','<button class=\"back\" data-go=\"parametres\">‹ Paramètres</button>','aR')+`</div></header><div class=\"g\"><div class=\"in\">"+bloc+"</div></div>`);stat();bkBind();\n"+actes+"}\nfunction pageParam(){")
r("${paL([['personnalisation','Personnalisation',paTh()","${paL([['sauvegarde','Garder ma progression',bkTxt()],['personnalisation','Personnalisation',paTh()")
r('<h2 class="sec">Compte et sauvegarde</h2><form','<h2 class="sec">Pseudo</h2><form')
r('<h2 class="sec">Garder ma progression</h2><p class="foot" id="bkt"','<h2 class="sec">Une copie</h2><p class="foot" id="bkt"')
r("if(h=='parametres')return pageParam();","if(h=='parametres')return pageParam();if(h=='sauvegarde')return pageSauv();")
r("['parametres','Compte et sauvegarde','Paramètres','wK']","['sauvegarde','Garder ma progression, sauvegarde, code','Paramètres','wK']")
r("tout s'en va : copie ton code dans Profil avant.","tout s'en va. Garde une copie avant, dans Paramètres, « Garder ma progression ».")
r("ta progression reste sur cet appareil. Utilise le code de transfert.","ta progression reste sur cet appareil.")
# une seule ligne, a la fin d'une serie ou d'une analyse, au plus une fois par semaine
r("const bkCarte=()=>","""const bkMot=()=>{const b=P.bk||{},n=jJour();if(CL.db||lvOf(P.xp)<3||A.bkv!=n&&(b.r>n||b.d&&(b.d>jDans(-30)||b.x==P.xp)))return'';if(A.bkv!=n){A.bkv=n;P.bk={...b,r:jDans(7)};save()}return`<p class="foot bkm">Ta progression est seulement sur cet appareil. <button class="lk2" data-go="sauvegarde">En garder une copie</button></p>`};
const bkCarte=()=>""")
r('<button class="act sec2" id="s10e">Encore 10</button></div></div></div>`);','<button class="act sec2" id="s10e">Encore 10</button></div>${bkMot()}</div></div>`);')
r("""<div id="ip" role="status"></div>${I?h+cpt:cpt}""","""<div id="ip" role="status"></div>${I?h+cpt:cpt}${vrai?bkMot():''}""")
r("bkOk=()=>{P.bk={","bkOk=()=>{A.bkv=0;P.bk={")
# --- classement : rien tant qu'il n'y a personne dedans, ni si la connexion tombe
r("$('#rkz').hidden=false;$('#r1')","$('#rkz').hidden=!(code?D:L).length;$('#r1')")
r("if(T!=T0||!CL.db)return;paint([]);un=","if(T!=T0||!CL.db)return;un=")
r(".filter(r=>r&&typeof r.n=='string'))},()=>{})})}",".filter(r=>r&&typeof r.n=='string'))},()=>{if(T==T0)$('#rkz').hidden=true})})}")
# --- description : les nombres viennent des donnees
js=open('data.js').read().split('if(typeof module')[0]+open('data2.js').read()+";console.log(JSON.stringify({p:PUZZLES.length,v:OPENINGS.reduce((s,o)=>s+o.vars.length,0)}))"
n=json.loads(subprocess.run(['node'],input=js,capture_output=True,text=True,check=True).stdout)
i=h.index('const BOTS=[');bots=len(re.findall(r"^\{id:'\w+',n:'",h[i:h.index('\nconst ',i+5)],re.M))
N={'problemes':n['p']+sum(len(json.load(open('../'+f))) for f in('problemes.json','problemes-2.json')),'variantes':n['v'],'adversaires':bots}
i=h.index('claude:search" content="')+24;j=h.index('">',i)
m=f"Appli gratuite en français pour apprendre les échecs, pensée pour le téléphone. On apprend {N['variantes']} variantes d'ouvertures coup par coup, on résout {N['problemes']} problèmes à son niveau, on suit des leçons, on joue contre {N['adversaires']} adversaires et on rejoue ses erreurs. Fond noir ou clair, pièces blanches dessinées au trait, cartes grises et un bleu pour les boutons. Autres noms : chess trainer, entraîneur d'ouvertures, puzzles d'échecs."
assert len(m)<600,len(m);h=h[:i]+m+h[j:]
json.dump(N,open('studio/nombres.json','w'));print(N,len(m))
i=h.rindex('</style>\n<svg width');h=h[:i]+""".bkm{margin-top:22px}.lk2{display:inline-flex;align-items:center;min-height:44px;padding:0 4px;border:0;background:none;color:inherit;font:inherit;font-weight:700;text-decoration:underline;text-underline-offset:3px;cursor:pointer}
"""+h[i:]
open('studio/app.html','w').write(h)
