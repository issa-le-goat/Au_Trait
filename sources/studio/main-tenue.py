"""Lot « par la main » : qui parle dans les bulles, des coups montres dans la premiere partie, et la lecon qui repond a l'erreur."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("const PPG=['Pour commencer'",open('studio/main-tenue.js').read()+"const PPG=['Pour commencer'")
# --- le nom au-dessus de ce que dit l'adversaire, et de ce que dit Kavi a cote de lui
r('${face(b)}<p class="bul">','${face(b)}<p class="bul">${bnm(b)}',2)
r("${face(b,'ok')}<p class=\"bul\">","${face(b,'ok')}<p class=\"bul\">${bnm(b)}")
r("${face(b,r=='l'?'yes':'ok')}<p class=\"bul\">","${face(b,r=='l'?'yes':'ok')}<p class=\"bul\">${bnm(b)}")
r("${odFace()}<p class=\"bul\">","${odFace()}<p class=\"bul\">${bnm(b)}")
r("const row=(f,t)=>`<div class=\"co\">${f}<p class=\"bul\">${t}</p></div>`;","const row=(f,t)=>`<div class=\"co\">${f}<p class=\"bul\">${bnm(b)}${t}</p></div>`;")
r("${kavi('ok','in')}<div class=\"bul\">${t}</div></div>`:''}${g.in_check()","${kavi('ok','in')}<div class=\"bul\">${knm}${t}</div></div>`:''}${g.in_check()")
r("${kavi(bad&&!ht?'oups':'ok','in')}<div class=\"bul\">${kt}","${kavi(bad&&!ht?'oups':'ok','in')}<div class=\"bul\">${knm}${kt}")
# --- premiere partie : les premiers coups
r("const D=my?prDanger(g):{},t=kaviDit(D),m=mat();if(L.includes('d')&&my&&Object.keys(D).length)B.arrow(...Object.keys(D).map(s=>[s,null,'#e0321c']));",
"""const D=my?prDanger(g):{},m=mat(),k0=kaviDit(D),gd=my&&!R.n&&!k0&&!g.in_check()?prGuide(g,G.m.length):null;let t=k0;if(gd)t=(G.m.length?'':'Je t\\'aide pour les premiers coups. ')+gd.t+(gd.f>1?' Suis la flèche.':'');else if(my&&!R.n&&!k0&&!K.l&&G.m.length>7){K.l=G.m.length;t='À toi de jouer, maintenant. Avant chaque coup, regarde ce que son dernier coup attaque.'}
  if(L.includes('d')&&my&&Object.keys(D).length)B.arrow(...Object.keys(D).map(s=>[s,null,'#e0321c']));else if(gd)B.arrow(gd.f>1?[gd.a,gd.b]:[gd.a,null,'var(--zw)']);""")
# --- fin de partie : la lecon d'abord
r("s1=q?null:sugFin({M:G.m,me:'w',g,r:over,quit,h:G.h});","s1=q?null:sgCours(G.m,'w',PRH[G.h][0],quit)||sugFin({M:G.m,me:'w',g,r:over,quit,h:G.h});")
r("sg0=G.rp||over=='l'&&!OD(b)&&sortie2()?null:sugFin(","sg0=(G.rp?null:sgCours(G.m,me,null,quit))||(G.rp||over=='l'&&!OD(b)&&sortie2()?null:sugFin(")
r("sugFin({M:G.m,me,g,r:over,quit,od:OD(b)});h=","sugFin({M:G.m,me,g,r:over,quit,od:OD(b)}));h=")
r("<button class=\"sgf\" id=\"sgf\">${s.i===undefined?'':","<button class=\"sgf${s.f?' sgc':''}\" id=\"sgf\">${s.f?`<span class=\"sgm\">${miniS(s.f,s.me=='b')}</span>`:''}${s.i===undefined?'':")
r("|echec|","|echec|danger|")
# --- echiquier : une croix, et un mat qu'on explique avant que le roi ne tombe
r("for(const[a,b,col]of this.arr||[]){const[x,y]=ct(a);if(!b){","for(const[a,b,col]of this.arr||[]){const[x,y]=ct(a);if(b=='x'){h+=`<path d=\"M${x-.27} ${y-.27}L${x+.27} ${y+.27}M${x+.27} ${y-.27}L${x-.27} ${y+.27}\" stroke=\"#fff\" stroke-width=\".24\" stroke-linecap=\"round\"/><path d=\"M${x-.27} ${y-.27}L${x+.27} ${y+.27}M${x+.27} ${y-.27}L${x-.27} ${y+.27}\" stroke=\"${col}\" stroke-width=\".15\" stroke-linecap=\"round\"/>`;continue}if(!b){")
r("if(last&&g.in_checkmate())for(","if(last&&g.in_checkmate()&&!this.nf)for(")
r("init(){const b=$('#board');","init(){this.nf=0;const b=$('#board');")
i=h.rindex('</style>\n<svg width');h=h[:i]+"""/* bulles : une queue vers celui qui parle, et son nom */
#panel .co{align-items:start}#panel .co>.kv0{align-self:start;margin:0}
.co>.bul{border-radius:calc(16px*var(--sq,1))}.co>.bul::before{content:"";position:absolute;left:-9px;top:19px;width:10px;height:18px;background:inherit;clip-path:polygon(100% 0,0 50%,100% 100%)}#panel .co>.ask.bul::before{left:-10px;background:var(--zd)}
.co>.bul:is(ul)::before{display:none}@media(max-height:700px){#play.qz #panel .bul::before{display:none}}
.bul .bnm{display:block;margin:0 0 2px;font-size:15px;font-weight:700;color:var(--zw)}.cl .bul .bnm{color:var(--zd)}
.ppn{justify-self:start;margin:0;padding:3px 10px;font-size:14px;font-weight:700;border-radius:calc(9px*var(--sq,1));background:rgb(var(--zxr)/.14)}
@media(max-height:600px) and (max-aspect-ratio:1/1){.ppn{display:none}}
.sgc{align-items:flex-start}.sgm{width:84px;flex:none!important;border-radius:6px;overflow:hidden}.sgm svg{display:block;width:100%}
"""+h[i:]
open('studio/app.html','w').write(h)
