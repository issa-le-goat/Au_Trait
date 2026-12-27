"""Bugs : pages qui attendent les problemes, ecran de partie decale."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
# une page qui attend les problemes note son numero d'ecran (A.wt). Elle est relancee des qu'ils arrivent, quel que soit son nom.
# Avant, la relance se faisait sur la premiere lettre de l'adresse : « serie10 » etait oubliee
r("maj=()=>{const I=$('#intro');if(I&&I.dataset.o)return setTimeout(maj,300);if(/^#(p","maj=()=>{const I=$('#intro');if(I&&I.dataset.o)return setTimeout(maj,300);if(A.wt==T||/^#(p")
r("if(!failed)return list('problemes',top_('Série de 10'","if(!failed)return A.wt=T,list('problemes',top_('Série de 10'")
r("if(!ready)return x(failed?'Les problèmes ne se sont pas chargés. Vérifie ta connexion et rouvre la page.':'Je prépare tes pro","if(!ready)return A.wt=T,x(failed?'Les problèmes ne se sont pas chargés. Vérifie ta connexion et rouvre la page.':'Je prépare tes pro")
r("&&!ready&&!failed)return (list('problemes',top_('Problèmes','Chargement","&&!ready&&!failed)return (A.wt=T,list('problemes',top_('Problèmes','Chargement")
# .pt etait le nom des cartes de lecon ET de l'ecran de partie
r(".pt{display:block;margin-top:12px}",".pt:not(#play){display:block;margin-top:12px}")
for x in ('b','small','em'):r("\n.pt "+x+"{" if "\n.pt "+x+"{" in h else ".pt "+x+"{",("\n" if "\n.pt "+x+"{" in h else "")+".pt:not(#play) "+x+"{")
open('studio/app.html','w').write(h)
