"""C5 : le film de la partie."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function coachCard(){",open('studio/film.js').read()+"function coachCard(){")
r("if(h=='express')return pageX();","if(h=='film')return pageFilm();if(h=='films')return pageFilms();if(a[0]=='film')return filmAmi(h.slice(5));if(h=='express')return pageX();")
r("!/^#(position|vendredi)-/","!/^#(position|vendredi|film)-/")
# fin de partie et fin de duel
r("if(!G.rp)btNote(b.id,","filmPose(G,b,over,quit?'abandon':g.in_checkmate()?'mat':'nulle',0);if(!G.rp)btNote(b.id,")
r("'<button class=\"act sec2 dqd\" data-go=\"defier\">Créer un défi pour un ami</button>':'')","'<button class=\"act sec2 dqd\" data-go=\"defier\">Créer un défi pour un ami</button>':'')+(A.fg?'<button class=\"act sec2 dqd\" data-go=\"film\">Voir le film</button>':'')")
r("P.xq=null;P.xs={j:jJour(),n:(P.xs","filmPose(D,b,r,f,D.d);P.xq=null;P.xs={j:jJour(),n:(P.xs")
r("moment décisif…</p></div>${","moment décisif…</p></div>${A.fg?'<button class=\"act sec2 dqd\" data-go=\"film\">Voir le film</button>':''}${")
r("['empreintes','Mes empreintes',(P.em||[]).length?","['films','Mes films',(P.fi||[]).length?`${P.fi.length} gardé${P.fi.length>1?'s':''}`:'Les moments forts de tes parties'],['empreintes','Mes empreintes',(P.em||[]).length?")
r("gouFusion(R);","gouFusion(R);if(Array.isArray(R.fi)){const m={};for(const F of[...R.fi,...(P.fi||[])])m[F.m]=F;P.fi=Object.values(m).sort((a,b)=>a.j<b.j?1:-1).slice(0,FIMAX)}")
r("un('ser',serVal);","un('ser',serVal);if(Array.isArray(Q.fi)){o.fi=[];for(const F of Q.fi.slice(0,20)){if(!ob(F)||!txt(F.m,2900)||!/^[wb]$/.test(F.me)||!txt(F.b,20)||!hJ(F.j)||!/^[wlnpr5]$/.test(F.r)||!/^(mat|nulle|abandon|temps)$/.test(F.e)||!Array.isArray(F.k)||!F.k.length||F.k.length>3)continue;const g=new Chess(),M=F.m.split(' ');if(M.every(s=>san(s)&&g.move(s))&&F.k.every(k=>ob(k)&&int(k.n,0,M.length-1)&&/^[btf]$/.test(k.t)&&(k.x===undefined||san(k.x))))o.fi.push({m:F.m,me:F.me,b:F.b,r:F.r,e:F.e,j:F.j,k:F.k.map(k=>({n:k.n,t:k.t,...(k.x?{x:k.x}:{})}))})}}")
i=h.rindex('</style>\n<svg width')
h=h[:i]+"""#board.film .pc{transition-duration:.35s}#board.film.fort .pc{transition-duration:.7s;transition-timing-function:cubic-bezier(.3,.05,.2,1)}
"""+h[i:]
open('studio/app.html','w').write(h)
