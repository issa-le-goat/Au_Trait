import re,json,subprocess
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
i=h.index('<style>');j=h.index('</style>',i);c=h[i:j];J=h[j:]
# texte pose sur l'accent
def rule(m):
    b=m.group(0)
    if re.search(r'background:(var\(--co\)|#1f6bff)',b):b=re.sub(r'(?<![-\w])color:#fff\b','color:var(--zi)',b)
    return b
c=re.sub(r'\{[^{}]*\}',rule,c)
for a,b in [('#list .act{color:#fff}','#list .act{color:var(--zi)}'),
('body .pil :is([aria-current],[data-on]),body #plus.x{color:#fff!important}','body .pil :is([aria-current],[data-on]),body #plus.x{color:var(--zi)!important}'),
('#list .cont i::before{border-left-color:#fff}','#list .cont i::before{border-left-color:var(--zi)}'),
('body #dw button:is(:hover,:active,:focus-visible),body #dw button:is(:hover,:active,:focus-visible) :is(small,em){color:#fff}body #dw .who:hover .xpb i,body #dw .dj:hover .on{background:#fff}','body #dw button:is(:hover,:active,:focus-visible),body #dw button:is(:hover,:active,:focus-visible) :is(small,em){color:var(--zi)}body #dw .who:hover .xpb i,body #dw .dj:hover .on{background:var(--zi)}')]:
    assert c.count(a)==1,(a[:60],c.count(a));c=c.replace(a,b)
c=re.sub(r'(\.vd i\{[^}]*?)color:#fff',r'\1color:var(--zi)',c)
c=re.sub(r'(::before\{content:"";border:solid transparent;border-width:9px 0 9px 15px;border-left-color:)#fff',r'\1var(--zi)',c)
c=c.replace('--btn:#1f6bff;--bti:#fff','--btn:#1f6bff;--bti:var(--zi)').replace('--btn:#111217;--bg:#dfe5eb','--btn:#111217;--bti:#fff;--bg:#dfe5eb')
M={'#111217':'zg','#23262f':'z1','#1b1e27':'z2','#1e2028':'z2','#16181f':'z2','#2a2e39':'z3','#dfe5eb':'zk','#c3ccd6':'zk2','#c3ccd8':'zk2','#cfd7e0':'zk3','#b9c3cf':'zk4','#1f6bff':'za','#7db0ff':'zl','#9fc2ff':'zl','#1450d8':'zd','#3f78ff':'zb1','#1c3f9c':'zb2','#1a3580':'zb2','#101d42':'zb3','#17275a':'zb3','#16245a':'zb3','#b3bcc8':'zs','#ccd4de':'zs','#474f5c':'zt','#3a4152':'z3'}
def V(s):
    for a,b in M.items():s=s.replace(a,f'var(--{b})')
    return re.sub(r'rgb\(125 176 255/\.(\d+)\)',lambda m:f"color-mix(in srgb,var(--zl) {int(m.group(1).ljust(2,'0'))}%,transparent)",s)
