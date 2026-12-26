"""Ton roi seul contre roi et pion : les positions ou un seul coup garde la nulle, et ou la defense finit par un pat. Tout est calcule (table complete).
python3 outils/pats_roi.py <dossier>"""
import sys,json,random,chess,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
W=sys.argv[1];random.seed(5)
KA=[list(chess.SquareSet(chess.BB_KING_ATTACKS[s])) for s in range(64)]
KS=[set(x) for x in KA]
# blancs : roi K, pion P. noirs : roi k. gagne = dame a venir sans prise
def pa(p):return {x for x in chess.SquareSet(chess.BB_PAWN_ATTACKS[1][p])}
PA=[pa(p) for p in range(64)]
win=set() # (tour blanc?,K,P,k)
ST=[(K,P,k) for P in range(8,56) for K in range(64) for k in range(64) if K!=P and k!=P and K!=k and k not in KS[K]]
def blancs(K,P,k):
    for t in KA[K]:
        if t!=P and t!=k and t not in KS[k]:yield('K',t,P)
    n=P+8
    if n<64 and n!=K and n!=k:
        yield('P',K,n)
        if P<16 and P+16 not in(K,k):yield('P',K,P+16)
def promo(K,n,k):
    """la dame arrive : gagne si elle n'est pas prise et que ce n'est pas pat"""
    if n in KS[k] and n not in KS[K]:return False
    for pc in 'qr':
        b=chess.Board(None);b.set_piece_at(K,chess.Piece(6,True));b.set_piece_at(k,chess.Piece(6,False));b.set_piece_at(n,chess.Piece(5 if pc=='q' else 4,True));b.turn=False
        if b.is_checkmate() or(not b.is_stalemate() and any(True for _ in b.legal_moves)):return True
    return False
PR={}
def noirs(K,P,k):
    for t in KA[k]:
        if t==P and P not in KS[K]:yield None;continue
        if t!=P and t not in KS[K] and t not in PA[P] and t!=K:yield t
ch=1
while ch:
    ch=0
    for K,P,k in ST:
        if (1,K,P,k) not in win and k not in PA[P]:
            for a,K2,P2 in blancs(K,P,k):
                if a=='P' and P2>55:
                    q=(K,P2,k)
                    if q not in PR:PR[q]=promo(*q)
                    if PR[q]:win.add((1,K,P,k));ch+=1;break
                elif (0,K2,P2,k) in win:win.add((1,K,P,k));ch+=1;break
        if (0,K,P,k) not in win:
            M=list(noirs(K,P,k))
            if M and all(t is not None and (1,K,P,t) in win for t in M):win.add((0,K,P,k));ch+=1
print(len(win))
def bons(K,P,k):return [t for t in noirs(K,P,k) if t is None or (1,K,P,t) not in win]
from functools import lru_cache
@lru_cache(None)
def ligne(K,P,k,n):
    """suite qui finit par un pat, chaque coup noir etant le seul bon"""
    B=bons(K,P,k);M=list(noirs(K,P,k))
    if not M:
        return () if k not in PA[P] and P<56 else None
    if n==0 or len(B)!=1 or B[0] is None or(len(M)==1 and n==9):return None
    t=B[0];best=None
    for a,K2,P2 in blancs(K,P,t):
        if P2>55:continue
        r=ligne(K2,P2,t,n-1)
        if r is not None:
            c=((t,(a,K2,P2)),)+r
            if best is None or len(c)>len(best):best=c
    return best
import types_problemes as T
O=[];vu={}
L=ST[:];random.shuffle(L)
for K,P,k in L:
    if (0,K,P,k) in win or k in PA[P] or P<24:continue
    if len(list(noirs(K,P,k)))<3:continue
    c=ligne(K,P,k,6)
    if not c or not 2<=len(c)<=6 or vu.get(len(c),0)>=4:continue
    b=chess.Board(None);b.set_piece_at(K,chess.Piece(6,True));b.set_piece_at(P,chess.Piece(1,True));b.set_piece_at(k,chess.Piece(6,False));b.turn=False
    if not b.is_valid():continue
    f=chess.square_file(P)
    vu[len(c)]=vu.get(len(c),0)+1;mir=random.random()<.5
    b.fullmove_number=60;s=[];z=b.copy();ko=0
    for i,(t,(a,K2,P2)) in enumerate(c):
        m=chess.Move(z.king(False),t);en_face=chess.square_distance(t,K)==2 and (chess.square_file(t)==chess.square_file(K));K=K2 if a=='K' else K
        s.append([z.san(m),"Ton roi se place juste en face du roi adverse : c'est l'opposition." if en_face else "Ton roi reste devant le pion." if chess.square_file(t)==f else "Le seul coup qui tient la nulle."]);z.push(m)
        w=chess.Move(z.king(True),K2) if a=='K' else chess.Move(z.pieces(1,True).pop(),P2);s.append([z.san(w),"Le pion avance." if a=='P' else "Le roi blanc essaie de passer."]);z.push(w)
    assert z.is_stalemate(),z.fen()
    s[-1][1]="Le roi garde son pion, mais tu n'as plus aucun coup légal : pat !" if s[-1][0][0]=='K' else "Le pion avance, et tu n'as plus aucun coup légal : pat !"
    O.append(dict(id='tr%d'%len(O),c='pat',fen=b.fen(),r=900+140*len(c),th='Partie nulle par le pat',s=s,why="Ton roi est seul contre un roi et un pion. Reste devant le pion, et quand les deux rois se font face, c'est à l'autre de céder. À la fin, le pion arrive juste devant la dernière rangée, ton roi n'a plus de case et n'est pas en échec : c'est pat, partie nulle.",court="Reste devant le pion : à la fin, c'est pat."))
json.dump(O,open(W+'/sortie-patroi.json','w'),ensure_ascii=False);print(len(O),vu)
for p in O[::4]:print(p['fen'],' '.join(x[0] for x in p['s']))
