"""H2 : les vraies parties, reliees des la presentation et proposees sur l'accueil."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
i=h.index('async function getCC(u)');j=h.index('/* ou la partie quitte les lignes de l',i);h=h[:i]+h[j:]
i=h.index('function pageI(){');j=h.index('const B={flip:false',i);h=h[:i]+open('studio/importe-regles.js').read()+open('studio/importe.js').read()+'\n'+h[j:]
r("...(G==DEMO?{dm:1}:{})","...(G==DEMO?{dm:1}:{im:1})")
# accueil
r("${veCarte()}`}${rapCarte()}","${veCarte()}`}${cxCarte()}${rapCarte()}")
r("bkCBind();jbBind();","bkCBind();cxBind();jbBind();")
# presentation : une question, une seule fois
r('<span aria-hidden="true"><i></i><i></i><i></i></span><button class="obs">','<span aria-hidden="true"><i></i><i></i><i></i><i></i></span><button class="obs">')
r("P.lvl=+b.dataset.n;save();s2()}}};","""P.lvl=+b.dataset.n;save();P.cx?s2():sx()}}};
 const sx=()=>{put(1,`<h2 id="obh">Tu joues déjà en ligne ?</h2><p>On peut trouver ce qui te fait perdre dans tes vraies parties.</p><div class="obl">${[['c','Chess.com'],['l','Lichess'],['','Non']].map(([v,t])=>`<button data-s="${v}"><b>${t}</b></button>`).join('')}</div>`);
  m.querySelector('.obl').onclick=e=>{const b=e.target.closest('[data-s]');if(!b)return;const s=b.dataset.s;if(!s){P.cx={non:1};save();return s2()}
   put(1,`<h2 id="obh">Ton pseudo ${CXS[s]}</h2><p>${CXT}</p><form class="obf"><label for="obu">Pseudo public</label><input id="obu" maxlength="30" autocapitalize="off" autocomplete="off" spellcheck="false"><p id="obe" role="status">Rien ne part maintenant : tu lanceras l'analyse depuis l'accueil.</p><button class="act" type="submit">Relier</button></form><button class="obs2" id="obr">Finalement, non</button>`);$('#obr').onclick=()=>{P.cx={non:1};save();s2()};
   m.querySelector('.obf').onsubmit=e=>{e.preventDefault();const u=$('#obu').value.trim();if(!CXU.test(u)){$('#obe').textContent='Ce pseudo n\\'a pas la bonne forme.';return}P.cx={s,u,vus:[]};save();s2()}}};""")
r("  put(1,`<h2 id=\"obh\">Vas-y, joue un coup</h2>","  put(2,`<h2 id=\"obh\">Vas-y, joue un coup</h2>")
r("  put(2,`<div class=\"obr\">","  put(3,`<div class=\"obr\">")
# sauvegarde, confidentialite
r("un('imp',x=>ob(x)&&txt(x.u,30)&&Array.isArray(x.g)&&x.g.length<=60&&x.g.every(e=>ob(e)&&txt(e.m,6000)&&/^[wb]$/.test(e.me)&&txt(e.o,60)));","""un('cx',x=>ob(x)&&(x.non===1||/^[cl]$/.test(x.s)&&CXU.test(x.u||'')&&(x.vus===undefined||Array.isArray(x.vus)&&x.vus.length<=CXVU&&x.vus.every(i=>/^[cl][\\w-]{1,24}$/.test(i)))&&(x.att===undefined||x.att>=0)));
 un('imp',x=>ob(x)&&txt(x.u,30)&&Array.isArray(x.g)&&x.g.length>0&&x.g.length<=60&&x.g.every(e=>ob(e)&&/^[wb]$/.test(e.me)&&/^[gpn]$/.test(e.r)&&txt(e.o,60)&&txt(e.d,10)&&(e.id===undefined||/^[cl][\\w-]{1,24}$/.test(e.id))&&ob(e.L)&&int(e.L.k,0,600)&&txt(e.L.o||'',30)&&/^[\\w-]*$/.test(e.L.o||'')&&int(e.L.i,0,99)&&txt(e.L.n||'',80)&&[e.L.x,e.L.y].every(s=>s===undefined||s===null||san(s))&&Array.isArray(e.bl)&&e.bl.length<80&&e.bl.every(b=>ob(b)&&TH[b.c]&&b.l>=0&&int(b.k,0,600)&&int(b.ph,0,2))));""")
r("gouFusion(R);","gouFusion(R);if(!P.cx&&R.cx)P.cx=R.cx;")
r("const{imp,em,ps:_p,...Q}=P;","const{imp,em,cx,ps:_p,...Q}=P;")
r("Quand tu le demandes, l\\'appli contacte Chess.com ou Lichess avec le pseudo que tu tapes.","Seulement quand tu appuies sur « Analyser », l\\'appli demande tes parties publiques à Chess.com ou à Lichess, avec ton pseudo. Jamais de mot de passe. Ton pseudo, le site et la liste des parties déjà lues restent sur cet appareil. « Oublier ce compte » efface le pseudo. Au trait n\\'est lié à aucun de ces deux sites.")
i=h.rindex('</style>\n<svg width')
h=h[:i]+""".obf{display:grid;gap:8px;margin-top:18px}.obf label{font-weight:600}.obf input{min-height:52px;font:inherit;font-size:18px;padding:0 16px;border-radius:14px;border:0;background:var(--zk);color:var(--zg)}#ob .obf p{margin:0;font-size:15px}#ob .obf .act{margin-top:8px}
#cxc{margin-top:14px}#cxc .act{margin:0;width:100%}#cxc small{display:block;margin-top:6px;font-size:14px;opacity:.85}
.cxl{list-style:none;margin:20px 0 0;padding:0;display:grid;gap:14px;font-size:17px;line-height:1.4}.cxl b{display:block;font-size:14px;opacity:.8;font-weight:600}.cxo>div{grid-template-columns:minmax(0,1fr) auto}.cxn{margin:0;font-size:20px;font-weight:700}#ip{display:grid;gap:10px}#ip:not(:empty){margin-top:20px}.cxi{margin:0;font-size:17px}#ip .act{margin:0;justify-self:start}
"""+h[i:]
open('studio/app.html','w').write(h)
