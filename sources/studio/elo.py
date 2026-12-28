"""Elo de chaque bot : « vers X », mesure par outils/tournoi.js et outils/calibre.js, annonce comme une estimation."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
import re
m=re.search(r"LNM=\[\[.*?\]\]\.map\(.*?Elo estimé \$\{e\}`\)",h);assert m
h=h.replace(m.group(0),"LNM=[['Premier pas','moins de 100'],['Débutant','vers 100'],['Amateur','vers 650'],['Joueur du dimanche','vers 1100'],['Régulier','vers 1500'],['Solide','vers 1700'],['Fort','vers 1900'],['Très fort','vers 2000'],['Redoutable','vers 2300'],['Implacable','vers 2500'],['Presque imbattable','vers 2800'],['Force réelle inconnue','vers 3000'],['Imbattable','vers 3100']].map(([n,e])=>`${n}, ${e}`)",1)
r("Leur Elo est une estimation, pas un classement Chess.com. Sous 1700, les écarts viennent de parties jouées entre eux.","« Vers 1100 » est une estimation, pas un classement Chess.com. Sous 1700, elle vient de parties entre bots et de leurs coups comparés à ceux de vrais joueurs. Les deux plus faibles sont trop bas pour être mesurés précisément.")
r("Ceux-là jouent avec Stockfish.</p>","Ceux-là jouent avec Stockfish. Leur Elo est aussi une estimation.</p>")
r("Bot très fort, pour rire. Elo estimé 3000.","Bot très fort, pour rire. Vers 3000, une estimation.",h.count("Bot très fort, pour rire. Elo estimé 3000."))
open('studio/app.html','w').write(h)
