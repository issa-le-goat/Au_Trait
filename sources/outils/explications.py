"""Explications en francais d'un probleme Lichess : motif, coup par coup, bilan. Utilise python-chess."""
import chess,collections
V={1:1,2:3,3:3,4:5,5:9,6:100}
NM={1:'pion',2:'cavalier',3:'fou',4:'tour',5:'dame',6:'roi'};FEM={4,5}
le=lambda t:('la ' if t in FEM else 'le ')+NM[t]
un=lambda t:('une ' if t in FEM else 'un ')+NM[t]
sq=chess.square_name;cap=lambda s:s[0].upper()+s[1:]
def lst(a):return a[0] if len(a)==1 else ', '.join(a[:-1])+' et '+a[-1]
def at(b,s):return f"{le(b.piece_type_at(s))} en {sq(s)}"
NB={2:'deux',3:'trois',4:'quatre',5:'cinq'}
def lots(a):
    o=[]
    for t in sorted(set(a),reverse=True):
        n=a.count(t);o.append(un(t) if n==1 else NB.get(n,str(n))+' '+NM[t]+'s')
    return lst(o)
def mat(b,c):return sum(V[p.piece_type]*(1 if p.color==c else -1) for p in b.piece_map().values() if p.piece_type<6)
def q(b,al=-999,be=999):
    s=mat(b,b.turn)
    if b.is_checkmate():return -500
    if not b.is_check():
        if s>=be:return s
        al=max(al,s);ms=[m for m in b.legal_moves if b.is_capture(m)]
    else:ms=list(b.legal_moves)
    ms.sort(key=lambda m:-(V[b.piece_type_at(m.to_square) or 1]))
    for m in ms:
        b.push(m);v=-q(b,-be,-al);b.pop()
        if v>=be:return v
        al=max(al,v)
    return al
def fork(b,s):
    """b: apres le coup, piece en s. cibles reelles"""
    c=b.color_at(s);t=b.piece_type_at(s);o=[]
    if b.attackers(not c,s) and not b.attackers(c,s):
        # la piece peut etre prise ?
        if any(m.to_square==s for m in b.legal_moves):return []
    for x in b.attacks(s):
        if b.color_at(x)==(not c):
            p=b.piece_type_at(x)
            if p==6 or V[p]>V[t] or (p>1 and not b.attackers(not c,x)):o.append(x)
    return sorted(o,key=lambda x:-V[b.piece_type_at(x)]) if len(o)>1 else []
def ray(b,s):
    """(pin|skewer, devant, derriere)"""
    c=b.color_at(s);t=b.piece_type_at(s)
    if t not in(3,4,5):return None
    for f in b.attacks(s):
        if b.color_at(f)!=(not c) :continue
        b2=b.copy(stack=False);b2.remove_piece_at(f)
        for x in b2.attacks(s)-b.attacks(s):
            if b.color_at(x)==(not c) and x in chess.SquareSet.ray(s,f):
                F,X=V[b.piece_type_at(f)],V[b.piece_type_at(x)]
                if X==100 and F>1:return('pin',f,x)
                if F>X and X>1 and (F==100 or F>V[t]) :return('skewer',f,x)
    return None
def disc(b0,m,b):
    """ligne ouverte par le depart de la piece"""
    c=b0.turn;o=[]
    for s in b.pieces(3,c)|b.pieces(4,c)|b.pieces(5,c):
        if s==m.to_square:continue
        for x in b.attacks(s)-b0.attacks(s):
            if m.from_square in chess.SquareSet.between(s,x) and b.color_at(x)==(not c):
                p=b.piece_type_at(x)
                if p==6 or V[p]>V[b.piece_type_at(s)] or(p>1 and not b.attackers(not c,x)):o.append((s,x))
    return sorted(o,key=lambda a:-V[b.piece_type_at(a[1])])
def threat(b):
    if b.is_check():return None
    c=b.copy(stack=False);c.push(chess.Move.null())
    for m in c.legal_moves:
        c.push(m);k=c.is_checkmate();c.pop()
        if k:return m
