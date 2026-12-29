"""Explications des problemes, ecrites pour quelqu'un qui ne connait pas les mots des echecs.
python3 outils/textes_clairs.py [--voir N] [--essai]   (se relance sans risque : une phrase deja reprise ne change plus)
Chaque fait ajoute (cases du roi, ce qu'une piece attaque, qui est protege) est relu sur la position avec python-chess."""
import json,re,sys,random
import chess
N={1:('pion','m'),2:('cavalier','m'),3:('fou','m'),4:('tour','f'),5:('dame','f'),6:('roi','m')};V={1:1,2:3,3:3,4:5,5:9,6:99}
sq=chess.square_name
def et(L):return L[0] if len(L)<2 else ', '.join(L[:-1])+' et '+L[-1]
def up(t):return t[:1].upper()+t[1:]
def nom(b,s,me):
    p=b.piece_at(s);n,g=N[p.piece_type];return ({'m':'ton ','f':'ta '} if p.color==me else {'m':'son ','f':'sa '})[g]+n
def typ(t,moi):
    n,g=N[t];return ({'m':'ton ','f':'ta '} if moi else {'m':'son ','f':'sa '})[g]+n
def fem(t):return N[t][1]=='f'
def sorties(b,c,me):
    """b : position de mat ou d'echec, c : la couleur du roi attaque. Phrase sur les cases autour du roi"""
    k=b.king(c);pris=[];vues=[];ma=[]
    for s in chess.SquareSet(chess.BB_KING_ATTACKS[k]):
        p=b.piece_at(s)
        if p and p.color==c:pris.append(sq(s))
        elif p and s in b.checkers():ma.append(s)
        else:vues.append(sq(s))
    a='ses propres pièces' if c!=me else 'tes propres pièces';z='surveillées par les tiennes' if c!=me else 'surveillées par les siennes'
    un=lambda L,m,p:f"{et(L)} {'est '+m if len(L)<2 else 'sont '+p}"
    r=[]
    if pris:r.append(un(pris,'occupée par une de ses propres pièces' if c!=me else 'occupée par une de tes propres pièces','occupées par '+a))
    if vues:r.append(un(vues,z.replace('surveillées','surveillée'),z))
    t=', et '.join(r)
    for s in ma:
        d=[x for x in b.attackers(not c,s)]
        if d:t+=('. Il' if t else 'il')+f" ne peut pas prendre {nom(b,s,me)}, protégé{'e' if fem(b.piece_type_at(s)) else ''} par {nom(b,min(d,key=lambda x:V[b.piece_type_at(x)]),me)}"
    return t
def pas_prot(b,m):
    """b avant le coup m : la piece prise pouvait-elle etre reprise ?"""
    c=b.copy();c.push(m);return not any(x.to_square==m.to_square for x in c.legal_moves)
def cases(b,s,c):
    r=chess.square_rank(s);return 7-r if c else r
def nouv(b,a,m,me):
    """ce que la piece jouee attaque de nouveau, plus cher qu'elle ou sans protection"""
    t=a.piece_at(m.to_square);L=[]
    for s in a.attacks(m.to_square):
        p=a.piece_at(s)
        if p and p.color!=t.color and p.piece_type not in(6,) and (V[p.piece_type]>V[t.piece_type] or not a.attackers(p.color,s)) :L.append(s)
    return sorted(L,key=lambda s:-V[a.piece_at(s).piece_type])[:2]
