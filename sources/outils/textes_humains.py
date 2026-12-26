"""Explications des problemes, dites comme a l'oral : sans bilan comptable ni conseils recopies partout.
python3 outils/textes_humains.py   (se relance sans risque : un texte deja repris ne change plus)"""
import json,re
P=[
(r"Bilan : tu as pris ([^.]+?) sans rien donner, soit [\d,]+ points? de gain en comptant la promotion\.",r"Tu gagnes \1 au passage, et ton pion est promu."),
(r"Bilan : tu as pris ([^.]+?) et donné ([^.]+?), soit [\d,]+ points? de gain en comptant la promotion\.",r"Tu gagnes \1 contre \2, et ton pion est promu."),
(r"Bilan : tu as donné ([^.]+?), soit [\d,]+ points? de gain en comptant la promotion\.",r"Tu donnes \1, et ton pion est promu."),
(r"Bilan : [\d,]+ points? de gain en comptant la promotion\.",r"Tout le gain vient de la promotion."),
(r"Bilan : tu as pris ([^.]+?) sans rien donner, soit [\d,]+ points? de gain\.",r"Tu gagnes \1 sans rien rendre."),
(r"Bilan : tu as pris ([^.]+?) et donné ([^.]+?), soit [\d,]+ points? de gain\.",r"Tu gagnes \1 contre \2."),
(r"À la fin, tu as gagné 1 point\.",r"Tu finis avec 1 point de plus."),(r"À la fin, tu as gagné (\d+) points\.",r"Tu finis avec \1 points de plus."),
(r"À la fin, l'avantage est décisif\.",r"Après ça, la partie est gagnée."),
(r"Une seule pièce attaque (le roi en \w\d|la dame en \w\d|la tour en \w\d|le \w+ en \w\d|la \w+ en \w\d) et ",r"Ta pièce attaque à la fois \1 et "),
(r"Le roi en (\w\d) est gêné par (\w+) de ses propres pièces, et tu contrôles les autres cases\.",r"En \1, le roi a \2 de ses pièces dans les pattes, et tu tiens le reste."),
(r"Le roi en (\w\d) a une case bouchée par sa propre pièce, et tu contrôles les autres\.",r"En \1, le roi est bloqué par sa propre pièce, et tu tiens les autres cases."),
(r"Le roi en (\w\d) n'a aucune case : tu contrôles toutes celles qui l'entourent\.",r"En \1, le roi n'a plus une seule case."),
(r"(Les blancs|Les noirs) ne peuvent pas tout sauver en un coup\.",r"\1 ne peuvent pas tout sauver."),
(r"Quand la pièce part, (.+?) attaque soudain ",r"La pièce s'en va, et \1 attaque "),
(r"En partant, la pièce ouvre la ligne : (.+?) attaque ",r"La pièce s'en va, et derrière, \1 attaque "),
(r"Ton pion se transforme en (\w+) en (\w\d) et rien ne peut plus l'arrêter\.",r"Ton pion devient \1 en \2, et rien ne l'arrête."),
(r"(?:et )?leurs (\d+) coups légaux abîment tous la position\.",r"et chacun de leurs \1 coups leur fait du mal."),
(r"S'ils pouvaient passer leur tour, ils tiendraient\.",r"S'ils pouvaient passer leur tour, tout irait bien."),
(r"Il se transforme en (\w\d)\.",r"Il est promu en \1."),
(r"(Une? \w+) en cadeau en (\w\d), et c'est pourtant le meilleur coup, loin devant les autres\.",r"\1 donnée en \2 : ça paraît fou, et rien d'autre ne marche aussi bien."),
(r"Ici, le raisonnement tient (?:en )?(\w+) coups\.",r"Il faut voir \1 coups à l'avance."),
]
S={
"En début de partie, après chaque coup adverse, vérifie ton roi, f2 ou f7, puis les pièces sans défense.":"",
"En début de partie, après chaque coup adverse, vérifie ton roi, f7 ou f2, puis les pièces sans défense.":"",
"Commence par les échecs : chacun réduit les réponses et rend le calcul plus simple.":"Commence par les échecs, il y a moins de réponses à calculer.",
"Regarde quelles cases restent au roi, puis cherche l'échec qui les couvre toutes.":"Compte les cases qui restent au roi.",
"En finale, pose-toi la question : « et si c'était à lui de jouer ? »":"En finale, demande-toi ce qui se passe si c'est à lui de jouer.",
"Pour trouver ce genre de coup, regarde les échecs et les menaces sans compter les points tout de suite.":"Pour en trouver un, oublie les points deux secondes et regarde les échecs.",
"Le mat vient souvent d'un sacrifice : la valeur de la pièce ne compte plus si le roi n'a pas de fuite.":"Si le roi ne peut plus fuir, tu peux donner n'importe quelle pièce.",
"La pièce de devant doit s'écarter, celle de derrière tombe.":"Celle de devant s'écarte, tu prends celle de derrière.",
"Compte toujours les coups qui restent au pion, et ceux du roi adverse pour le rattraper.":"Compte les coups de ton pion, puis ceux du roi d'en face.",
"Pour trouver une fourchette, repère d'abord les pièces adverses non protégées et le roi, puis cherche la case qui les relie.":"Repère le roi et les pièces sans défense, puis cherche la case qui touche les deux.",
"Avant de jouer une fourchette, vérifie toujours que ta pièce ne peut pas être prise sur sa case d'arrivée.":"Vérifie quand même que ta pièce ne se fait pas prendre à l'arrivée.",
"L'idéal est une fourchette avec échec : l'adversaire doit répondre à l'échec et la seconde pièce tombe.":"Avec échec, c'est encore mieux : il doit bouger le roi, et tu prends l'autre.",
"Quand ta dame, ton fou ou ta tour est caché derrière une de tes pièces, regarde où cette pièce peut aller en faisant une menace : tu joues deux coups en un.":"Quand ta tour, ton fou ou ta dame attend derrière une de tes pièces, cherche où cette pièce peut aller en menaçant quelque chose.",
"Contre un échec à la découverte, la pièce qui bouge peut prendre presque n'importe quoi : l'adversaire doit d'abord s'occuper de son roi.":"Pendant qu'il s'occupe de son roi, la pièce qui a bougé prend ce qu'elle veut.",
"Après chaque coup adverse, pose-toi deux questions : qu'est-ce qui n'est plus protégé, et quelle pièce n'a plus de case ?":"Après chaque coup d'en face, regarde ce qui n'est plus protégé.",
"Regarde dans l'ordre les échecs, les prises, puis les menaces : le gain se trouve presque toujours là.":"Les échecs d'abord, les prises ensuite. C'est souvent là.",
"Avant de promouvoir, regarde toujours si le roi adverse garde une case.":"Avant de promouvoir, regarde si le roi d'en face peut encore bouger.",
"Cherche les pièces importantes alignées sur une rangée, une colonne ou une diagonale : celle de devant doit partir, celle de derrière tombe.":"Cherche deux grosses pièces sur la même ligne.",
"L'enfilade marche surtout en finale, quand le roi se promène loin de ses pièces.":"Ça arrive surtout en finale, quand le roi se promène.",
"Le dernier coup adverse laissait une pièce mal défendue.":"Son dernier coup laissait une pièce mal défendue.",
"Ne cherche pas tout d'un coup : trouve le but, puis calcule par tranches de trois coups.":"Trouve d'abord le but, puis avance trois coups par trois coups.",
"Un petit avantage suffit : une pièce ou une qualité de plus se convertit en finale en échangeant les autres pièces.":"Ça suffit pour gagner : échange le reste et finis en finale.",
"Il y a peu d'échecs : il faut trouver un plan, pas seulement des coups forcés.":"Il y a peu d'échecs ici, il te faut un plan.",
"L'échange détourne une pièce de son travail de défense.":"L'échange éloigne une pièce qui défendait.",
"Regarde la position à la fin de la série de prises, pas après la première : c'est la dernière reprise qui décide.":"Calcule jusqu'à la dernière reprise.",
"Un échange gagne quand il supprime ou détourne un défenseur : demande-toi toujours ce que protégeait la pièce qui disparaît.":"Avant d'échanger, regarde ce que la pièce prise protégeait.",
"Un pion en septième vaut presque une pièce : cherche d'abord à dévier celui qui garde la case de promotion.":"Pion en septième : fais partir celui qui garde la case d'arrivée.",
"Quand un pion est proche du but, compte les coups et regarde qui contrôle la case de promotion.":"Regarde qui garde la case d'arrivée, et compte les coups.",
"Donner une pièce pour l'ouvrir est souvent rentable.":"Tu peux donner une pièce pour l'ouvrir.",
"Le sacrifice attire une pièce sur une mauvaise case, où tu peux l'exploiter.":"Tu l'attires sur une mauvaise case.",
"Tu acceptes de donner une pièce parce que tu reprends davantage à la fin de la série.":"Tu donnes une pièce, tu en reprends plus à la fin.",
"Le coup juste pare la menace et garde le gain.":"Le bon coup pare la menace et garde l'avantage.",
"Au lieu de reprendre tout de suite, tu glisses un coup intermédiaire plus fort.":"Avant de reprendre, tu glisses un coup plus fort.",
"Une pièce adverse n'avait plus de case de fuite.":"Une de ses pièces n'avait plus où aller.",
"Le coup clé ne prend rien et ne donne pas échec, mais il crée une menace imparable.":"Ni prise ni échec : ton premier coup menace, et il ne peut rien y faire.",
"Quand les échecs ne mènent à rien, demande-toi : quel coup tranquille crée une menace qu'on ne peut plus parer ?":"Quand les échecs ne donnent rien, cherche un coup tranquille qui menace.",
"Quand tu vois un roi et une pièce adverse sur la même ligne, demande-toi si une de tes pièces peut s'y placer.":"Un roi et une pièce sur la même ligne ? Essaie d'y mettre une des tiennes.",
"Une pièce clouée est un faux défenseur : elle semble protéger des cases, mais elle ne peut pas y aller.":"Une pièce clouée a l'air de défendre, mais elle ne peut pas bouger.",
"Une pièce clouée devant son roi ne peut pas bouger : attaque-la une seconde fois, ou profite de ce qu'elle ne défend plus.":"Elle ne peut pas bouger : attaque-la une deuxième fois.",
"La première prise supprime un défenseur : ce qu'il gardait n'est plus protégé.":"Tu prends d'abord celui qui défendait.",
"Quand tout semble perdu, compte tes coups légaux : moins tu en as, plus le pat est proche.":"Quand tu perds, compte les coups qu'il te reste. Presque aucun ? Cherche le pat.",
"La défense la plus tenace.":"Il tient comme il peut.",
"Le pion avance et se rapproche de la promotion.":"Le pion avance.",
"Ton premier coup crée une menace imparable.":"Ton premier coup menace, et il ne peut rien y faire.",
}
def net(t):
    for a,b in S.items():t=t.replace(a,b)
    for a,b in P:t=re.sub(a,b,t)
    return re.sub(r"  +"," ",re.sub(r"\b(Un \w+) donnée en",r"\1 donné en",t)).strip()
if __name__=='__main__':
    def tour(o):
        if isinstance(o,str):return net(o) if ' ' in o else o
        if isinstance(o,list):return[tour(x) for x in o]
        if isinstance(o,dict):return{k:tour(v) for k,v in o.items()}
        return o
    for f in('../problemes.json','../problemes-2.json'):
        t=open(f).read();D=json.loads(t);compact='", "' not in t[:3000]
        json.dump(tour(D),open(f,'w'),ensure_ascii=False,**({'separators':(',',':')} if compact else {}))
