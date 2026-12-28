"""Un seul test pour savoir si le joueur debute : il a choisi « Je debute » ou n'a rien choisi, et il n'a pas depasse 1000 en problemes."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function rate(p,ok,plafond){","/* « debutant » : le seul test, partout */\nfunction debutant(){return(P.lvl==null||P.lvl===0)&&EL()<=1000}\nfunction rate(p,ok,plafond){")
# « Changer mon niveau » ouvre le choix sans effacer le niveau actuel : partir sans choisir ne change rien
r("function coachCard(){if(P.lvl==null)return","function coachCard(){if(P.lvl==null||A.chl)return")
r("if(b){P.lvl=+b.dataset.lvl;","if(b){A.chl=0;P.lvl=+b.dataset.lvl;")
r("else if(e.target.id=='chg')P.lvl=null;else","else if(e.target.id=='chg'){A.chl=1;k.innerHTML=coachCard();A.chl=0;k.querySelector('[data-lvl]').focus({preventScroll:true});return}else")
open('studio/app.html','w').write(h)
