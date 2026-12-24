import re,json
exec(open('studio/jeu2d.py').read())
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
# --- couleurs : la palette de l'accueil partout
i=h.index('/* ===== accueil : palette cobalt');j=h.index('</style>',i);c=h[i:j]
H='body:has(#list:not([hidden]) .home)'
c=c.replace('body:not(.dw):has(#list:not([hidden]) .home)','body:not(.dw)').replace(':has(#list:not([hidden]) .home)','')
c=c.replace('#list:has(.home)','#list').replace(':root[style*="#4f8b8d"] #list:not([hidden]):has(.home)','.zz').replace('#list .home .art','.zz .art').replace('#list .home','#list .top').replace('.home::before','.top::before').replace('.home .fl','.zz .fl')
c=c.replace('#list .top h1+p{min-height:5.8em}','#list .home h1+p{min-height:5.8em}')
h=h[:i]+c+open('studio/site.css').read()+h[j:]
# --- anciens verts et corail du code
i=h.index('const SETS=[');j=h.index('];',i);S=h[i:j];h=h[:i]+'@@S@@'+h[j:]
k=h.index('const BOTS=[');l=h.index('\n];',k) if '\n];' in h[k:k+30000] else h.index('const face=',k);BB=h[k:l];h=h[:k]+'@@B@@'+h[l:]
for a,b in [('#ff7d5e','#1f6bff'),('#f0522f','#1f6bff'),('#1d0d08','#fff'),('#d8431f','#1f6bff'),('#d43d1f','#1f6bff'),('#ff9a80','#7db0ff'),('#0c3a3e','#1b1e27'),('#0a2f33','#111217'),('#072a2d','#111217'),('#0f4448','#23262f'),('#17363a','#23262f'),('#17575b','#1d3f9c'),('#2b7276','#3a4152'),('#0a2a2d','#0b0c10'),('#6fc7c0','#7db0ff'),('#8fd6d0','#7db0ff'),('#a9e0db','#b9d2ff'),('#c5dbd6','#c3ccd6'),('#d5e6e2','#ccd4de')]:h=h.replace(a,b)
S=S.replace("['Atelier','#e6eee8','#4f8b8d',0,'c']","['Atelier','#f1f4f8','#8a9bb3',0,'a','#ffffff','#14161c','#1d2029','#0b0c10','#dbe3ec']");assert "'a','#ffffff'" in S
h=h.replace('@@S@@',S).replace('@@B@@',BB.replace('#ff7d5e','#1f6bff').replace("c:'#2f3a40'","c:'#3a4152'"))
r("c(this.last.from,'#ffd23f',.45)+c(this.last.to,'#ffd23f',.6)","c(this.last.from,'#3f86ff',.42)+c(this.last.to,'#3f86ff',.62)")
r("c(sn(s),'#1f6bff',.5)","c(sn(s),'#1f6bff',.45)")
r('Les cases corail montrent sa cage','Les cases bleues montrent sa cage')
r('Petites pièces : Colin','Pièces du set Atelier : dessinées pour l\'appli. Pièces classiques : Colin')
r('min-height:52px;background:#4f8b8d}','min-height:52px;background:#8a9bb3}')
h=h.replace('rgb(3 18 20/.72)','rgb(8 9 13/.8)')
# --- pieces
r('aria-hidden="true">@@PIECES@@','aria-hidden="true">@@PIECES@@'+syms()+tsyms()+'<symbol id="lN" viewBox="0 -14 276 336"><path d="@@CVO@@" fill="var(--lf,none)" stroke="var(--ls,#fff)" stroke-width="3.600" stroke-linejoin="round"/></symbol>')
O=json.loads(re.search(r'const CVO=(".*?"),CVF=',h).group(1));h=h.replace('@@CVO@@',O)
r('<svg><use href="#${t[2]}"/></svg><span>${t[1]}','<svg class="fix"><use href="#a${t[2]}"/></svg><span>${t[1]}')
r('<svg aria-hidden="true"><use href="#${k}"/></svg><span><b>${esc(t)}','<svg class="fix" aria-hidden="true"><use href="#a${k}"/></svg><span><b>${esc(t)}')
r('<use href="#w${p}"/></svg><span>${t}','<use href="#aw${p}"/></svg><span>${t}')
r('`<use href="#${p}" x="${x}" y="${y}"','`<use href="#a${p}" x="${x}" y="${y}"')
r('<use href="#rw${b.p}" x="5" y="3" width="38" height="42"/>',"<use href=\"#a${b.l>6&&b.id!='odette'?'b':'w'}${b.p}\" x=\"6\" y=\"4\" width=\"36\" height=\"36\"/>")
i=h.index("${b.id=='odette'?'<g fill");j=h.index(":''}</svg>`;",i);h=h[:i]+"${b.id=='odette'?'<g fill=\"none\" stroke=\"#14161c\" stroke-width=\"1.100\"><circle cx=\"21.300\" cy=\"15.300\" r=\"2.400\" fill=\"#fff\"/><circle cx=\"27\" cy=\"15.300\" r=\"2.400\" fill=\"#fff\"/></g>'"+h[j:]
h=h.replace("['P','R','B','N','Q','K'].map(k=>`<button","['P','R','B','N','Q','K'].map(k=>`<button")
i=h.index('const rel=k=>');j=h.index('\n',i);h=h[:i]+"const rel=k=>`<svg class=\"rl ${k[1]=='N'?'n':''}\" viewBox=\"${k[1]=='N'?'0 -14 276 336':'0 0 120 240'}\" aria-hidden=\"true\"><use href=\"#l${k[1]}\"/></svg>`;"+h[j:]
r('<use href="#aK" x="11" y="4" width="26" height="38"/>','<use href="#lK" x="13" y="5.500" width="22" height="37" style="--lf:#fff;--ls:#1b1e27"/>')
# --- en-tetes : piece dessinee comme un plan
ST="const ST={italienne:'B',espagnole:'R',ecossaise:'N','gambit-dame':'Q',londres:'P',alien:'N',sicilienne:'K',francaise:'P','caro-kann':'R',scandinave:'Q','est-indienne':'K',moderne:'B'};\n"
i=h.index('const top_=');j=h.index("${x||''}<h1>",i)
h=h[:i]+ST+"""const plq=k=>k=='N'||k=='M'?`<svg class="art" viewBox="0 -14 276 336" aria-hidden="true"><g class="pq"><path d="M141 -10V318M20 228H262M20 274H262M60 34H262"/><circle cx="100" cy="108" r="40"/><circle cx="44" cy="143" r="20"/><circle cx="135" cy="120" r="86"/></g><use href="#lN" width="276" height="336" y="-14"/></svg>`:`<svg class="art" viewBox="-30 -10 190 260" aria-hidden="true"><g class="pq"><path d="M60 -8V248M-20 160H140M-20 221H140M-20 ${{P:79,R:62,B:24,Q:19,K:2}[k]}H140M132 ${{P:79,R:62,B:24,Q:19,K:2}[k]}V234M128 ${{P:85,R:68,B:30,Q:25,K:8}[k]}l4 -6l4 6M128 228l4 6l4 -6"/><circle cx="60" cy="${{P:102,R:80,B:68,Q:58,K:54}[k]}" r="${{P:23,R:36,B:36,Q:40,K:40}[k]}"/><circle cx="19" cy="184" r="27"/><circle cx="101" cy="184" r="27"/><text x="139" y="150" transform="rotate(90 139 150)">${{P:155,R:172,B:210,Q:215,K:232}[k]}</text></g><use href="#l${k}" width="120" height="240"/></svg>`;
const top_=(h,p,x,a,c='')=>`<header class="top g ${c}"><div class="in"><div class="fl"></div>${plq(a[1])}"""+h[j:]
r("‹ Ouvertures</button>','aN','long')","‹ Ouvertures</button>','a'+(ST[o.id]||ST[o.vs]||'N'),'long')")
r("comment finir une partie gagnée.','','aK')","comment finir une partie gagnée.','','aB')")
i=h.index('claude:search" content="');j=h.index('">',i);m=h[i:j]
m=m.replace("Accueil noir obsidienne avec un cavalier tracé comme un plan d'architecte, qui se dessine un peu plus à chaque niveau,","Fond noir, cartes gris glacé, boutons bleus et grand échiquier éclairé en bleu ; à l'accueil, un cavalier tracé comme un plan d'architecte se dessine un peu plus à chaque niveau ;")
m=re.sub(r"des cartes gris glacé et des boutons bleu vif, autres pages avec de grandes pièces éclairées sur fond pétrole, page des thèmes en damier","pièces d'échecs au trait avec anneaux et gros socle",m).replace('flèches corail','flèches bleues');h=h[:i]+m+h[j:];print(m[-520:])
open('studio/app.html','w').write(h)