INC={}
def etape(b,m,txt,me,suite):
    """b : avant, m : coup, suite : les coups qui viennent apres"""
    a=b.copy();a.push(m);moi=b.turn==me;t=b.piece_type_at(m.from_square);X=typ(t,moi);Y=typ(m.promotion or t,moi);to=sq(m.to_square);fr=sq(m.from_square)
    cap=None if not b.is_capture(m) else (1 if b.is_en_passant(m) else b.piece_type_at(m.to_square));O=[];R='Tu prends' if moi else 'Il prend'
    P=[p for p in re.split(r"(?<=[.!?])\s+",txt.strip()) if p]
    def fin(c):return '' if moi and not c else ''
    for p in P or ['']:
        q=None
        if p=='':q=f"{up(X)} va en {to}." if not cap else f"{R} {typ(cap,not moi)} en {to}."
        elif p.startswith('Échec et mat : le roi en'):q=f"Échec et mat ! {up(typ(a.piece_type_at(m.to_square),moi)) if m.to_square in a.checkers() else up(nom(a,list(a.checkers())[0],me))} attaque {'son' if moi else 'ton'} roi en {sq(a.king(a.turn))}, et il n'a plus d'issue : {sorties(a,a.turn,me)}."
        elif p=="Le roi s'écarte.":q=f"{up(X)} était en échec : il va en {to}." if b.is_check() else f"{up(X)} s'en va en {to}."
        elif re.match(r"Tu prends l[ea] (\w+)(?: qui n'était pas protégée?)?(, avec échec)?\.$",p):
            z=pas_prot(b,m);e='échec' in p
            q=f"Tu prends {typ(cap,False)} en {to}"+(', et il ne peut pas te reprendre' if z and not e else '')+'.'
            if e:q=f"Tu prends {typ(cap,False)} en {to}, et tu attaques son roi : c'est échec."
        elif re.match(r"(Ta pièce|Une seule pièce) attaque ",p):
            L=re.findall(r"(?:le|la) (\w+) en ([a-h][1-8])",p);q=f"{up(Y)} attaque {['','','deux','trois','quatre'][len(L)]} pièces à la fois : {et([typ({v[0]:k for k,v in N.items()}[n],not moi)+' en '+s for n,s in L])}."+(' Il ne peut pas tout sauver.' if moi else '')
        elif re.match(r"Les (blancs|noirs) parent l'échec en prenant ",p):q=f"Pour sortir de l'échec, il prend {typ(cap,True)} en {to}."
        elif p in("C'était le seul coup légal.","C'était son seul coup légal.","Il n'y a qu'une seule réponse légale."):q="Il n'avait pas d'autre coup possible." if not moi else "Il n'a qu'un seul coup possible."
        elif p=='Échec.':
            ck=list(a.checkers());q=f"{up(X)} attaque {'son' if moi else 'ton'} roi : c'est échec." if m.to_square in ck else f"En partant, {X} laisse passer l'attaque de {nom(a,ck[0],me)} sur {'son' if moi else 'ton'} roi : c'est échec."
        elif p in('Le roi se place sur la bonne case.',):
            A=[s for s in chess.SquareSet(chess.BB_KING_ATTACKS[m.to_square]) if a.piece_at(s) and a.piece_at(s).color!=b.turn and s not in chess.SquareSet(chess.BB_KING_ATTACKS[m.from_square])]
            D=[s for s in chess.SquareSet(chess.BB_KING_ATTACKS[m.to_square]) if a.piece_type_at(s)==1 and a.piece_at(s).color==b.turn and s not in chess.SquareSet(chess.BB_KING_ATTACKS[m.from_square]) and s!=m.from_square]
            z=a.copy();cib=None;ks=m.to_square
            for y in suite:
                if y.from_square==ks:
                    if z.is_capture(y):cib=y.to_square;break
                    ks=y.to_square
                z.push(y)
            oth=a.king(not b.turn);f=lambda s:(chess.square_file(s),chess.square_rank(s))
            opp=(f(oth)[0]==f(m.to_square)[0] and abs(f(oth)[1]-f(m.to_square)[1])==2) or (f(oth)[1]==f(m.to_square)[1] and abs(f(oth)[0]-f(m.to_square)[0])==2)
            if A:q=f"{up(X)} attaque {nom(a,A[0],me)} en {sq(A[0])}."
            elif D:q=f"{up(X)} protège {nom(a,D[0],me)} en {sq(D[0])}."
            elif cib is not None and a.piece_at(cib):q=f"{up(X)} s'approche de {nom(a,cib,me)} en {sq(cib)}, pour le prendre."if not fem(a.piece_type_at(cib)) else f"{up(X)} s'approche de {nom(a,cib,me)} en {sq(cib)}, pour la prendre."
            elif opp:q=f"{up(X)} se met juste en face de {'son' if moi else 'ton'} roi et lui barre le passage. Ça s'appelle l'opposition."
            else:q=f"{up(X)} va en {to}."+(" C'est le seul bon coup ici." if moi else '')
        elif re.match(r"Son pion passé avance\.",p):q='Son pion avance, et aucun de tes pions ne peut plus le bloquer.'
        elif re.match(r"Il est à (\d+) cases de la promotion\.",p):q=f"Encore {re.findall(r'[0-9]+',p)[0]} cases et il devient une dame."
        elif p=='Il est à une case de la promotion.' or p.startswith("Le pion n'est plus qu'à une case"):q=("Ton pion avance : encore" if moi else "Encore")+" une case et il devient une dame."
        elif re.match(r"Les (blancs|noirs) reprennent en",p):q=f"Il prend {typ(cap,True)} en {to}, à son tour." if cap else f"{up(X)} va en {to}."
        elif re.match(r"Les (blancs|noirs) prennent l[ea] ",p):q=f"Il prend {typ(cap,True)} en {to}."
        elif p=='Le pion avance.':
            c=cases(a,m.to_square,b.turn);q=f"{up(X)} avance en {to}"+(f" : encore {c} cases et il devient une dame." if 1<c<4 else ' : encore une case et il devient une dame.' if c==1 else '.')
        elif re.match(r"Les (blancs|noirs) n'ont que (\d+) réponses légales\.",p):q=f"Il n'a que {re.findall(r'[0-9]+',p)[0]} coups possibles."
        elif p.startswith("La pièce s'en va, et derrière, "):
            (n1,s1),(n2,s2)=re.findall(r"(?:le|la) (\w+) en ([a-h][1-8])",p);i={v[0]:k for k,v in N.items()}
            q=f"En partant, {X} dégage la ligne derrière lui : {typ(i[n1],moi)} en {s1} attaque maintenant {typ(i[n2],not moi)} en {s2}."
            if fem(t):q=q.replace('derrière lui','derrière elle')
        elif p.endswith("s'interpose."):q=f"Il met {X} en {to}, entre {'ta pièce'} et son roi, pour bloquer l'échec." if b.is_check() and not moi else f"Tu mets {X} en {to}, entre sa pièce et ton roi, pour bloquer l'échec."
        elif ' est attaqué' in p and 'derrière se trouve' in p:
            (n1,s1),(n2,s2)=re.findall(r"(?:[Ll]e|[Ll]a) (\w+) en ([a-h][1-8])",p);i={v[0]:k for k,v in N.items()}
            q=f"{up(Y)} attaque {typ(i[n1],not moi)} en {s1}. Derrière, sur la même ligne, il y a {typ(i[n2],not moi)} en {s2} : quand {typ(i[n1],not moi)} partira, tu pourras prendre {typ(i[n2],not moi)}."
        elif p=='Son roi se rapproche de ton pion.':q='Son roi se rapproche de ton pion pour essayer de le prendre.'
        elif re.match(r"Le pion se transforme en \w+",p):
            q=f"{up(X)} arrive au bout et devient {'une dame' if m.promotion==5 else 'un cavalier' if m.promotion==2 else 'une tour' if m.promotion==4 else 'un fou'}"+(f", en prenant {typ(cap,not moi)} au passage" if cap else '')+(', et c\'est échec.' if a.is_check() else '.')
        elif re.match(r"Les (blancs|noirs) glissent un échec",p):q="Il ne peut pas répondre à ta menace. Alors il te donne échec d'abord, pour gagner un coup." if False else "Avant de s'occuper de ta menace, il te met en échec."
        elif p=="Le pion gagne de l'espace et force une décision.":
            L=[s for s in a.attacks(m.to_square) if a.piece_at(s) and a.piece_at(s).color!=b.turn and a.piece_type_at(s)!=6]
            q=f"{up(X)} avance et attaque {et([nom(a,s,me)+' en '+sq(s) for s in L])}." if L else f"{up(X)} avance en {to}."
        elif p.startswith('Coup calme, mais il menace mat en '):q=f"Tu ne prends rien et tu ne donnes pas échec, mais au prochain coup tu menaces de le mater en {re.findall(r'[a-h][1-8]',p)[0]}."
        elif p.startswith('Coup calme : il améliore'):
            L=nouv(b,a,m,me);q=f"{up(X)} attaque {et([nom(a,s,me)+' en '+sq(s) for s in L])}." if L else f"{up(X)} va en {to}. Tu ne prends rien, mais c'est le seul coup qui garde ton avantage."
        elif re.match(r"Et tu menaces mat en ",p):q=f"Et au prochain coup, tu menaces de le mater en {re.findall(r'[a-h][1-8]',p)[0]}."
        elif re.match(r"(Le|La) \w+ attaquée? s'en va\.",p):q=f"{up(X)} était attaqué{'e' if fem(t) else ''} : {'elle' if fem(t) else 'il'} se met à l'abri en {to}."
        elif re.search(r" est clouée? devant son roi\.",p):
            n,s=re.findall(r"(?:Le|La) (\w+) en ([a-h][1-8])",p)[0];i={v[0]:k for k,v in N.items()}[n];q=f"{up(typ(i,False))} en {s} ne peut plus bouger : son roi est derrière et serait en échec. On dit qu'{'elle' if fem(i) else 'il'} est cloué{'e' if fem(i) else ''}."
        elif re.match(r"Sinon, c'était mat en ",p):q=f"Sans ce coup, tu le matais en {re.findall(r'[a-h][1-8]',p)[0]}."
        elif p=='Ton roi reste devant le pion.':q='Ton roi reste devant son pion pour lui bloquer la route.'
        elif p.startswith("Ton roi se place juste en face du roi adverse"):q="Ton roi se met juste en face du sien et lui barre le passage. Ça s'appelle l'opposition."
        elif re.match(r"Ce coup protège (le|la) ",p):
            s=re.findall(r'[a-h][1-8]',p)[0];q=f"{up(X)} protège {nom(a,chess.parse_square(s),me)} en {s}."
        elif p=='Le seul coup qui tient la nulle.':q='C\'est le seul coup qui sauve la partie nulle.'
        elif re.match(r'Il (protège s|attaque t)(on|a) ',p) or p=='Partie nulle.':q=p
        elif p=='Il retarde la promotion de ton pion.':q='Il gêne ton pion, qui ne peut pas devenir une dame tout de suite.'
        elif p=="C'est un échec double : seul le roi peut bouger.":q='Deux de tes pièces attaquent son roi en même temps : il est obligé de le bouger.'
        elif p=="Si l'autre prend, c'est pat.":q="S'il prend, tu n'as plus aucun coup possible et ton roi n'est pas en échec : c'est pat, la partie est nulle."
        elif re.search(r"(Le roi garde son pion|Le pion avance), mais|Le pion avance, et tu n'as plus",p):q=('Son roi garde son pion' if 'garde' in p else 'Son pion avance')+", mais tu n'as plus aucun coup possible et ton roi n'est pas en échec : c'est pat, la partie est nulle !"
        elif re.match(r"Tu donnes l[ea] ",p):q=f"Tu laisses {X} se faire prendre, exprès"+(", et tu donnes échec." if a.is_check() else '.')
        elif re.match(r"À son tour, il menace mat en",p):q=f"À son tour, il menace de te mater en {re.findall(r'[a-h][1-8]',p)[0]}."
        elif p=="Aucun coup n'évite le mat.":q="Quoi qu'il joue, il sera mat."
        elif re.match(r"C'est pat : les ",p):q="C'est pat : il n'a plus aucun coup possible et son roi n'est pas en échec. La partie est nulle."
        elif re.match(r"Tu attaques l[ea] (\w+) en ",p):
            s=re.findall(r'[a-h][1-8]',p)[0];q=f"{up(X)} attaque {nom(a,chess.parse_square(s),me)} en {s}."
        elif re.match(r"Le roi (blanc|noir) essaie de passer\.",p):q='Son roi essaie de contourner le tien.'
        if q is None:INC[p]=INC.get(p,0)+1;q=p
        O.append(q)
    T=' '.join(O)
    # deux phrases qui disent la meme chose
    if 'Il ne peut pas tout sauver.' in T:T=T.replace(", et tu attaques son roi : c'est échec.",'.')if re.search(r'à la fois : son roi',T) else T
    T=re.sub(r", et tu attaques son roi : c'est échec\. (?=(?:Ta|Ton) \w+ attaque son roi en|Deux de tes pièces attaquent son roi)",'. ',T)
    return T
