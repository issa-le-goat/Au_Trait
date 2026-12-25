"""F5 : duel par lien."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
i=h.index("function chStart(seed){");j=h.index("/* ==== sauvegarde en ligne ==== */",i);h=h[:i]+open('studio/duel.js').read()+h[j:]
r("if(a[0]=='defi'&&ready&&/^[A-Z]{4}$/.test(a[1]))return pageD(a[1]);","if(a[0]=='defi'){let q=h.slice(5);try{q=decodeURIComponent(q)}catch(e){}const k=q.split('~');if(DUC.test(k[0]))return ready?pageD(k[0],k[1]):list('profil',top_('Duel',failed?'Les problèmes ne se sont pas chargés. Vérifie ta connexion et rouvre la page.':'Chargement des problèmes…','','aQ')+'</div></header>')}")
r("if(Q)Q.ok++;","if(Q)chR(1);")
r("if(Q){jp(false);","if(Q){jp(false);chR(0);")
r("if(a[0]=='p'&&PUZZLES[a[1]]){","if(a[0]=='p'&&PUZZLES[a[1]]){duRetour(+a[1]);")
r("{A.rev=null;A.ch=null;A.th=null;","{A.rev=null;if(A.ch||P.duc&&(ready||failed)){A.ch=null;P.duc=null;rawSave()}A.th=null;")
r("P.df={...(R.df||{}),...(P.df||{})};","P.df={...(R.df||{}),...(P.df||{})};if(R.du){P.du=P.du||{};for(const k in R.du){const a=P.du[k],b=R.du[k];P.du[k]=!a||b.r.length>a.r.length?{...b,autre:b.autre||(a||{}).autre}:{...a,autre:a.autre||b.autre}}}")
r("dic('tt',x=>","dic('du',(x,k)=>/^(d[A-Z]{4}|j\\d{4}-\\d{1,2}-\\d{1,2})$/.test(k)&&ob(x)&&Array.isArray(x.r)&&x.r.length<6&&x.r.every(v=>v===0||v===1)&&x.t0>=0&&(x.r.length<5||int(x.t,0,86400))&&(!x.autre||ob(x.autre)&&int(x.autre.s,0,5)&&int(x.autre.t,0,86400)&&Array.isArray(x.autre.r)&&x.autre.r.length==5&&x.autre.r.every(v=>v===0||v===1)&&txt(x.autre.n,20)));dic('tt',x=>")
i=h.index('</style>\n<svg width')
h=h[:i]+""".duc{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:22px}.duc.un{grid-template-columns:minmax(0,260px)}.duc>div{padding:14px;border-radius:18px;background:var(--z1);text-align:center;min-width:0}.duc h3{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.duc p{margin-top:8px;font-size:14px;color:var(--zs)}.dup{display:flex;justify-content:center;flex-wrap:wrap;gap:4px;margin:12px 0 0;padding:0;list-style:none}.dup li{position:relative;width:24px;height:24px;border-radius:50%;display:grid;place-items:center;font-weight:700;font-size:14px}.dup .v{background:var(--za);color:var(--zi)}.dup .x{background:none;box-shadow:inset 0 0 0 2px var(--zs);color:var(--zs)}.dit{margin-top:16px;font-size:19px;font-weight:700}.lb0{display:block;margin-top:20px;font-size:14px;color:var(--zs)}.dn{width:100%;max-width:340px;min-height:48px;margin-top:6px;padding:0 14px;border-radius:14px;font-size:16px;background:var(--z1);color:#fff;border:1px solid var(--z5)}.dul{margin-bottom:14px}
"""+h[i:]
open('studio/app.html','w').write(h)
