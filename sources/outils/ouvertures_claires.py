"""Commentaires des ouvertures : des phrases completes, avec la piece qui joue, sans mots de metier.
python3 outils/ouvertures_claires.py [--essai] [--voir]   (se relance sans risque)"""
import re,sys,chess
N={1:'pion',2:'cavalier',3:'fou',4:'tour',5:'dame',6:'roi'}
FIXE={
"Même logique pour les noirs.":"Les noirs font pareil : leur roi se met à l'abri.",
"Le fou noir va servir de cible.":"Les noirs font la même chose. Leur fou en c5 va bientôt être attaqué.",
"Prend le centre.":"{S} prend place au centre.","Centre complet.":"Les blancs ont maintenant deux pions au centre.","Le grand centre.":"On a maintenant trois pions au centre.",
"Un centre énorme.":"Les blancs occupent tout le centre avec leurs pions.","Un centre à trois pions.":"Les blancs ont maintenant trois pions au centre.","Un centre géant : quatre pions côte à côte.":"Les blancs ont quatre pions côte à côte au centre. C'est beaucoup, mais il faudra tous les protéger.",
"Un troisième regard sur d4.":"{S} attaque d4 aussi : trois pièces visent maintenant cette case.","Troisième regard vers d4, et ...e5 se prépare.":"{S} vise d4 aussi, et ton pion pourra bientôt aller en e5.",
"Forcé.":"Il n'y a pas d'autre bon coup.","La Caro-Kann.":"Cette réponse s'appelle la Caro-Kann : les noirs se préparent à avancer en d5.","Ta Caro-Kann.":"C'est ta défense, la Caro-Kann : tu te prépares à avancer en d5.","L'espagnole.":"Ce coup donne son nom à l'ouverture espagnole : le fou attaque le cavalier qui protège e5.",
"La sicilienne.":"Cette réponse s'appelle la sicilienne : les noirs attaquent d4 avec un pion du côté.","La Najdorf.":"Ce petit coup s'appelle la Najdorf : il empêche nos pièces de venir en b5.","L'attaque anglaise.":"Le fou sort. Avec la dame et le grand roque, ce plan s'appelle l'attaque anglaise.","Début de l'attaque anglaise.":"Le fou sort. Avec la dame et le grand roque, ce plan s'appelle l'attaque anglaise.",
"Le Dragon.":"Les noirs vont placer leur fou en g7. Cette défense s'appelle le Dragon.","La française.":"Cette réponse s'appelle la française : les noirs se préparent à avancer en d5.","La scandinave.":"Cette réponse s'appelle la scandinave : les noirs attaquent e4 tout de suite.",
"Le contre-gambit Albin.":"Ce coup s'appelle le contre-gambit Albin : tu laisses un pion pour occuper le centre.","Le gambit écossais.":"Ce coup s'appelle le gambit écossais : ils laissent un pion pour sortir leurs pièces plus vite.",
"Le coup Najdorf : interdit b5 aux pièces blanches et prépare ...b5.":"Ce petit coup s'appelle la Najdorf : il empêche les pièces blanches de venir en b5, et ton pion pourra y aller.",
"Le pion prend le centre, contrôle d5 et f5, et ouvre la route au fou f1 et à la dame.":"Le pion prend sa place au centre. Il surveille d5 et f5, et il ouvre le passage au fou f1 et à la dame.",
"On développe en attaquant le pion e5 : un coup utile qui force une réponse.":"Le cavalier sort et attaque le pion e5 : les noirs doivent le protéger.",
"Le fou se retire avant d'être attaqué par ...Ca5 ou ...b5, tout en restant sur sa diagonale.":"Le fou recule avant d'être attaqué, mais il reste sur la même diagonale : il vise toujours f7.",
"Le fou garde sa diagonale et ne craint plus d4 avec gain de temps.":"Le fou recule aussi, sur la même diagonale : un pion en d4 ne l'attaquera plus.",
"Empêche ...Fg4, qui clouerait le cavalier f3.":"Ton pion empêche le fou noir de venir en g4, où il gênerait ton cavalier f3.",
"Les noirs empêchent Fg5 pour la même raison.":"Les noirs font pareil : ils empêchent ton fou de venir en g5.",
"Le gambit : on donne un pion pour attirer le fou et gagner un temps.":"On laisse prendre un pion exprès, pour attirer leur fou et l'attaquer ensuite. Ça s'appelle un gambit.",
"Les noirs acceptent. C'est la réponse critique.":"Les noirs prennent le pion. C'est leur meilleure réponse.",
"On chasse le fou avec gain de temps, et d4 devient possible.":"Le pion attaque leur fou : il doit bouger, et on pourra ensuite avancer en d4.",
"Le fou garde le contact avec c3 et cloue presque ce pion.":"Le fou recule, mais il vise toujours le pion c3.",
"Le centre idéal, e4 et d4 côte à côte.":"On a deux pions côte à côte au centre, en e4 et d4 : c'est la meilleure place.",
"La seule bonne parade : couper la diagonale du fou.":"La seule bonne défense : ce pion se met sur la route du fou.",
"Un troisième attaquant sur d5, qui est cloué sur le roi.":"Le cavalier attaque d5 à son tour. Le cavalier noir en d5 ne peut pas bouger, sinon son roi serait en échec.",
"Contre-attaque sur e4.":"{S} ne défend pas : il attaque ton pion e4 à son tour.","Contre-attaque immédiate sur e4.":"{S} attaque le pion e4 tout de suite.",
"Les noirs gagnent encore un temps : c'est leur compensation.":"Leur pion attaque le cavalier : on doit encore bouger. Pour leur pion perdu, les noirs gagnent des coups.",
"Demande au fou ce qu'il veut faire.":"Leur pion attaque le fou : il doit prendre le cavalier, ou reculer.","Demande au fou de choisir.":"{S} attaque le fou : il doit prendre ou reculer.",
"Le roi d'abord. e4 est un appât.":"Le roi se met à l'abri d'abord. Si les noirs prennent e4, on ouvrira la colonne e contre leur roi.",
"On développe tranquillement. Les pions c doublés des noirs sont un défaut durable.":"Le cavalier sort. Les noirs ont deux pions l'un derrière l'autre sur la colonne c : ils seront difficiles à défendre.",
"On double les pions noirs.":"Le fou prend le cavalier : les noirs auront deux pions l'un derrière l'autre sur la colonne c.",
"On ouvre le centre pour créer la majorité à l'aile roi.":"On échange un pion au centre. Du côté du roi, on aura ensuite quatre pions contre trois.",
"Le cavalier se centralise.":"Le cavalier va au centre, où il surveille beaucoup de cases.",
"La tour prend la colonne ouverte. Finale avec 4 pions contre 3 à l'aile roi.":"La tour se place sur une colonne sans pion. Il reste peu de pièces, et on a quatre pions contre trois du côté du roi.",
"Presque forcé : garder e5 coûterait trop de concessions.":"Les noirs prennent : défendre e5 leur coûterait trop.",
"Une bonne case au centre. Pour te chasser, les blancs devraient rejouer leur pion c, et perdre du temps.":"Ton cavalier est bien placé au centre. Pour le chasser, les blancs devraient encore jouer un pion.",
"Pression sur d5 et e4.":"{S} attaque d5 et surveille e4.","Développement simple, le plan de Short.":"Le cavalier sort simplement. C'est un plan connu contre cette défense.","Développement.":"On sort une pièce de plus.",
"Un repli sûr. Le fou pourra protéger le roi.":"Le fou recule sur une case sûre. Il pourra protéger le roi.","La meilleure case pour lui.":"Le cavalier va sur sa meilleure case.","La meilleure case.":"{S} va sur sa meilleure case.",
"On garde la pression. Prendre c6 puis e5 ne gagne rien à cause de ...Dd4.":"Le fou recule et vise toujours le cavalier c6. Prendre ce cavalier puis le pion e5 ne gagnerait rien : la dame noire reprendrait le pion en passant par d4.",
"Manœuvre de libération : les noirs proposent des échanges.":"Les noirs proposent des échanges, pour avoir plus de place.","La réponse principale.":"C'est la réponse la plus jouée.","La Caro-Kann":"",
"Le bon réflexe : frapper le centre avant d'être écrasé.":"La bonne réaction : les noirs attaquent le centre tout de suite.","L'erreur classique. Le bon coup est ...Ca5.":"L'erreur la plus fréquente. Le bon coup était le cavalier en a5.",
"Le voilà ! Le fou d2 attaque la dame.":"Voilà le saut du cavalier ! Il laisse passer le fou d2, qui attaque la dame.","La pointe : tu laisses ton fou en prise.":"L'idée surprenante : tu laisses prendre ton fou, et ton pion avance.",
"Tu promeus en cavalier, avec échec ! Une dame serait prise sans gain.":"Ton pion arrive au bout et devient un cavalier, avec échec ! Une dame se ferait prendre tout de suite.",
"L'enfilade : le roi doit bouger et la dame d1 tombe.":"Ton fou donne échec au roi. Il doit partir, et tu prends la dame d1 qui était derrière.",
"L'échec intermédiaire, avant de reprendre.":"Avant de reprendre la pièce, on donne d'abord échec.","Cavalier central.":"Notre cavalier reprend et se place au centre.","Encore un échange.":"Un échange de plus : chacun donne une pièce de même valeur.",
"Tu défends.":"{S} protège ton pion e5.","Ils échangent.":"Ils prennent : chacun donne une pièce de même valeur.","Tu prends au bon moment.":"Tu prends ce pion maintenant : leur fou devra reprendre et perdre un coup.",
"Leur avant-poste.":"Leur cavalier s'installe en e5, où aucun pion ne peut le chasser.","Roques opposés : chacun attaque de son côté.":"Les deux rois ne sont pas du même côté : chacun va avancer ses pions vers le roi de l'autre.","Roques opposés : l'attaque peut partir.":"Les deux rois ne sont pas du même côté : tes pions peuvent avancer vers leur roi.",
"Seule case.":"Le roi n'a pas d'autre case.","Ils ferment.":"Leur pion avance et protège d5.","On laisse la tension.":"On ne prend rien pour l'instant : le roi se met à l'abri.","Sa case habituelle.":"La dame recule là où elle est en sécurité.","Une case moderne.":"La dame recule en d6, où elle surveille le centre.",
"Ici tu peux transposer : ...Cf6 attaque e4.":"Ton cavalier sort et attaque e4.","Le jeu lent":"","Roi en sécurité avant la bataille.":"Leur roi se met à l'abri avant que le combat commence.","L'est-indienne arrive.":"Les noirs vont placer leur fou en g7. Cette défense s'appelle l'est-indienne.",
"Le mur : le fou g7 n'a plus de cible.":"Ce pion ferme la route du fou g7.","Développe sans craindre le clouage.":"Le cavalier sort. Peu importe si ton fou le gêne en b4.","On défend e4 sans craindre ...Fb4.":"Le cavalier sort et défend e4. Le fou noir peut venir le gêner en b4, ce n'est pas grave.",
"Le coup de Tartakover : ton fou sortira par b7 ou e6.":"Ce pion fait de la place à ton fou : il sortira en b7 ou en e6.","La rupture : on ouvre le centre avant qu'ils soient prêts.":"On avance un pion pour ouvrir le centre avant qu'ils soient prêts.",
"Complète la pyramide.":"Tes pions se protègent l'un l'autre : c3 et e3 soutiennent d4.","Tu complètes ta structure.":"Tes pions se protègent l'un l'autre.","Tu dissous le centre blanc.":"Tu échanges un pion : les blancs ont moins de pions au centre.",
"Naturel, mais dangereux.":"Les noirs sortent leur fou. Ça paraît normal, mais c'est dangereux ici.","Position égale et facile à jouer.":"La position est égale et facile à jouer.","Et tu le chasses encore.":"Ton pion attaque le cavalier : il doit encore bouger.","On le chasse à nouveau.":"Le pion attaque le cavalier : il doit encore bouger.",
"Le gambit Alien. Le roi doit sortir.":"Tu laisses prendre ton cavalier exprès : le roi noir va devoir sortir. Ça s'appelle le gambit Alien.",
"Prépare le roque et la contre-attaque ...d5.":"Le cavalier sort. Les noirs se préparent à roquer, puis à avancer en d5.",
}
def clair(t,b,m,moi):
    """b : avant le coup, moi : est-ce le camp qu'on apprend"""
    p=N[b.piece_type_at(m.from_square)];f=p in('tour','dame');S=('Ta ' if f else 'Ton ') if moi else 'Leur ';S+=p;F='e' if f else ''
    if t in FIXE and FIXE[t]:return FIXE[t].replace('{S}',S)
    o=t
    t=re.sub(r"(?<![\w.])\.\.\.(?=[A-Za-z])",'',t)
    t=re.sub(r"^Développe et ",f"{S} sort et ",t);t=re.sub(r"^Développe avant ",f"{S} sort avant ",t);t=re.sub(r"^Développe en ",f"{S} sort en ",t);t=re.sub(r"^Développe,",f"{S} sort,",t);t=re.sub(r"^Développe ",f"{S} sort ",t)
    t=re.sub(r"^Un (attaquant|défenseur) de plus (sur|pour) (.+?)(, puisque.*|, après.*| : .*)?\.$",lambda z:f"{S} {'attaque' if z[1]=='attaquant' else 'protège'} aussi {z[3]}{z[4] or ''}.",t)
    t=re.sub(r"^Un deuxième attaquant sur (\w\d), après le pion c5\.",lambda z:f"{S} attaque aussi {z[1]}, avec le pion c5.",t)
    t=re.sub(r"^(Pression|Une attaque de plus) sur ",f"{S} attaque ",t);t=re.sub(r"^Ajoute de la pression sur ",f"{S} attaque aussi ",t)
    t=re.sub(r"^Roi à l'abri",('Ton' if moi else 'Leur')+" roi est à l'abri",t)
    t=re.sub(r"^Prépare le fou en (\w\d)",f"{S} fait une place au fou en \\1",t);t=re.sub(r"^(Il|Tu|On|Ils) prépare(s|nt)? le fou en (\w\d)",lambda z:f"{z[1]} fai{'s' if z[1]=='Tu' else 't' if z[1]!='Ils' else ''}{'font' if z[1]=='Ils' else ''}".replace('faifont','font')+f" une place au fou en {z[3]}",t)
    t=re.sub(r"^(Attaque|Protège|Prépare|Empêche|Donne|Soutient|Défend|Chasse|Contrôle|Vise|Ouvre|Libère|Cloue|Supprime|Consolide|Renforce|Bloque|Prend|Reprend|Gagne|Pare|Menace|Regarde|Propose)\b",lambda z:f"{S} {z[1].lower()}",t)
    R=[(r"\bcontrôle(?=\b)",'surveille'),(r"\bcontrôles\b",'surveilles'),(r"\bcontrôlent\b",'surveillent'),(r"\bcontrôler\b",'surveiller'),
    (r"([Tt]u) (te )?développes",r"\1 sors tes pièces"),(r"[Oo]n développe\b",'On sort une pièce'),(r"en développant une pièce",'en sortant une pièce'),(r"en (te |se )?développant",'en sortant'),(r"à se développer",'à sortir leurs pièces'),(r"tu t'es développé",'tu as sorti tes pièces'),
    (r"[Pp]are(s?) l'échec",r"bloque\1 l'échec"),(r"\bs'interposent\b",'mettent une pièce devant leur roi'),(r"doit s'interposer","doit se mettre devant le roi"),
    (r"\bclouent\b",'immobilisent'),(r"[Tt]u cloues le cavalier",'Tu gênes le cavalier'),(r"supprime(s?) le clouage",r"chasse\1 la pièce qui gênait le cavalier"),
    (r"avec gain d'espace",'et prend de la place'),(r"avec gain de temps",': il doit bouger, et tu gagnes un coup' if moi else ': il doit bouger, et ils gagnent un coup'),(r"gagne de l'espace",'prend de la place'),(r"gagnes de l'espace",'prends de la place'),(r"gagnent de l'espace",'prennent de la place'),(r"gagner de l'espace",'prendre de la place'),
    (r"[Ii]ls gagnent un temps","Leur pion attaque ton fou : tu dois bouger, et ils gagnent un coup"),(r"un temps de plus pour toi",'un coup de gagné pour toi'),(r"avec un temps d'avance","avec un coup d'avance"),(r"avec plusieurs temps d'avance","avec plusieurs coups d'avance"),(r"doit perdre un temps",'doit perdre un coup'),
    (r"[Ll]a paire de fous",'les deux fous'),(r"\bmatériel récupéré\b",'pièces récupérées'),(r"compensation",'avantage en échange'),(r"une future case forte|la future case forte",'une bonne case pour tes pièces'),
    (r"garder l'initiative","continuer à attaquer"),(r"consolident","protègent mieux"),(r"consolide(s?)\b",r"protège\1 mieux")]
    for a,z in R:t=re.sub(a,z,t)
    t=re.sub(r"[Ll]a poussée (\w\d)\b",r"l'avancée du pion en \1",t);t=re.sub(r"\b(prépare[sr]?|préparent) ([a-h][1-8])\b(?! et \w\d)",r"\1 la venue d'un pion en \2",t);t=re.sub(r"\b(empêche[snr]?t?) ([a-h][1-8])\b",r"\1 un pion d'aller en \2",t)
    t=re.sub(r"^([a-h][1-8]) (est|sera|était)",r"Le pion \1 \2",t)
    return t[:1].upper()+t[1:]
