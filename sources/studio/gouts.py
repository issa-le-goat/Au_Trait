"""T3 : le choix des problemes s'adapte, et dit pourquoi."""
import re
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
i=h.index('function mixPick(plus=0,sauf=[])');j=h.index('/* ==== lecons ==== */',i)
h=h[:i]+open('studio/gouts-regles.js').read()+open('studio/gouts.js').read()+'\n'+h[j:]
r("if(h=='seance')return pageSea();","if(h=='pourquoi')return pageGo();if(h=='seance')return pageSea();")
# signaux
r("P.p[p.k]=1;gain(n,'p');save()}","P.p[p.k]=1;gain(n,'p');glNote(p.c,r.ok?'r':r.miss?'e':'i',p.k);save()}")
r("jp(true);seFait(!help&&!miss);","jp(true);seFait(!help&&!miss);if(!Q)glNote(p.c,miss?'e':help?'i':'r',p.k);")
# ecran d'un probleme
r("let k=0,hint=0,help=false,last=null,san=[],txt='',warn='',done=false,miss=0,dl='';const Q=A.ch;","let k=0,hint=0,help=false,last=null,san=[],txt='',warn='',done=false,miss=0,dl='',rz=null;const Q=A.ch,rz0=A.mix&&(A.rz||{})[p.k]?gouCode(p,A.rz[p.k]):0;")
h,n=re.subn(r"if\(A\.mix&&\(done&&!C\|\|!k\)\)h=`<p class=\"mx.*?</p>`\+h;A\.mxa=p\.k;","if(done&&rz0)h+=rz=rz||gouHtml(p,rz0);",h,flags=re.S);assert n==1,n
# serie de 10
r("met=(p,g)=>{if(p){pris.push(p.k);l.push([p.k,g])}return p}","met=(p,g,r)=>{if(p){pris.push(p.k);l.push([p.k,g,r||(A.rz||{})[p.k]||'v'])}return p}")
r("met(j==3&&re?pbDe(re):mixPick(0,pris)||reste(),'n')","j==3&&re?met(pbDe(re),'n','p'):met(mixPick(0,pris)||reste(),'n')")
r("{const o=rates()[0];if(o)return o;","{const o=rates()[0];if(o){(A.rz=A.rz||{})[o.k]='o';return o}")
r("vieux=sens&&!calm()?","rz=vu?0:gouCode(p,S.l[v][2]),vieux=sens&&!calm()?")
r("v<S.i||S.r[v]!==undefined,[k,ge]=S.l[v]","v<S.i||S.r[v]!==undefined,[k,ge]=s10Choix(v)")
r("const s10Plus=(p,e)=>{};","const s10Plus=(p,e,r)=>{if(p.c!='celebres')e.insertAdjacentHTML('beforeend',gouHtml(p,r))};\n/* le sujet se decide au moment d'arriver : la serie s'adapte des les premiers resultats */\nfunction s10Choix(v){const S=P.s10,x=S.l[v];if(S.r[v]!==undefined||v<S.i||x[3])return x;if(x[1]=='n'&&!'op'.includes(x[2])){const p=mixPick(0,S.l.filter((_,j)=>j>v).concat(S.l.slice(0,v)).map(y=>y[0]));if(p)S.l[v]=[p.k,'n',A.rz[p.k],1]}S.l[v][3]=1;rawSave();return S.l[v]}")
r("s10Plus(p,pan);","s10Plus(p,pan,rz);")
r("P.pas10=[...(P.pas10||[]).filter(x=>x!=k),k].slice(-30);","P.pas10=[...(P.pas10||[]).filter(x=>x!=k),k].slice(-30);glNote(p.c,'p',k);")
# accueil
r('<button class="jbl" id="jba"></button></div></div></section>','<button class="jbl" id="jba"></button></div><p id="jbr" hidden></p></div></section>')
r("let j=0;A.jbt=0;","const rz=gouCode(p,(A.rz||{})[p.k]||'v');let j=0;A.jbt=0;")
r("'C\\'est ça !','ok');bg.textContent='Continuer';","'C\\'est ça !','ok');$('#jbr').textContent=gouTxt(p.c,rz);$('#jbr').hidden=p.c=='celebres'||p.c=='pion';journal('choix_raison',{raison:rz});bg.textContent='Continuer';")
# profil : l'ancien reglage devient une page
h,n=re.subn(r'<h3 style="margin-top:18px">Adapter à mes points faibles</h3>.*?</div>','<h3 style="margin-top:18px">Pourquoi ces problèmes ?</h3><p class="foot">Vois ce que je choisis pour toi, et change-le.</p><button class="act sec2" data-go="pourquoi">Voir et régler</button>',h,flags=re.S);assert n==1,n
h,n=re.subn(r"\$\('#ada'\)\.onclick=.*?x==b\)\)\};?","",h,count=1,flags=re.S);assert n==1,n
r("hMerge(R,N);","hMerge(R,N);gouFusion(R);")
r("un('ser',serVal);","un('ser',serVal);un('glz',x=>int(x,0,1e9));if(Array.isArray(Q.gl))o.gl=Q.gl.filter(x=>Array.isArray(x)&&int(x[0],0,1e9)&&txt(x[1],20)&&/^[riep+-]$/.test(x[2])&&txt(x[3],80)).slice(-300);")
i=h.rindex('</style>\n<svg width')
h=h[:i]+""".gor{margin:0;font-size:15px;opacity:.85}.gor button{min-height:44px;padding:0 6px;text-decoration:underline;text-underline-offset:3px;color:inherit}.gou{display:flex;flex-wrap:wrap;gap:8px}.gou button{min-height:44px;padding:0 14px;border-radius:12px;background:var(--z1);font-weight:600;font-size:14px}.gou [aria-pressed=true]{box-shadow:inset 0 0 0 2px var(--zx)}.gou [aria-pressed=true]::before{content:'✓ '}#jbr{margin:8px 0 0;font-size:15px;opacity:.85}
.gsw{display:flex;align-items:center;gap:16px;margin-top:20px}.gsw span{flex:1}.gsw small{display:block;opacity:.75}#gsa{width:60px;height:44px;flex:none;padding:6px 0;display:block}#gsa i{display:block;width:60px;height:32px;border-radius:16px;background:rgb(var(--zxr)/.14);box-shadow:inset 0 0 0 2px rgb(var(--zxr)/.55);position:relative}#gsa i::after{content:'';position:absolute;top:6px;left:6px;width:20px;height:20px;border-radius:50%;background:var(--zx);transition:transform .18s var(--e)}#gsa[aria-checked=true] i{background:var(--za);box-shadow:none}#gsa[aria-checked=true] i::after{transform:translateX(28px);background:var(--zi)}
.gol>div{display:grid;grid-template-columns:minmax(0,1fr) 30% 48px;gap:12px;align-items:center;min-height:52px;font-weight:600}.gol small{display:block;font-weight:500;opacity:.75}.gol i{height:10px;border-radius:5px;background:rgb(var(--zxr)/.12);overflow:hidden}.gol u{display:block;height:100%;border-radius:5px;background:var(--zx);transform-origin:0 0}.gol em{font-style:normal;text-align:right;font-variant-numeric:tabular-nums}
"""+h[i:]
open('studio/app.html','w').write(h)
