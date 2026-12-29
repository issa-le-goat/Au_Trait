"""Menu de gauche : installer l'appli, tant qu'elle ne l'est pas. La fenetre est dans site/installer.js, absente de la maquette."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r(":''}</button><div class=\"dl2\">${[['repertoire'",":''}</button>${window.auInstaller&&auInstaller.dispo()?'<button class=\"dwi\" id=\"dwi\"><svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"M12 3v12M7 10.500l5 5 5-5M4 20.500h16\"/></svg><span>Installer l\\'appli</span></button>':''}<div class=\"dl2\">${[['repertoire'")
r("D.querySelector('.dwx').onclick=()=>drawer(0)","D.querySelector('.dwx').onclick=()=>drawer(0);if($('#dwi'))$('#dwi').onclick=()=>{drawer(0);auInstaller.ouvre()}")
i=h.rindex('</style>\n<svg width');h=h[:i]+"""#dw .dwi{gap:12px;padding:0 10px;margin-top:4px}#dw .dwi svg{width:36px;height:36px;padding:7px;flex:none;border-radius:calc(11px*var(--sq,1));background:var(--za);fill:none;stroke:var(--zi);stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}
"""+h[i:]
open('studio/app.html','w').write(h)
