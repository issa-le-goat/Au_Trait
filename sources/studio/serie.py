"""La serie de jours : une tour qui monte d'un etage par jour joue, avec des jours de repos."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function pageU(){",open('studio/serie-regles.js').read()+open('studio/serie.js').read()+"function pageU(){")
r("if(h=='rappels')return pageRap();","if(h=='rappels')return pageRap();if(h=='serie')return pageS1();")
r("['rappels','Mes rappels',rapPhr()],","['serie','Ma série',(n=>n?serS(n):'Un étage par jour joué')(P.ser?serE().n:0)],['rappels','Mes rappels',rapPhr()],")
# un jour compte des qu'une vraie activite est notee
r("function journal(nom,donnees={}){try{","function journal(nom,donnees={}){setTimeout(()=>{try{serNote(nom)}catch(e){}},0);try{")
r("</span></button>`,'aM','home')","</span></button>${serPuce()}`,'aM','home')")
r("hMerge(R,N);","hMerge(R,N);serFusion(R);");r("un('rap',rapVal);","un('rap',rapVal);un('ser',serVal);")
i=h.rindex('</style>\n<svg width')
h=h[:i]+""".home .lvb{margin-bottom:0}.home .lvb+h1{margin-top:auto}.srb{display:inline-flex;align-items:center;gap:8px;min-height:44px;margin:0 0 auto -10px;padding:0 14px 0 10px;border-radius:14px;color:var(--zx);font-weight:700;font-size:15px}.srb svg{width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:2;stroke-linejoin:round}.srb.ok svg{fill:var(--zw);stroke:var(--zwi)}.cl .srb.ok svg{stroke:var(--zx)}
.srt{display:block;overflow:visible}.srt rect,.srt .cre path,.srt .soc{fill:var(--z5);stroke:var(--zx);stroke-width:2.500;stroke-linejoin:round}.srt path{fill:none;stroke:var(--zx);stroke-width:1.500;opacity:1}.srt g path{stroke-opacity:.5}.srt .cre path{stroke-opacity:1}.srt .neuf rect{fill:var(--zw)}.srt .neuf path{stroke:var(--zwi)}
.srh{display:grid;grid-template-columns:minmax(0,150px) minmax(0,1fr);gap:18px;align-items:end;max-width:460px}.srh .srt{width:100%;max-height:270px}.srh p{font-size:16px;margin-top:4px}.srh .srn{font-size:20px;font-weight:700;margin:0 0 6px}.srn b{display:block;font:800 64px/.95 Gabarito,Figtree,sans-serif;font-variant-numeric:tabular-nums}.sr4 .av{opacity:.45}.sr4 li{aspect-ratio:auto;height:40px;width:40px;justify-self:center}.srl{margin:0;padding-left:20px;display:grid;gap:8px;line-height:1.45}
#srp{position:fixed;z-index:32;left:50%;top:calc(var(--sat,env(safe-area-inset-top,0px)) + 8px);transform:translateX(-50%);display:flex;align-items:center;gap:12px;min-height:64px;padding:8px 18px 8px 12px;border-radius:18px;background:var(--z1);color:var(--zx);text-align:left;white-space:nowrap;box-shadow:0 14px 30px -10px rgb(0 0 0/.6),0 0 0 1px rgb(var(--zxr)/.15)}#srp .srt{width:44px;height:56px}#srp b{display:block;font:800 19px/1.15 Gabarito,Figtree,sans-serif}#srp small{font-size:14px}
"""+h[i:]
open('studio/app.html','w').write(h)
