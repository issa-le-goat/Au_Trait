"""La question avant de jouer se lit sans defiler sur un petit ecran : echiquier reduit, avatar cache, boutons courts cote a cote."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function draw(){if(film)return;if(qs&&!over)return qmDraw();","function draw(){if(film)return;if(qs&&!over)return qmDraw();$('#play').classList.remove('qz');")
r("function qmDraw(){const v=qs,","function qmDraw(){$('#play').classList.add('qz');const v=qs,")
r("[['Changer de coup',()=>{fini(true)","[['Changer',()=>{fini(true)")
r("['Garder mon coup',()=>{fini(false)","['Garder',()=>{fini(false)")
r("function route(){","function route(){$('#play').classList.remove('qz');")
i=h.rindex('</style>\n<svg width');h=h[:i]+'''/* la question tient sans defiler, meme en 320 x 568 */
@media(max-height:700px){#play.qz #panel .kv0,#play.qz #panel .co>svg{display:none}#play.qz #panel .co{display:block}#play.qz #panel .bul{margin:0}}
@media(max-height:700px) and (max-aspect-ratio:1/1){#play.qz #board{--s:min(100vw,44dvh)}}
'''+h[i:]
open('studio/app.html','w').write(h)