c=V(c)
js=open('studio/theme.js').read()
# valeurs de depart (theme bleu), avant que le script tourne
k=js.index('setTh();\nfunction');L=js[:k].replace('function setTh','function _s')
D=subprocess.run(['node','-e',L+";console.log(thCss('bleu'))"],capture_output=True,text=True,check=True).stdout.strip()
c+=f'\n:root{{{D}}}\n'+""".tcs .it{text-align:left}#list .tcs .it{--c:var(--zk)}.tcp{position:relative;display:block;height:112px;border-radius:12px;overflow:hidden;background:radial-gradient(130px 90px at 90% 0,var(--zb1),var(--zb2) 45%,transparent),var(--zg)}.tcp svg{position:absolute;right:6px;top:8px;height:84px;width:auto;--lf:#fff;--ls:#fff}.tcc{position:absolute;left:10px;right:10px;bottom:10px;height:30px;border-radius:9px;background:var(--zk);display:block}.tcc::before{content:"";position:absolute;left:9px;top:12px;width:44%;height:6px;border-radius:3px;background:var(--zg)}.tcc i{position:absolute;right:6px;top:5px;width:20px;height:20px;border-radius:50%;background:var(--za)}
.tcb{display:flex;gap:4px;height:14px;margin:8px 5px 0 0}.tcb i{border-radius:7px;background:var(--zg);flex:60;box-shadow:inset 0 0 0 1px rgb(128 128 128/.35)}.tcb i:nth-child(2){flex:30;background:var(--zk)}.tcb i:nth-child(3){flex:10;background:var(--za)}
#list .tcs [aria-pressed=true]{outline:3px solid var(--za);outline-offset:3px}.tcs h3{color:var(--ink)}
.tcm{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin-top:14px;max-width:560px}.tcm label{display:grid;gap:8px;padding:10px;border-radius:18px;background:var(--zk);color:var(--zg);cursor:pointer}.tcm b{display:block}.tcm span{font-size:14px}.tcm input{width:100%;height:56px;padding:0;border:0;background:none;cursor:pointer}.tcm input::-webkit-color-swatch-wrapper{padding:0}.tcm input::-webkit-color-swatch{border-radius:11px;border:1px solid rgb(128 128 128/.4)}.tcm input::-moz-color-swatch{border-radius:11px;border:1px solid rgb(128 128 128/.4)}
"""
h=h[:i]+c+J
# script
r("['Atelier','#f1f4f8','#8a9bb3'","['Atelier','var(--zm)','var(--zn)'")
r("c(this.last.from,'#3f86ff',.42)+c(this.last.to,'#3f86ff',.62)","c(this.last.from,'var(--za)',.42)+c(this.last.to,'var(--za)',.62)")
r("c(sn(s),'#1f6bff',.45)","c(sn(s),'var(--za)',.45)");r("${col||'#1f6bff'}","${col||'var(--za)'}",2);r("${['#1f6bff','var(--wf)'","${['var(--za)','var(--wf)'")
r('fill="#1f6bff"/></g>`','fill="var(--zd)"/></g>`');r("${g('#7db0ff','1'","${g('var(--zl)','1'")
r('--lf:#fff;--ls:#1b1e27','--lf:var(--zi);--ls:var(--za)')
r('''fill="${col||'var(--za)'}" opacity=".88"''','''fill="${col||'var(--za)'}" stroke="rgb(0 0 0/.55)" stroke-width=".028" stroke-linejoin="round" opacity=".92"''')
a=h.index('const PS=[[');b=h.index('\n',a);h=h[:b+1]+js+h[b+1:]
r("if(h=='sets')return pageS();","if(h=='sets')return pageS();if(h=='couleurs')return pageTh();")
r("['sets','Mes sets',`${l} sur ${SETS.length} débloqués`],","['couleurs','Mes couleurs',okT(P.th)?'Sur mesure':(THS.find(x=>x[0]==P.th)||THS[0])[1]],['sets','Mes sets',`${l} sur ${SETS.length} débloqués`],")
r("['mon-bot',P.bot?'Mon bot':'Créer mon bot','','Q']]","['couleurs','Mes couleurs','','P'],['mon-bot',P.bot?'Mon bot':'Créer mon bot','','Q']]")
r("['sets','Mes sets'],['importer','Mes vraies parties'],['potes','Entre potes']]","['couleurs','Mes couleurs'],['sets','Mes sets'],['importer','Mes vraies parties'],['potes','Entre potes']]")
r("'game','ps','imp','day','bc']","'game','ps','imp','day','bc','th']");r("wear(P.set)}\nlet pTm","wear(P.set);setTh()}\nlet pTm")
i=h.index('claude:search" content="');j=h.index('">',i);h=h[:i]+h[i:j].replace('Fond noir, cartes gris glacé, boutons bleus et grand échiquier éclairé en bleu ;','Six thèmes de couleurs et un mode sur mesure ; au départ fond noir, cartes gris glacé et boutons bleus ;')+h[j:]
open('studio/app.html','w').write(h)