EQ={1:"un pion",2:"deux pions",3:"un cavalier",4:"un cavalier et un pion",5:"une tour",6:"deux cavaliers",7:"une tour et deux pions",8:"une tour et un cavalier",9:"une dame"}
def points(n):n=int(n);return EQ[n] if n<10 else "plus d'une dame"

MN=lambda t:t
def pourquoi(p,b0,M):
    me=b0.turn;w=p['why'];e='noirs' if me else 'blancs';i={v[0]:k for k,v in N.items()};O=[];P=[x for x in re.split(r"(?<=[.!?])\s+",w) if x]
    fin=b0.copy()
    for m in M:fin.push(m)
    for x in P:
        q=x
        if re.match(r"(La|Le) \w+ en ([a-h][1-8]) donne échec\.",x) and p['c']=='mats':
            ck=list(fin.checkers());q=f"{up(nom(fin,ck[0],me))} en {sq(ck[0])} attaque son roi en {sq(fin.king(fin.turn))}. Il n'a plus d'issue : {sorties(fin,fin.turn,me)}. Et aucune de ses autres pièces ne peut l'aider." if len(ck)<2 else f"Deux de tes pièces attaquent son roi en {sq(fin.king(fin.turn))} en même temps. Il devrait bouger, mais il n'a plus d'issue : {sorties(fin,fin.turn,me)}."
        elif re.match(r"En [a-h][1-8], le roi (a \d de ses|est bloqué par|n'a plus une seule)",x):q=''
        elif re.match(r"(La|Le) (\w+) en [a-h][1-8] touche ",x):
            L=re.findall(r"(?:la|le|La|Le) (\w+) en ([a-h][1-8])",x);q=f"{up(typ(i[L[0][0]],True))} en {L[0][1]} attaque {['','','deux','trois','quatre','cinq'][len(L)-1]} pièces à la fois : {et([typ(i[n],False)+' en '+z for n,z in L[1:]])}. C'est ce qu'on appelle une fourchette."
        elif re.match(r"Les (blancs|noirs) ne peuvent pas tout sauver\.",x):q="Ton adversaire n'a qu'un coup : il ne peut pas sauver les deux."if ' deux pièces' in ' '.join(O) else "Ton adversaire n'a qu'un coup : il ne peut pas tout sauver."
        elif re.match(r"Tu gagnes (.+) sans rien rendre\.",x):q='Tu gagnes '+re.match(r"Tu gagnes (.+) sans",x)[1]+', sans rien perdre.'
        elif re.match(r"Tu gagnes (.+?) contre (.+?)(, et ton pion est promu)?\.$",x):
            z=re.match(r"Tu gagnes (.+?) contre (.+?)(, et ton pion est promu)?\.$",x);q=f"Au total, tu prends {z[1]} et tu donnes {z[2]}"+(', et ton pion devient une dame.' if z[3] else '.')
        elif re.match(r"Tu gagnes (.+) au passage, et ton pion est promu\.",x):q=x.replace('est promu','devient une dame')
        elif re.match(r"Tu donnes (.+), et ton pion est promu\.",x):q=x.replace(', et ton pion est promu',', mais ton pion devient une dame')
        elif x=="Tout le gain vient de la promotion.":q="Une dame de plus suffit pour gagner la partie."
        elif re.match(r"Tu finis avec (\d+) points? de plus\.",x):q=f"À la fin, tu as gagné l'équivalent d'{points(re.findall(r'[0-9]+',x)[0])}."if points(re.findall(r'[0-9]+',x)[0])[0]=='u' else f"À la fin, tu as gagné l'équivalent de {points(re.findall(r'[0-9]+',x)[0])}."
        elif re.match(r"La pièce s'en va, et ",x):
            (n1,s1),(n2,s2)=re.findall(r"(?:la|le) (\w+) en ([a-h][1-8])",x)[:2];q=f"Une de tes pièces cachait la ligne de {typ(i[n1],True)} en {s1}. En partant, elle laisse passer l'attaque sur {typ(i[n2],False)} en {s2}. C'est ce qu'on appelle une attaque à la découverte."
        elif re.match(r"(Le|La) \w+ en \w\d et (le|la) \w+ en \w\d sont alignés",x):
            L=re.findall(r"(?:la|le|La|Le) (\w+) en ([a-h][1-8])",x);q=f"{up(typ(i[L[0][0]],False))} en {L[0][1]} et {typ(i[L[1][0]],False)} en {L[1][1]} sont sur la même ligne, face à {typ(i[L[2][0]],True)} en {L[2][1]}."
        elif re.match(r"(Le|La) \w+ en \w\d est bloquée? entre ",x):
            L=re.findall(r"(?:la|le|La|Le) (\w+) en ([a-h][1-8])",x);t=i[L[0][0]];q=f"{up(typ(t,False))} en {L[0][1]} est devant son roi, sur la même ligne que {typ(i[L[1][0]],True)} en {L[1][1]}. {'Si elle' if fem(t) else chr(83)+chr(39)+'il'} quittait cette ligne, son roi serait en échec : c'est interdit. On dit qu'{'elle est clouée' if fem(t) else 'il est cloué'}."
        elif re.match(r"Ton pion devient (dame|cavalier) en (\w\d), et rien ne l'arrête",x):q=f"Ton pion arrive au bout, en {re.findall(r'[a-h][1-8]',x)[0]}, et il devient {'une dame' if 'dame' in x else 'un cavalier'}. Ton adversaire ne peut pas l'en empêcher."
        elif re.match(r"Il est promu en ",x):q=f"Il devient une dame en {re.findall(r'[a-h][1-8]',x)[0]}."
        elif re.match(r"Ton roi joue (\d) coups? sur (\d+) : ",x):q='Ton roi passe devant pour ouvrir le chemin, puis le pion avance derrière lui.'
        elif re.match(r"Après (\S+), tu ne menaces presque rien\.",x):q=x.replace('tu ne menaces presque rien','tu ne prends rien et tu ne menaces presque rien')
        elif re.match(r"Mais les (blancs|noirs) doivent jouer, et chacun de leurs (\d+) coups",x):q=f"Mais ton adversaire est obligé de jouer, et ses {re.findall(r'[0-9]+',x)[0]} coups possibles abîment tous sa position. Ça s'appelle un zugzwang."
        elif x.startswith("S'ils pouvaient passer leur tour"):q="S'il avait le droit de passer son tour, il tiendrait."
        elif re.match(r"Ce schéma s'appelle ",x):q=x.replace('Ce schéma','Cette façon de mater')
        elif re.match(r"Une? \w+ donnée? en \w\d : ça paraît fou",x):
            z=re.match(r"(Une?) (\w+) donnée? en (\w\d)",x);q=f"Tu laisses {typ(i[z[2]],True)} se faire prendre en {z[3]}, exprès. Ça paraît fou, mais c'est le meilleur coup de la position."
        elif re.match(r"Si les (blancs|noirs) l[ea] prennent, la suite est forcée\.",x):q="S'il la prend, il n'a presque plus le choix de ses coups ensuite."if ' la prennent' in x else "S'il le prend, il n'a presque plus le choix de ses coups ensuite."
        elif re.match(r"Les (blancs|noirs) ne l[ea] prennent même pas : cela ne les sauverait pas",x):q=f"Ici, il ne {'la' if ' la prennent' in x else 'le'} prend même pas : ça ne le sauverait pas."
        elif re.match(r"On est au coup (\d+), dans ",x):q=x.replace('On est au coup','La partie en est au coup').replace(', dans ',". L'ouverture s'appelle ").replace("s'appelle le","s'appelle le")
        elif re.match(r"(\d+) coups d'affilée, et chaque fois un seul est bon",x):q=f"Il y a {x.split()[0]} coups à trouver à la suite, et à chaque fois un seul est bon."
        elif re.match(r"Avec le cavalier, tu donnes échec tout de suite, et tu attaques (la|le) (\w+) en ",x):
            z=re.findall(r"(?:la|le) (\w+) en ([a-h][1-8])",x)[0];q=f"Le cavalier donne échec tout de suite, et il attaque en même temps {typ(i[z[0]],False)} en {z[1]}."
        elif re.match(r"Tu as (\d+) points de retard : ",x):q=x.replace(re.match(r"Tu as \d+ points de retard",x)[0],'Ton adversaire a bien plus de pièces que toi')
        elif re.match(r"(\d+) fois sur (\d+), c'est un échec",x):q='Presque tous tes coups donnent échec : il a donc peu de réponses, et tu peux tout prévoir.'
        elif re.match(r"Tu n'as que ton roi et tes pions, contre une? ",x):q=x.replace("Tu n'as que ton roi et tes pions, contre","Il ne te reste que ton roi et tes pions, et ton adversaire a")
        elif x.startswith("Mais après ton dernier coup, les noirs"):q=WHY[x.replace('les noirs','les blancs')]
        else:q=WHY.get(x,x)
        if q==x and x not in WHY and not re.match(r"Une dame ne|Parce que|C'est pat|Presque aucun|Pourquoi pas|Il faut voir|À la fin, c'est mat",x):INC[x]=INC.get(x,0)+1
        if q:O.append(q)
    return ' '.join(O)