def say(b0,m,me):
    """phrase pour un coup ; b0 avant"""
    b=b0.copy(stack=False);b.push(m);mine=b0.turn==me;opp='noirs' if me else 'blancs'
    t=b0.piece_type_at(m.from_square);v=(b0.piece_type_at(m.to_square) or 1) if b0.is_capture(m) else 0
    if not mine:
        n=b0.legal_moves.count()
        if b0.is_check():
            if v:s=f"Les {opp} parent l'échec en prenant {le(v)}."
            elif t==6:s="Le roi s'écarte." 
            else:s=f"{cap(le(t))} s'interpose."
        elif v:s=f"Les {opp} {'reprennent' if b0.move_stack and b0.peek().to_square==m.to_square else 'prennent'} {'en '+sq(m.to_square) if b0.move_stack and b0.peek().to_square==m.to_square else le(v)+' en '+sq(m.to_square)}."
        elif b0.attackers(me,m.from_square) and V[t]>1:s=f"{cap(le(t))} attaqué{'e' if t in FEM else ''} s'en va."
        elif b.is_check():s=f"Les {opp} glissent un échec avant de répondre."
        else:s="La défense la plus tenace."
        return s+(" C'était le seul coup légal." if n==1 else '')
    if b.is_checkmate():
        k=b.king(not me)
        return f"Échec et mat : le roi en {sq(k)} est attaqué et n'a plus aucune case."
    P=[]
    if m.promotion:P.append(f"Le pion se transforme en {NM[m.promotion]}"+(f", en prenant {le(v)} au passage" if v else '')+(", avec échec." if b.is_check() else '.'))
    elif v:
        d=b0.attackers(not me,m.to_square)
        P.append(f"Tu prends {le(v)}"+((" qui n'était pas protégée" if v in FEM else " qui n'était pas protégé") if not d and v>1 else '')+(", avec échec." if b.is_check() else '.'))
    D=disc(b0,m,b);F=fork(b,m.to_square);R=ray(b,m.to_square)
    if b.is_check() and len(b.checkers())>1:P.append("C'est un échec double : seul le roi peut bouger.")
    elif D:P.append(f"En partant, la pièce ouvre la ligne : {at(b,D[0][0])} attaque {at(b,D[0][1])}.")
    if F:P.append("Une seule pièce attaque "+lst([at(b,x) for x in F[:3]])+".")
    elif R and R[0]=='pin':P.append(f"{cap(at(b,R[1]))} est cloué{'e' if b.piece_type_at(R[1]) in FEM else ''} devant son roi.")
    elif R:P.append(f"{cap(at(b,R[1]))} est attaqué{'e' if b.piece_type_at(R[1]) in FEM else ''}, et derrière se trouve {at(b,R[2])}.")
    elif b.is_check() and not v and not m.promotion and not D:
        n=b.legal_moves.count();P.append("Échec. "+("Il n'y a qu'une seule réponse légale." if n==1 else f"Les {opp} n'ont que {n} réponses légales."))
    else:
        T=threat(b)
        if T:P.append(f"Et tu menaces mat en {sq(T.to_square)}." if P else f"Coup calme, mais il menace mat en {sq(T.to_square)}.")
        elif not P:
            A=[x for x in b.attacks(m.to_square) if b.color_at(x)==(not me) and b.piece_type_at(x) not in(1,6) and(V[b.piece_type_at(x)]>V[t] or not b.attackers(not me,x))]
            if A:P.append(f"Tu attaques {at(b,A[0])}.")
            elif t==1 and (chess.square_rank(m.to_square) in((6,) if me else (1,))):P.append("Le pion n'est plus qu'à une case de la promotion.")
            elif t==1:P.append("Le pion avance et se rapproche de la promotion." if not (b.pieces(1,not me)&passed(m.to_square,me)) else "Le pion gagne de l'espace et force une décision.")
            elif t==6:P.append("Le roi se place sur la bonne case.")
            else:
                g=[x for x in b.attacks(m.to_square) if b.color_at(x)==me and b.is_attacked_by(not me,x)]
                P.append(f"Ce coup protège {at(b,g[0])}." if g else "Coup calme : il améliore la pièce et garde la menace.")
    return ' '.join(P[:3])
def passed(s,c):
    f=chess.square_file(s);r=chess.square_rank(s)
    return chess.SquareSet(x for x in chess.SQUARES if abs(chess.square_file(x)-f)<2 and (chess.square_rank(x)>r if c else chess.square_rank(x)<r))
