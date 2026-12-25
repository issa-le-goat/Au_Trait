"""T7 : le rendez-vous du vendredi."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function coachCard(){",open('studio/vendredis.js').read()+open('studio/vendredi.js').read()+"function coachCard(){")
r("if(h=='defier')return pageDefier();","if(h=='defier')return pageDefier();if(h=='vendredis')return pageVe();if(a[0]=='vendredi')return playVe(h.slice(9));")
r('${J?jbHtml():""}<div id="kc">','${veCarte(1)}${J?jbHtml():""}<div id="kc">')
r('sur ${MATES.length}</div></div>`}','sur ${MATES.length}</div></div>${veCarte()}`}')
r("!location.hash.startsWith('#position-')","!/^#(position|vendredi)-/.test(location.hash)")
r("gouFusion(R);","gouFusion(R);if(R.ve)P.ve=Object.fromEntries([...new Set([...Object.keys(P.ve||{}),...Object.keys(R.ve)])].map(k=>[k,Math.min((P.ve||{})[k]||9,R.ve[k]||9)]));")
r("un('ser',serVal);","un('ser',serVal);dic('ve',(x,k)=>int(x,1,2)&&/^[a-z0-9]{3,20}$/.test(k));")
r("['positions','Mes positions gardées','Profil','wB'],","['positions','Mes positions gardées','Profil','wB'],['vendredis','Les vendredis précédents','Problèmes','wQ'],")
i=h.rindex('</style>\n<svg width')
h=h[:i]+""".vec{display:flex;align-items:center;gap:14px;width:100%;margin-top:14px;padding:10px;border-radius:18px;background:var(--z1);color:var(--zx);text-align:left}.vec .mb,.vec>svg{width:72px;height:72px;flex:none;border-radius:8px}.vec small{display:block;opacity:.75}.vec b{font-size:17px;line-height:1.25}.vec.an{padding:12px 16px}.vec.an b{display:block;font-size:16px}.vec.an button{min-height:44px;padding:0;text-decoration:underline;text-underline-offset:3px;color:inherit;font-size:14px}
.vep{display:flex;gap:18px;list-style:none;margin:0;padding:12px 0;font-size:14px}.vep li{opacity:.65;padding-bottom:4px}.vep [aria-current]{opacity:1;font-weight:700;box-shadow:0 2px 0 var(--za)}
"""+h[i:]
open('studio/app.html','w').write(h)