WHY={
"Deux menaces en un seul coup.":"Tu fais donc deux menaces en un seul coup, et il ne peut en arrêter qu'une.",
"Compte les cases qui restent au roi.":"Pour trouver un mat, regarde d'abord les cases où son roi peut encore aller.",
"Commence par les échecs, il y a moins de réponses à calculer.":"Pour trouver un mat, essaie d'abord les coups qui donnent échec : il a peu de réponses, donc c'est plus facile à prévoir.",
"Si le roi ne peut plus fuir, tu peux donner n'importe quelle pièce.":"Quand son roi est coincé, tu peux même laisser prendre une grosse pièce : le mat termine la partie.",
"Celle de devant s'écarte, tu prends celle de derrière.":"La première doit partir, et tu prends celle qui était cachée derrière. Ça s'appelle une enfilade.",
"Repère le roi et les pièces sans défense, puis cherche la case qui touche les deux.":"Pour en trouver une, repère son roi et ses pièces que rien ne protège, puis cherche une case d'où tu attaques les deux.",
"Avec échec, c'est encore mieux : il doit bouger le roi, et tu prends l'autre.":"Quand le roi est une des deux cibles, c'est encore mieux : il doit s'occuper de son roi, et tu prends l'autre pièce.",
"Vérifie quand même que ta pièce ne se fait pas prendre à l'arrivée.":"Avant de jouer, vérifie que ta pièce ne peut pas être prise sur sa nouvelle case.",
"Les fourchettes ne sont pas réservées aux cavaliers : dame, pion et même roi savent en faire.":"Toutes les pièces peuvent faire une fourchette : le cavalier, mais aussi la dame, un pion et même le roi.",
"Pour en trouver un, oublie les points deux secondes et regarde les échecs.":"Pour trouver ce genre de coup, regarde les échecs possibles, même ceux qui ont l'air de perdre une pièce.",
"Son dernier coup laissait une pièce mal défendue.":"Son dernier coup était une erreur : il a laissé une pièce mal protégée.",
"Après ça, la partie est gagnée.":"Après ça, tu as assez de pièces en plus pour gagner la partie.",
"En finale, demande-toi ce qui se passe si c'est à lui de jouer.":"Quand il reste peu de pièces, demande-toi souvent : et si c'était à lui de jouer ?",
"Quand ta tour, ton fou ou ta dame est caché derrière une de tes pièces, regarde où cette pièce peut aller en faisant une menace : tu joues deux coups en un.":"Quand ta tour, ton fou ou ta dame est derrière une de tes pièces, regarde si la pièce de devant peut partir en faisant une menace.",
"Compte les coups de ton pion, puis ceux du roi d'en face.":"Dans une course, compte les coups qu'il faut à ton pion pour arriver au bout, puis ceux qu'il faut à son roi pour le rattraper.",
"Pendant qu'il s'occupe de son roi, la pièce qui a bougé prend ce qu'elle veut.":"Pendant qu'il protège son roi, la pièce qui a bougé peut prendre quelque chose.",
"Après chaque coup d'en face, regarde ce qui n'est plus protégé.":"Après chaque coup de ton adversaire, regarde quelle pièce il ne protège plus.",
"Les échecs d'abord, les prises ensuite.":"Regarde d'abord les coups qui donnent échec, puis ceux qui prennent une pièce.",
"C'est souvent là.":"La bonne idée est souvent parmi eux.",
"Ça suffit pour gagner : échange le reste et finis en finale.":"Ça suffit pour gagner. Ensuite, échange tes pièces contre les siennes : moins il en reste, plus ton avance compte.",
"Cherche deux grosses pièces sur la même ligne.":"Pour en trouver une, cherche deux de ses pièces importantes sur la même ligne ou la même diagonale.",
"Trouve d'abord le but, puis avance trois coups par trois coups.":"Choisis d'abord un but, par exemple amener un pion au bout, puis cherche les coups deux ou trois à la fois.",
"Ici, il faut choisir un cavalier, pas une dame.":"Quand ton pion arrive au bout, tu choisis sa nouvelle pièce. Ici, il faut un cavalier, pas une dame.",
"Avant de promouvoir, regarde si le roi d'en face peut encore bouger.":"Avant de choisir une dame, regarde toujours ce que ferait un cavalier.",
"Ça arrive surtout en finale, quand le roi se promène.":"Ça arrive surtout quand il reste peu de pièces et que les rois sont loin de leur abri.",
"Ton adversaire vient de se tromper dans sa propre ouverture.":"Ton adversaire vient de se tromper, et tu en profites.",
"Ton adversaire a mal répondu à ton ouverture.":"Ton adversaire a mal répondu, et tu en profites.",
"Il y a peu d'échecs ici, il te faut un plan.":"Tu peux rarement donner échec ici : il faut avancer petit à petit.",
"À la fin, c'est mat.":"À la fin, son roi est mat.",
"Tu n'as que ton roi et tes pions.":"Il ne te reste que ton roi et tes pions.",
"Tu n'as que ton roi et tes pions, contre un fou.":"Il ne te reste que ton roi et tes pions, et ton adversaire a un fou.",
"Pion en septième : fais partir celui qui garde la case d'arrivée.":"Quand un pion est à une case du bout, cherche quelle pièce surveille sa case d'arrivée, et oblige-la à partir.",
"Une dame ne ferait pas mieux : tu serais perdant.":"Avec une dame, tu perdrais la partie.",
"Une dame ne ferait pas mieux : la partie serait nulle, ou presque.":"Avec une dame, tu ne gagnerais pas : la partie serait à peu près égale.",
"Avec le cavalier, tu donnes échec tout de suite.":"Le cavalier donne échec tout de suite, et la dame ne le pourrait pas.",
"Avec le cavalier, tu gardes la bonne menace.":"Le cavalier garde ta menace, et la dame ne le pourrait pas.",
"Regarde qui garde la case d'arrivée, et compte les coups.":"Cherche quelle pièce surveille la case d'arrivée du pion, et compte les coups qu'il lui faut.",
"Tu peux donner une pièce pour l'ouvrir.":"Tu peux même laisser prendre une pièce si ça dégage son chemin.",
"Une fois promu, vérifie deux choses : la nouvelle dame n'est pas en prise, et l'adversaire a encore un coup légal.":"Avant de faire ta dame, vérifie deux choses : il ne peut pas la prendre tout de suite, et il lui reste un coup à jouer. Sinon, la partie serait nulle.",
"Une de ses pièces n'avait plus où aller.":"Une de ses pièces était enfermée : elle n'avait plus aucune case sûre.",
"Le bon coup pare la menace et garde l'avantage.":"Ton coup arrête sa menace, et tu gardes ton avance.",
"L'échange éloigne une pièce qui défendait.":"L'échange oblige une de ses pièces à quitter la case qu'elle devait protéger.",
"Calcule jusqu'à la dernière reprise.":"Quand vous reprenez chacun votre tour, compte jusqu'à la dernière prise avant de te lancer.",
"Avant un échange, compte les attaquants et les défenseurs de la case, puis la valeur de ce que chacun donne : pion 1, cavalier et fou 3, tour 5, dame 9.":"Avant un échange, compte combien de tes pièces attaquent la case et combien des siennes la protègent. Compte aussi ce que chacun perd : un pion vaut 1, un cavalier ou un fou 3, une tour 5, une dame 9.",
"Avant d'échanger, regarde ce que la pièce prise protégeait.":"Avant d'échanger, regarde ce que protégeait la pièce que tu prends.",
"Le pion court, et chaque coup compte : un temps perdu et il est rattrapé.":"Ton pion fait la course avec son roi : un seul coup perdu, et il est rattrapé.",
"Tu l'attires sur une mauvaise case.":"Tu laisses prendre une pièce exprès, pour attirer la sienne sur une mauvaise case.",
"Tu donnes une pièce, tu en reprends plus à la fin.":"Tu laisses prendre une pièce exprès, et tu en reprends davantage à la fin.",
"Quand les échecs ne donnent rien, cherche un coup tranquille qui menace.":"Quand donner échec ne sert à rien, cherche un coup plus discret qui prépare une grosse menace.",
"Le schéma : « si seulement cette case était libre ».":"L'idée : une de tes pièces occupe la case ou la ligne dont une autre a besoin.",
"Repère la pièce à toi qui gêne, et fais-la partir avec une menace.":"Fais partir la pièce qui gêne en créant une menace : il doit y répondre, et la place est libre.",
"Avant de reprendre, tu glisses un coup plus fort.":"Il vient de te prendre une pièce. Au lieu de reprendre tout de suite, tu joues d'abord un coup plus fort.",
"Ni prise ni échec : ton premier coup menace, et il ne peut rien y faire.":"Ton premier coup ne prend rien et ne donne pas échec. Mais il prépare une menace que ton adversaire ne peut pas arrêter.",
"Le schéma : avant de reprendre, arrête-toi une seconde.":"L'idée : avant de reprendre une pièce, demande-toi s'il n'y a pas mieux.",
"Un échec ou une menace jouée d'abord change souvent tout.":"Donner échec d'abord, ou menacer une grosse pièce, change souvent tout.",
"Ton roi est seul contre un roi et un pion.":"Il ne te reste que ton roi, contre un roi et un pion. Tu ne peux plus gagner, mais tu peux obtenir la partie nulle.",
"Reste devant le pion, et quand les deux rois se font face, c'est à l'autre de céder.":"Reste devant son pion. Quand les deux rois se font face et que c'est à lui de jouer, il doit reculer ou aller sur le côté.",
"À la fin, le pion arrive juste devant la dernière rangée, ton roi n'a plus de case et n'est pas en échec : c'est pat, partie nulle.":"À la fin, tu n'as plus aucun coup possible et ton roi n'est pas en échec : c'est pat, donc la partie est nulle.",
"Le schéma : deux pièces adverses se protègent de loin.":"L'idée : deux de ses pièces se protègent de loin, le long d'une ligne.",
"Cherche la case entre elles, et pose une pièce dessus.":"Pose une de tes pièces entre les deux : elles ne se protègent plus.",
"Elle ne peut pas bouger : attaque-la une deuxième fois.":"Comme elle ne peut pas partir, attaque-la avec une deuxième pièce.",
"Un roi et une pièce sur la même ligne ?":"Pour en trouver un, cherche son roi et une de ses pièces sur la même ligne.",
"Essaie d'y mettre une des tiennes.":"Puis essaie d'y placer ta tour, ton fou ou ta dame.",
"Une pièce clouée a l'air de défendre, mais elle ne peut pas bouger.":"Une pièce clouée a l'air de protéger les autres, mais elle ne peut presque pas bouger.",
"Le schéma : regarde ce qu'il y a derrière la première pièce.":"L'idée : regarde ce qu'il y a derrière la première pièce de la ligne.",
"Une tour ou une dame défend et attaque aussi à travers elle.":"Ta pièce agit déjà jusque-là : si celle de devant s'en va ou se fait prendre, la suivante est touchée.",
"Quand tu perds, compte les coups qu'il te reste.":"Quand tu perds, compte les coups que tu peux encore jouer.",
"Presque aucun ?":"Il t'en reste très peu ?","Cherche le pat.":"Cherche comment ne plus en avoir du tout, sans être en échec : c'est pat, et la partie est nulle.",
"Tu prends d'abord celui qui défendait.":"Tu prends d'abord la pièce qui protégeait les autres.",
"Tu donnes ta dernière pièce libre : si on la prend, tu n'as plus aucun coup légal, et c'est pat.":"Tu laisses prendre la dernière pièce que tu peux bouger. S'il la prend, tu n'as plus aucun coup possible et ton roi n'est pas en échec : c'est pat, la partie est nulle.",
"Mais ton roi n'a plus de case.":"Mais ton roi ne peut plus bouger.","Mais ton roi n'a déjà plus de case.":"Mais ton roi ne peut déjà plus bouger.",
"Mais ton roi n'a plus de case, et tes pions sont bloqués.":"Mais ton roi ne peut plus bouger, et tes pions sont bloqués.",
"Quand tout est perdu, compte tes coups légaux : moins tu en as, plus le pat est proche.":"Quand tout semble perdu, compte les coups que tu peux encore jouer : moins tu en as, plus le pat est proche.",
"Il te reste un seul pion libre : tu t'en débarrasses, et si on le prend, tu n'as plus aucun coup légal.":"Il te reste un seul pion qui peut avancer. Tu le laisses prendre : après, tu n'as plus aucun coup possible.",
"Parce que le cavalier agit tout de suite d'une façon qu'une dame ne peut pas remplacer ici.":"Parce que le cavalier se déplace autrement, et qu'ici la dame n'arriverait pas à faire la même chose.",
"Mais après ton dernier coup, les blancs n'ont plus aucun coup légal, et leur roi n'est pas en échec : c'est pat.":"Mais après ton dernier coup, ton adversaire n'a plus aucun coup possible et son roi n'est pas en échec : c'est pat, la partie est nulle.",
"Mais ton roi peut se mettre là où il n'aura plus aucune case : si l'autre prend ce qui te reste, c'est pat.":"Mais ton roi peut aller dans un coin où il ne bougera plus. S'il prend ce qui te reste, c'est pat, et la partie est nulle.",
}
CO={
"Le roi ouvre le chemin, et le pion devient dame.":"Ton roi ouvre le chemin, et ton pion arrive au bout pour devenir une dame.",
"Son dernier coup laissait une pièce mal défendue.":"Son dernier coup était une erreur : il a laissé une pièce mal protégée.",
"Une de ses pièces n'avait plus où aller.":"Une de ses pièces était enfermée, sans aucune case sûre.",
"Avant de reprendre, tu glisses un coup plus fort.":"Au lieu de reprendre sa pièce tout de suite, tu joues d'abord un coup plus fort.",
"Ton coup pare la menace et garde le gain.":"Ton coup arrête sa menace, et tu gardes ton avance.",
"L'échange détourne une pièce de sa défense.":"L'échange oblige une de ses pièces à quitter la case qu'elle devait protéger.",
"Le pion arrive juste à temps.":"Ton pion gagne la course : son roi arrive trop tard pour l'arrêter.",
"Le sacrifice attire une pièce sur une mauvaise case.":"Tu laisses prendre une pièce exprès, pour attirer la sienne sur une mauvaise case.",
"Tu donnes une pièce pour en reprendre davantage à la fin.":"Tu laisses prendre une pièce exprès, et tu en reprends davantage à la fin.",
"Tu trouves une menace, sans échec ni prise.":"Un coup discret, qui ne prend rien, mais qui prépare une grosse menace.",
"Tu libères une case ou une ligne pour une autre pièce.":"Ta pièce gênait. En partant, elle laisse la place à une autre de tes pièces.",
"Ton premier coup menace, et il ne peut rien y faire.":"Ton premier coup prépare une menace que ton adversaire ne peut pas arrêter.",
"Reste devant le pion : à la fin, c'est pat.":"Tu restes devant son pion. À la fin tu ne peux plus jouer, sans être en échec : partie nulle.",
"Tu coupes la ligne entre deux pièces adverses.":"Tu poses une pièce entre deux des siennes : elles ne se protègent plus.",
"Ta pièce agit à travers une pièce adverse.":"Ta pièce vise déjà celle qui est cachée derrière la première.",
"La première prise supprime un défenseur.":"Tu prends d'abord la pièce qui protégeait les autres.",
"Si l'autre prend, tu n'as plus aucun coup légal : c'est pat.":"S'il prend, tu ne peux plus rien jouer et tu n'es pas en échec : partie nulle.",
"Tu donnes ta dernière pièce libre : la prendre, c'est faire pat.":"S'il prend ta dernière pièce libre, tu ne peux plus rien jouer, sans être en échec : partie nulle.",
"Plus aucun coup légal : c'est pat, donc nulle.":"Il ne peut plus rien jouer et il n'est pas en échec : partie nulle.",
"Tu prends un cavalier : une dame serait moins forte.":"Ton pion devient un cavalier : ici, une dame ferait moins bien.",
}
def court(p,b0,M):
    x=p.get('court') or '';me=b0.turn;i={v[0]:k for k,v in N.items()}
    if x in CO:return CO[x]
    z=re.match(r"Fourchette : (ton|ta) (\w+) touche (.+)\.$",x)
    if z:
        L=re.findall(r"(?:le|la) (\w+)",z[3]);return f"Fourchette : {z[1]} {z[2]} attaque {et([typ(i[n],False) for n in L])} en même temps."
    z=re.match(r"(Mat[^:]*) : (ton|ta) (\w+) donne échec, (.+)\.$",x)
    if z:
        n=z[1]+' : '+z[2]+' '+z[3]+' attaque son roi, et '
        return n+("ses propres pièces l'empêchent de s'enfuir." if 'ses propres' in z[4] else "sa propre pièce l'empêche de s'enfuir." if 'sa propre' in z[4] else "il n'a plus aucune case où aller.")
    z=re.match(r"Découverte : une pièce part, et (ta|ton) (\w+) attaque (?:la|le) (\w+)\.",x)
    if z:return f"Découverte : ta pièce s'en va, et {z[1]} {z[2]}, qui était derrière, attaque {typ(i[z[3]],False)}."
    z=re.match(r"Ton pion devient (dame|cavalier) en (\w\d), et rien",x)
    if z:return f"Ton pion arrive au bout et devient {'une dame' if z[1]=='dame' else 'un cavalier'}. Il ne peut pas l'en empêcher."
    z=re.match(r"Enfilade : (?:le|la) (\w+) doit s'écarter, et (?:la|le) (\w+) derrière tombe",x)
    if z:return f"Enfilade : {typ(i[z[1]],False)} doit partir, et tu prends {typ(i[z[2]],False)} qui était derrière."
    z=re.match(r"Clouage : (la|le) (\w+) ne peut pas quitter",x)
    if z:
        f=z[1]=='la';return f"Clouage : {typ(i[z[2]],False)} ne peut pas partir, sinon son roi serait en échec."
    z=re.match(r"Une faute au coup (\d+), et",x)
    if z:return f"Il s'est trompé au coup {z[1]}, dans l'ouverture, et tu en profites tout de suite."
    z=re.match(r"Tu donnes (une?) (\w+), et la position s'écroule",x)
    if z:return f"Tu laisses prendre {typ(i[z[2]],True)} exprès, et il ne peut plus défendre sa position."
    if x.startswith('Zugzwang : les'):return "Zugzwang : il est obligé de jouer, et tous ses coups sont mauvais."
    z=re.match(r"(\d+) coups précis",x)
    if z:return f"{z[1]} bons coups à la suite pour gagner."
    if x:INC[x]=INC.get(x,0)+1
    return x