TIP={
'fourchettes':["Pour trouver une fourchette, repère d'abord les pièces adverses non protégées et le roi, puis cherche la case qui les relie.","L'idéal est une fourchette avec échec : l'adversaire doit répondre à l'échec et la seconde pièce tombe.","Avant de jouer une fourchette, vérifie toujours que ta pièce ne peut pas être prise sur sa case d'arrivée.","Les fourchettes ne sont pas réservées aux cavaliers : dame, pion et même roi savent en faire."],
'clouages':["Une pièce clouée devant son roi ne peut pas bouger : attaque-la une seconde fois, ou profite de ce qu'elle ne défend plus.","Quand tu vois un roi et une pièce adverse sur la même ligne, demande-toi si une de tes pièces peut s'y placer.","Une pièce clouée est un faux défenseur : elle semble protéger des cases, mais elle ne peut pas y aller."],
'enfilades':["Cherche les pièces importantes alignées sur une rangée, une colonne ou une diagonale : celle de devant doit partir, celle de derrière tombe.","L'enfilade marche surtout en finale, quand le roi se promène loin de ses pièces."],
'decouvertes':["Quand ta tour, ton fou ou ta dame est caché derrière une de tes pièces, regarde où cette pièce peut aller en faisant une menace : tu joues deux coups en un.","Contre un échec à la découverte, la pièce qui bouge peut prendre presque n'importe quoi : l'adversaire doit d'abord s'occuper de son roi."],
'echanges':["Avant un échange, compte les attaquants et les défenseurs de la case, puis la valeur de ce que chacun donne : pion 1, cavalier et fou 3, tour 5, dame 9.","Un échange gagne quand il supprime ou détourne un défenseur : demande-toi toujours ce que protégeait la pièce qui disparaît.","Regarde la position à la fin de la série de prises, pas après la première : c'est la dernière reprise qui décide."],
'avantage':["Après chaque coup adverse, pose-toi deux questions : qu'est-ce qui n'est plus protégé, et quelle pièce n'a plus de case ?","Regarde dans l'ordre les échecs, les prises, puis les menaces : le gain se trouve presque toujours là.","Un petit avantage suffit : une pièce ou une qualité de plus se convertit en finale en échangeant les autres pièces."],
'promotion':["Un pion en septième vaut presque une pièce : cherche d'abord à dévier celui qui garde la case de promotion.","Quand un pion est proche du but, compte les coups et regarde qui contrôle la case de promotion. Donner une pièce pour l'ouvrir est souvent rentable.","Une fois promu, vérifie deux choses : la nouvelle dame n'est pas en prise, et l'adversaire a encore un coup légal."],
'mats':["Regarde quelles cases restent au roi, puis cherche l'échec qui les couvre toutes.","Commence par les échecs : chacun réduit les réponses et rend le calcul plus simple.","Le mat vient souvent d'un sacrifice : la valeur de la pièce ne compte plus si le roi n'a pas de fuite."]}
ti=collections.Counter()
MN={'smotheredMate':'mat étouffé','backRankMate':'mat du couloir','anastasiaMate':"mat d'Anastasie",'arabianMate':'mat arabe','bodenMate':'mat de Boden','hookMate':'mat du crochet','operaMate':"mat de l'Opéra",'epauletteMate':'mat des épaulettes','dovetailMate':"mat en queue d'aronde",'pillsburysMate':'mat de Pillsbury','morphysMate':'mat de Morphy','doubleBishopMate':'mat des deux fous','balestraMate':'mat de Balestra','swallowstailMate':"mat en queue d'hirondelle"}
def lvl(r):return 0 if r<1200 else 1 if r<1750 else 2
def build(r):
    b=chess.Board(r['FEN']);mv=[chess.Move.from_uci(x) for x in r['Moves'].split()];pre=mv[0];ps=b.san(pre);b.push(pre)
    me=b.turn;m0=mat(b,me);s=[];mot=collections.OrderedDict();tk=[];gv=[];first=None;pr=None
    for i,m in enumerate(mv[1:]):
        if b.is_capture(m):
            t=b.piece_type_at(m.to_square) or 1;(tk if i%2==0 else gv).append(t)
        b0=b.copy();c=say(b0,m,me);san=b.san(m)
        if i==0:first=(b.is_capture(m) and bool(b.attackers(not me,m.to_square)))
        if i%2==0 and m.promotion:pr=(b0.copy(),m)
        b.push(m)
        if i%2==0 and not b.is_checkmate():
            f=fork(b,m.to_square);y=ray(b,m.to_square);d=disc(b0,m,b)
            # le motif doit rapporter : la suite prend une des cibles
            nxt=[x.to_square for x in mv[1:][i+2:i+3]]
            if f and nxt and nxt[0] in f and 'fourchettes' not in mot:mot['fourchettes']=(b.copy(),m,f,m.promotion)
            if y and y[0]=='skewer' and nxt and nxt[0] in(y[1],y[2]) and 'enfilades' not in mot:mot['enfilades']=(b.copy(),m,y)
            if y and y[0]=='pin' and 'pin' in r['Themes'] and(len(nxt)==0 or nxt[0]==y[1]) and 'clouages' not in mot:mot['clouages']=(b.copy(),m,y)
            if d and('discovered' in r['Themes'] or 'doubleCheck' in r['Themes']) and 'decouvertes' not in mot:mot['decouvertes']=(b.copy(),m,d)
        s.append([san,c])
    return b,me,ps,s,mot,tk,gv,m0,first,pr