if __name__=='__main__':
    n=0;L=[]
    for F in('data.js','data2.js'):
        s=open(F).read();q=0;out=''
        for o in re.finditer(r"\{id:'([\w-]+)',(?:vs:'[\w-]+',)?name:(?:'(?:[^'\\]|\\.)*'|\"[^\"]*\"),side:'(\w)'(?:(?!\{id:').)*",s,re.S):
            blk=o[0];side=chess.WHITE if o[2]=='w' else chess.BLACK
            if 'trunk:' not in blk:continue
            def fait(txt,b):
                R=[]
                for l in txt.split('\n'):
                    i=l.find(' ')
                    if i<0:b.push_san(l);R.append(l);continue
                    san,c=l[:i],l[i+1:];m=b.parse_san(san);z=clair(c,b,m,b.turn==side)
                    if z!=c:L.append((san,c,z))
                    R.append(san+' '+z);b.push(m)
                return'\n'.join(R),b
            t=re.search(r"trunk:`([^`]*)`",blk);T,b0=fait(t[1],chess.Board());new=blk[:t.start(1)]+T+blk[t.end(1):]
            new=re.sub(r"line:`([^`]*)`",lambda z:'line:`'+fait(z[1],b0.copy())[0]+'`',new)
            out+=s[q:o.start()]+new;q=o.end();n+=1
        out+=s[q:]
        if '--essai' not in sys.argv:open(F,'w').write(out)
    print(n,'ouvertures,',len(L),'commentaires repris')
    if '--voir' in sys.argv:
        V=set()
        for x in L:
            if x[1] not in V:V.add(x[1]);print(x[0],'|',x[1],'=>',x[2])
