"""Premiere visite : rappel de niveau discret, « Premiers pas » en premier, animation de depart courte ensuite."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
# le niveau : une ligne sous le bouton, qui s'ouvre au doigt. La grande question reste dans la presentation et dans Ma journee
r("${P.lvl==null?`<div id=\"kc\">${coachCard()}</div>`:nv?","${P.lvl==null?`<div id=\"kc\" class=\"nvr\"><button id=\"nvq\" aria-expanded=\"false\" aria-controls=\"nvl\">Tu sais déjà jouer ? <u>Choisir mon niveau</u></button><div class=\"chips\" id=\"nvl\" hidden>${['Je débute','Je joue souvent','Je joue en club'].map((t,i)=>`<button data-lvl=\"${i}\">${t}</button>`).join('')}</div></div>`:nv?")
r("else if(e.target.id=='chg')P.lvl=null;","else if(e.target.closest('#nvq')){const o=$('#nvl').hidden;$('#nvl').hidden=!o;$('#nvq').setAttribute('aria-expanded',o);return}else if(e.target.id=='chg')P.lvl=null;")
r("if(b){P.lvl=+b.dataset.lvl;save()}else if(e.target.closest","if(b){P.lvl=+b.dataset.lvl;if(P.lvl&&P.last&&P.last.h=='pas'&&!PAS.some(p=>ppF(p.k)))delete P.last;save()}else if(e.target.closest")
# sans niveau choisi et sans rien de commence, on part des pieces
r("||!L&&P.lvl===0&&!ppFini()&&!Object.keys(P.o||{}).length)return ppCarte();","||!L&&(P.lvl===0||P.lvl==null&&neuf())&&!ppFini()&&!Object.keys(P.o||{}).length)return ppCarte();")
r("return{go:'pas-'+k,t:p.N,s:n?","return{go:'pas-'+k,t:n?p.N:'Premiers pas',s:n?")
# l'animation complete se joue a chaque ouverture, sauf si on revient en pleine partie ou en plein exercice. « Revoir l'animation » la rejoue en entier
r("function intro(){if(calm()||$('#intro'))return;","""function introV(){let vu=P.ob||P.xp;try{vu=vu||localStorage.getItem('introVu');localStorage.setItem('introVu','1')}catch(e){}if(!vu||$('#play').hidden)return intro();if(calm())return;const c=$('#ob .obk .cav')||$('.home .cav');if(c)an(c,[{transform:'translateY(-26px)',opacity:0},{transform:'translateY(3px)',opacity:1,offset:.7},{transform:'none',opacity:1}],{duration:360,easing:'cubic-bezier(.3,.1,.3,1)'})}
function intro(){if(calm()||$('#intro'))return;""")
r("test(location.hash))intro();","test(location.hash))introV();")
i=h.rindex('</style>\n<svg width')
h=h[:i]+""".nvr{margin:10px 0 0}#nvq{padding:0;min-height:44px;text-align:left;font-size:15px;color:var(--shs)}#nvq u{color:var(--zx);font-weight:700;text-underline-offset:3px}.nvr .chips{margin:4px 0 10px;flex-wrap:wrap}
"""+h[i:]
open('studio/app.html','w').write(h)