def why(cat,b,me,mot,tk,gv,m0,th):
    opp='noirs' if me else 'blancs';W=[]
    if cat in mot:
        c,m,x=mot[cat][:3];a=at(c,m.to_square)
        if cat=='fourchettes':W.append(f"{cap(a)} touche {lst([at(c,y) for y in x[:3]])}. Les {opp} ne peuvent pas tout sauver en un coup.")
        if cat=='enfilades':W.append(f"{cap(at(c,x[1]))} et {at(c,x[2])} sont alignés face à {a}. La pièce de devant doit s'écarter, celle de derrière tombe.")
        if cat=='clouages':W.append(f"{cap(at(c,x[1]))} est bloqué{'e' if c.piece_type_at(x[1]) in FEM else ''} entre {a} et son roi : {'elle' if c.piece_type_at(x[1]) in FEM else 'il'} ne peut pas quitter la ligne.")
        if cat=='decouvertes':W.append(f"Quand la pièce part, {at(c,x[0][0])} attaque soudain {at(c,x[0][1])}. Deux menaces en un seul coup.")
    if cat=='echanges':
        if 'capturingDefender' in th:W.append("La première prise supprime un défenseur : ce qu'il gardait n'est plus protégé.")
        elif 'deflection' in th:W.append("L'échange détourne une pièce de son travail de défense.")
        elif 'attraction' in th:W.append("Le sacrifice attire une pièce sur une mauvaise case, où tu peux l'exploiter.")
        else:W.append("Tu acceptes de donner une pièce parce que tu reprends davantage à la fin de la série.")
    if cat=='avantage':
        if 'trappedPiece' in th:W.append("Une pièce adverse n'avait plus de case de fuite.")
        elif 'intermezzo' in th:W.append("Au lieu de reprendre tout de suite, tu glisses un coup intermédiaire plus fort.")
        elif 'defensiveMove' in th:W.append("Le coup juste pare la menace et garde le gain.")
        elif 'quietMove' in th:W.append("Le coup clé ne prend rien et ne donne pas échec, mais il crée une menace imparable.")
        elif 'hangingPiece' in th:W.append("Le dernier coup adverse laissait une pièce mal défendue.")
    if cat=='promotion':
        z,pm=PROMO[0]
        W.append(f"Ton pion se transforme en {NM[pm.promotion]} en {sq(pm.to_square)} et rien ne peut plus l'arrêter.")
        if pm.promotion!=5:
            zz=z.copy();zz.push(chess.Move(pm.from_square,pm.to_square,5));W.append("Une dame ferait pat, donc partie nulle : voilà pourquoi il faut choisir autre chose." if zz.is_stalemate() else f"Pourquoi pas une dame ? Parce que {'le '+NM[pm.promotion] if pm.promotion not in FEM else 'la '+NM[pm.promotion]} agit tout de suite d'une façon qu'une dame ne peut pas remplacer ici.")
    if b.is_checkmate():
        k=b.king(not me);own=[x for x in chess.SquareSet(chess.BB_KING_ATTACKS[k]) if b.color_at(x)==(not me)];n=len(chess.SquareSet(chess.BB_KING_ATTACKS[k]))
        ck=lst([at(b,x) for x in b.checkers()])
        nm=next((MN[t] for t in th if t in MN),None)
        W.append(f"{cap(ck)} {'donnent' if len(b.checkers())>1 else 'donne'} échec. Le roi en {sq(k)} "+(f"est gêné par {len(own)} de ses propres pièces, et tu contrôles les autres cases." if len(own)>1 else "n'a aucune case : tu contrôles toutes celles qui l'entourent." if not own else "a une case bouchée par sa propre pièce, et tu contrôles les autres.")+(f" Ce schéma s'appelle le {nm}." if nm else ''))
    else:
        d=mat(b,me)-m0
        L=f"tu as pris {lots(tk)}" if tk else ''
        G=f"donné {lots(gv)}" if gv else ''
        W.append("Bilan : "+((L+(' et ' +G if G else ' sans rien donner') if L else 'tu as '+G if G else '')+', soit ' if L or G else '')+f"{d} point{'s' if d>1 else ''} de gain"+(" en comptant la promotion" if PROMO[0] else '')+".")
    W.append(TIP[cat][ti[cat]%len(TIP[cat])]);ti[cat]+=1
    return ' '.join(W)
PROMO=[0]
