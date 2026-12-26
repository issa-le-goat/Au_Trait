"""Non-stop : des problemes a la chaine, et les nouveaux types de problemes (problemes-2.json)."""
import json
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
# ---- les nouveaux themes ----
NV=[('pieges',"Pièges d'ouverture","Punis une faute dans les premiers coups, avec ton ouverture ou contre celle de l'autre."),
('pions','Finales de pions','Ton roi et tes pions seulement, contre un roi ou plus.'),
('schemas','Schémas de pensée',"Un raisonnement à suivre sur plusieurs coups : interception, coup calme, rayon X…"),
('brillants','Coups brillants',"Donne une pièce, et la position s'écroule."),
('zugzwang','Zugzwang',"L'autre doit jouer, et tous ses coups sont mauvais."),
('sousprom','Sous-promotions','Un cavalier, une tour ou un fou au lieu d\\\'une dame.'),
('marathon','Huit coups et plus','De longues combinaisons, un seul bon coup à chaque fois.'),
('pat','Sauver par le pat','Tout est perdu, sauf la nulle.')]
i=h.index("const CATS=[");j=h.index("];",i)
h=h[:j]+","+",".join("[%s,%s,%s]"%tuple(json.dumps(x.replace("\\'","'"),ensure_ascii=False) for x in t) for t in NV)+h[j:]
r("const prep=()=>PUZZLES.forEach((p,i)=>{p.i=i;","const NVC=%s,prep=()=>PUZZLES.forEach((p,i)=>{p.i=i;p.nv=NVC.includes(p.c)?1:0;"%json.dumps([x[0] for x in NV]))
r("filter(c=>c!='pion'&&c!='celebres'),GOL","filter(c=>c!='pion'&&c!='celebres'&&!NVC.includes(c)),GOL")
r("p.c!='pion'&&!p.soft&&!pris.includes(p.k)","p.c!='pion'&&!p.nv&&!p.soft&&!pris.includes(p.k)")
r("PUZZLES.filter(p=>p.c!='pion'&&!P.p[p.k])","PUZZLES.filter(p=>p.c!='pion'&&!p.nv&&!P.p[p.k])")
r("p.c!='celebres'&&!p.soft&&!p.alt","p.c!='celebres'&&!p.nv&&!p.soft&&!p.alt")
r("jbBon(p)&&p.c!='pion'&&!p.soft","jbBon(p)&&p.c!='pion'&&!p.nv&&!p.soft")
r("pion:[['wK',.3,.6]","pieges:[['bP',.2,.2],['bK',1.5,0],['wQ',0,2],['wB',3,2],[0,2,1.5,0]],pions:[['wK',.2,1],['wP',1.500,1.2],['bK',2.800,.1],[1.500,1.2,1.500,0]],schemas:[['bR',0,0],['bR',3,0],['wB',1.500,2],[1.500,2,1.500,.2]],brillants:[['wQ',0,2],['bP',2.800,.9],['bK',2.800,0],[0,2,2.800,.9]],zugzwang:[['wK',1.500,2],['wP',1.500,1],['bK',1.500,0]],sousprom:[['wP',.2,2],['wN',2.600,.3],[.2,2,2.600,.3]],marathon:[['wR',0,2],['bK',3,0],[0,2,0,.2],[0,.2,2.800,.2]],pat:[['bK',3,0],['bQ',1.200,1.2],['wK',0,2]],pion:[['wK',.3,.6]")
# ---- la deuxieme liste s'ajoute a la premiere, et son absence n'empeche rien ----
r("fetch('problemes.json').then(r=>{if(!r.ok)throw 0;return r.json()}).then(d=>{PUZZLES.push(...d);prep()","Promise.all([fetch('problemes.json').then(r=>{if(!r.ok)throw 0;return r.json()}),fetch('problemes-2.json').then(r=>r.ok?r.json():[]).catch(()=>[])]).then(([d,e])=>{PUZZLES.push(...d,...e);prep()")
n0=len(json.load(open('../problemes.json')));n=n0+len(json.load(open('../problemes-2.json')))+26
r("const NBP=%d;"%(n0+26),"const NBP=%d;"%n)
# ---- un pat voulu compte comme reussi, et le bon mot quand c'est un coup d'ouverture ----
r("juste||t.in_checkmate()){last=g.move(m);k++;if(k>=L.length||g.in_checkmate())return bravo()","juste||t.in_checkmate()||p.c=='pat'&&t.in_stalemate()){last=g.move(m);k++;if(k>=L.length||g.game_over())return bravo()")
r("o.dit(p.soft?'Pas le coup de la partie. Cherche encore.'","o.dit(p.ouv?'Pas le coup que tu as appris. Cherche encore.':p.soft?'Pas le coup de la partie. Cherche encore.'")
r("if(x.in_checkmate()){last=g.move(m);san.push(last.san);txt+=line(last,'Mat aussi ! Une autre façon de finir.')","if(x.in_checkmate()||p.c=='pat'&&x.in_stalemate()){last=g.move(m);san.push(last.san);txt+=line(last,x.in_checkmate()?'Mat aussi ! Une autre façon de finir.':'Pat aussi : la nulle est sauvée.')")
# les tres longs rapportent plus
r("Math.round((10+10*LV(p))*(r.ind?.5:1))","Math.round((10+10*LV(p)+(p.c=='marathon'?20:0))*(r.ind?.5:1))")
r("Math.round((10+10*LV(p))*(help?.5:1))","Math.round((10+10*LV(p)+(p.c=='marathon'?20:0))*(help?.5:1))")
# ---- la page des problemes ----
r("Choisis un thème, ou mélange tout comme en vraie partie.","Choisis un type plus bas, ou enchaîne-les sans fin, à ton niveau.")
r("""+`<button class="act" data-go="serie10">${s10Rep()?'Reprendre la série':'Série de 10'}</button>""","""+`<button class="act nsg" data-go="nonstop">${P.ns&&P.ns.d==jJour()&&!P.ns.z&&P.ns.t>1?'Reprendre Non-stop':'Non-stop'}</button><button class="act sec2" data-go="serie10">${s10Rep()?'Reprendre la série':'Série de 10'}</button>""")
r("""<button class="act sec2" id="mix">Un problème à mon niveau</button>""","")
r("$('#mix').onclick=()=>mix();","")
r("""${CATS.map(([c,n],j)=>{const l=inC(c);if(!l.length)return'';const o=l.filter(p=>P.p[p.k]).length;return`<button class="th" style="--n:${j}" data-go="c-${c}">${dg(c)}<h3>${n}</h3><small>${o} sur ${l.length}</small><i style="--w:${o/l.length*100}%"></i></button>`}).join('')}</div>""","""${(f=>f(x=>!NSA.includes(x[0]))+(ready&&inC('brillants').length?`</div><h2 class="sec g nsh">Pour les avancés</h2><div class="dam fix">${f(x=>NSA.includes(x[0]))}`:''))(q=>CATS.filter(q).map(([c,n],j)=>{const l=inC(c);if(!l.length)return'';const o=l.filter(p=>P.p[p.k]).length;return`<button class="th" style="--n:${j}" data-go="c-${c}">${dg(c)}<h3>${n}</h3><small>${o} sur ${l.length}</small><i style="--w:${o/l.length*100}%"></i></button>`}).join(''))}</div>""")
r("function pageP(){","const NSA=['schemas','brillants','zugzwang','sousprom','marathon','pat'];\nfunction pageP(){")
r("La plupart des problèmes viennent","Les problèmes viennent presque tous")
r("de vraies parties jouées sur Lichess (base ouverte, licence CC0).</p>`)","de vraies parties jouées sur Lichess (base ouverte, licence CC0). Les nouveaux ont été contrôlés coup par coup par Stockfish.</p>`)")
# les vraies parties : visibles tout de suite, sur l'accueil, dans Jouer et dans Profil
r('<i aria-hidden="true"></i></button>`}${neuf()&&!J?','<i aria-hidden="true"></i></button>`}${P.lvl===0&&neuf()?"":cxCarte()}${neuf()&&!J?')
r("${f?'':jeuCarte()}","${f?'':jeuCarte()}${f?'':cxCarte()}")
r("jeuBind();odBind();","jeuBind();odBind();cxBind();")
q="['importer','Mes vraies parties',P.imp?`${P.imp.g.length} parties analysées`:'Chess.com ou Lichess'],"
r(q,"");r("<div class=\"mn\">${[['progres',","<div class=\"mn\">${["+q+"['progres',")
# le coffre attend la fin du probleme en cours
r("function att(){if($('#cqs')||","function att(){if($('#cqs')||A.nsj&&location.hash=='#nonstop'||")
# ---- les pages et la sauvegarde ----
r("function coachCard(){",open('studio/nonstop.js').read()+"function coachCard(){")
r("if(h=='serie10')return pageDix();","if(h=='serie10')return pageDix();if(h=='nonstop')return pageNs();")
r("serie10|course|premiere","serie10|nonstop|course|premiere")
r("['course','Course aux problèmes','Problèmes','wQ'],","['course','Course aux problèmes','Problèmes','wQ'],['nonstop','Non-stop','Problèmes à la chaîne','wQ'],")
r("'s10','pas10','moisV'])if","'s10','pas10','ns','moisV'])if")
r("un('ser',serVal);","un('ser',serVal);un('ns',x=>ob(x)&&hJ(x.d)&&Array.isArray(x.l)&&x.l.length<=40&&x.l.every(y=>Array.isArray(y)&&txt(y[0],80)&&int(y[1],0,2))&&int(x.x,0,1e6)&&int(x.e,100,4000)&&int(x.m,-210,210)&&['n','t','b'].every(k=>x[k]===undefined||int(x[k],0,1e5))&&(x.z===undefined||x.z===1)&&['k','g','s'].every(k=>x[k]===undefined||txt(x[k],80))&&(x.p===undefined||ob(x.p)&&txt(x.p.k,80)&&['n','m','h'].every(k=>int(x.p[k],0,999))));")
i=h.rindex('</style>\n<svg width')
h=h[:i]+""".nsb{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:10px;width:100%;padding:10px 0 0}.nsb>div{display:grid;grid-template-columns:auto 1fr;column-gap:7px;align-items:baseline}.nsb span{grid-column:1/-1;font-size:13px;opacity:.8}.nsb b{font:800 24px/1.1 Gabarito,Figtree,sans-serif}.nsb em{font:700 15px/1 Figtree,sans-serif;font-style:normal}.nsb .up{color:var(--zw)}.cl .nsb .up{color:var(--reussite,var(--zx))}.nst{display:block;margin:0 0 5px!important;font-weight:700!important}
.nsp summary{min-height:44px;display:flex;align-items:center;font-weight:700;cursor:pointer;width:max-content}.nsp p{margin:0 0 10px;font-size:16px;line-height:1.45}#list h2.nsh{margin:34px auto 0;max-width:calc(1080px + 10vw)}
"""+h[i:]
open('studio/app.html','w').write(h)
