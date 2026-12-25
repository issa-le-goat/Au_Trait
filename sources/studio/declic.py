"""Le premier declic."""
import json
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
PB={p['id']:p for p in json.load(open('../problemes.json'))}
def pos(o):return json.dumps({m:[[i,PB[i]['fen'],[x[0] for x in PB[i]['s']],PB[i].get('l',''),PB[i]['r'],f.split()] for i,f in L] for m,L in o.items()},separators=(',',':'))
A={'fourchettes':[('hKn3P','e7g8 e7c8'),('pqW1q','f7h8 f7d8'),('2juSk','e5c6 e5f3')],'clouages':[('KghvL','c4d5 d5g8'),('ThwMc','b5d7 d7e8'),('sqKTm','a3c3 c3f3')],'enfilades':[('oUGwY','h5e5 e5b5'),('IHDze','g2g5 g5g8'),('Adx1n','b5c4 c4f1')],'decouvertes':[('R9i7s','h7g8 d1d8'),('qF3UN','f6g8 f3d5'),('X936A','f3g1 e8e1')]}
C={'decouvertes':[('jiS1X','h7g8 d1d5'),('aCtug','f7h8 c5g5'),('lTrLw','h7g8 d1d8')],'fourchettes':[('VDiex','e7g8 e7d5'),('5sDvf','c4e6 c4b3'),('MddhO','b5e8 b5b4')],'enfilades':[('T1soJ','a8d8 d8g8'),('lNFLy','h2f4 f4d6'),('lADge','h3f5 f5e6')]}
r("function coachCard(){",open('studio/declic.js').read().replace('@@A',pos(A)).replace('@@B',pos(C))+"function coachCard(){")
# routes
r("if(a[0]=='pas'){if(a[1]=='test')","if(a[0]=='declic'&&DM[a[1]])return playDc(a[1],a[2]=='j');if(a[0]=='pas'){if(a[1]=='test')")
r("/^#(p(?!as)|c|d|r)/","/^#(p(?!as)|c|d(?!eclic)|r)/")
r("/^#(pas|oc)-/","/^#(pas|oc|declic)-/",2)
# presentation, accueil, premiers pas
r("first=P.lvl===0&&!ppFini()?'pas-'+ppNx():plan()[0][2][0]","dc=P.lvl>0&&!dcV(dcO()[0]),first=P.lvl===0&&!ppFini()?'pas-'+ppNx():dc?'declic-'+dcO()[0]:plan()[0][2][0]")
r('id="obg">Ma première leçon</button>','id="obg">${dc?\'Commencer : 3 minutes, une idée\':\'Ma première leçon\'}</button>')
r("const last=()=>{const L=P.last;","const last=()=>{const L=P.last;if(!L&&P.lvl>0&&!Object.keys(P.o||{}).length&&!Object.keys(P.p||{}).length&&!dcV(dcO()[0])){const m=dcO()[0];return{go:'declic-'+m,t:'Une position, une idée',s:'Trois minutes pour commencer',m:mini(dcP(m)[0][1])}}")
r("return{go:'oc-italienne-0',t:'Partie italienne, le début'","if(!dcV('fourchettes'))return{go:'declic-fourchettes',t:'Une pièce, deux cibles',s:'Trois minutes, une idée',m:mini(DEC.fourchettes[0][1])};return{go:'oc-italienne-0',t:'Partie italienne, le début'")
r("ppNx()?'pas-'+ppNx():'oc-italienne-0'}","ppNx()?'pas-'+ppNx():dcV('fourchettes')?'oc-italienne-0':'declic-fourchettes'}")
r("go(nx?'pas-'+nx:'oc-italienne-0')","go(nx?'pas-'+nx:dcV('fourchettes')?'oc-italienne-0':'declic-fourchettes')")
# page d'un theme
r("${o?'Continuer':'Commencer'}</button></div></header>","${o?'Continuer':'Commencer'}</button>${DM[c]&&!dcV(c)?`<button class=\"act sec2\" data-go=\"declic-${c}\">Comprendre l'idée, 3 minutes</button>`:''}</div></header>")
# seance
r("return p?'p-'+p.i:''};\nconst seOk","return p?'p-'+p.i:''};\nconst seOk")
r("const seH=s=>{","const seH=s=>{if(s.t=='dec')return DM[s.k]?'declic-'+s.k+(s.m=='j'?'-j':''):'';")
r("const l=seFais(5,3,1);","const dc=dcSe(),l=seFais(5,dc&&!dc.m?2:3,1);if(dc)l.unshift(dc);")
r("pl=n?`${n} révision${n>1?'s':''}, `:'',","dc=dcSe(),pl=(dc?dc.m?'Une position pour vérifier, ':'Un nouveau motif, ':'')+(n?`${n} révision${n>1?'s':''}, `:''),")
r("${pl}3 problèmes et une ouverture.","${pl}${dc&&!dc.m?2:3} problèmes et une ouverture.")
r("if(O)L.push(","const de=S.l.find((s,i)=>s.t=='dec'&&S.r[i]!=null);if(de&&DM[de.k])L.push(`Motif travaillé : <b>${DM[de.k].s}</b>`);if(O)L.push(")
r("(L.length?L.slice(0,3):","(L.length?L.slice(0,4):")
r("/^(o|e|p|pb|ouv)$/.test(s.t)","/^(o|e|p|pb|ouv|dec)$/.test(s.t)")
r("/^(test|learn)$/.test(s.m)","/^(test|learn|j)$/.test(s.m)")
r("un('sea',x=>","un('dec',x=>ob(x)&&Object.keys(x).every(k=>DM[k]&&ob(x[k])&&hJ(x[k].j)&&[0,1,null,undefined].includes(x[k].a)&&[0,1,2,undefined].includes(x[k].b)&&[0,1,undefined].includes(x[k].l)&&[1,undefined].includes(x[k].x)));un('sea',x=>")
r("hMerge(R,N);","hMerge(R,N);if(R.dec&&typeof R.dec=='object'){P.dec=P.dec||{};for(const k in R.dec){const a=P.dec[k],b=R.dec[k];if(DM[k]&&b&&typeof b=='object'&&(!a||a.x&&!b.x||a.l===undefined&&b.l!==undefined||a.l===undefined&&!N&&!b.x))P.dec[k]=b}}")
i=h.index('</style>\n<svg width')
h=h[:i]+""".dcc{padding:16px 18px;border-radius:18px;background:var(--z1);color:#fff}.dcc.ok{background:#0b6b50}.dcc h2{font:800 clamp(22px,6.500vw,28px)/1.15 Gabarito,Figtree,sans-serif;text-wrap:balance}.dcc h2 svg{width:30px;height:30px;margin-right:8px;vertical-align:-6px;fill:none;stroke:currentColor;stroke-width:3.500;stroke-linecap:round;stroke-linejoin:round}.dcf{margin-top:8px}@media(max-height:680px){#panel:has(.dcf),#panel:has(.dcc){padding-top:6px;padding-bottom:4px;gap:4px}#panel:has(.dcf) .idp{margin-bottom:4px}#panel .dcf{margin:0}#panel:has(.dcf) .co{margin:0}.dcc{padding:10px 14px}.dcc h2{font-size:21px}.dcc p{font-size:15px}}.dcc p{margin-top:6px;line-height:1.4}
"""+h[i:]
open('studio/app.html','w').write(h)