if __name__=='__main__':
    voir=int(sys.argv[sys.argv.index('--voir')+1]) if '--voir' in sys.argv else 0;T=[]
    for F in('../problemes.json','../problemes-2.json'):
        D=json.load(open(F))
        for p in D:
            if 's' not in p or p['c']=='celebres' or p.get('clair'):continue
            b=chess.Board(p['fen']);me=b.turn;c=b.copy();M=[c.push_san(x[0]) for x in p['s']];z=b.copy()
            for i,x in enumerate(p['s']):x[1]=etape(z,M[i],x[1],me,M[i+1:]);z.push(M[i])
            if p.get('why'):p['why']=pourquoi(p,b,M)
            p['court']=court(p,b,M) or p.get('court','')
            if not p['court']:p.pop('court')
            p['clair']=1;T.append(p)
        if '--essai' not in sys.argv:open(F,'w').write(json.dumps(D,ensure_ascii=False,separators=(',',':')))
    print(len(T),'problemes repris ; phrases sans regle :',len(INC));[print('  ',v,k) for k,v in sorted(INC.items(),key=lambda x:-x[1])[:40]]
    for p in random.sample(T,min(voir,len(T))):print('\n',p['c'],p['fen'],'\n  COURT',p.get('court'),'\n  WHY',p.get('why'),*['\n   '+' '.join(x) for x in p['s']])
