"""La vraie raison d'une defense, lue sur l'echiquier. Remplace « Il tient comme il peut. » dans les problemes.
python3 outils/raisons.py   (depuis sources/, se relance sans risque). Sans raison verifiable, le texte est vide : l'appli n'affiche que le coup."""
import json,sys,collections
import chess
V={1:1,2:3,3:3,4:5,5:9,6:99};SON={1:'son pion',2:'son cavalier',3:'son fou',4:'sa tour',5:'sa dame',6:'son roi'}
FLOU={'Il tient comme il peut.','La défense la plus tenace.'}
def see(b,m):
    """gain net d'une prise, chacun reprenant au mieux"""
    def rec(s):
        L=[x for x in b.legal_moves if x.to_square==s and b.is_capture(x)]
        if not L:return 0
        x=min(L,key=lambda x:V[b.piece_type_at(x.from_square)]);c=V[b.piece_type_at(s)];b.push(x);v=c-rec(s);b.pop();return max(0,v)
    p=b.piece_type_at(m.to_square);c=V[p] if p else 1;b.push(m);v=c-rec(m.to_square);b.pop();return v
def mats(b):
    for m in list(b.legal_moves):
        b.push(m);k=b.is_checkmate();b.pop()
        if k:return m
def passe(b):
    """la position si l'autre camp jouait tout de suite, ou None (roi en echec)"""
    if b.is_check():return None
    c=b.copy(stack=False);c.push(chess.Move.null());return c
def promo(b):
    """une promotion que l'adversaire ne peut pas prendre"""
    for m in b.legal_moves:
        if m.promotion==5:
            b.push(m);k=any(x.to_square==m.to_square for x in b.legal_moves);b.pop()
            if not k:return m
def prises(b):
    o={}
    for m in b.legal_moves:
        if b.is_capture(m) and (b.piece_type_at(m.to_square) or 1)>1:
            v=see(b,m)
            if v>=2:o[m.to_square]=max(o.get(m.to_square,0),v)
    return o
def raison(b,m):
    """b : avant le coup m du defenseur"""
    n=b.legal_moves.count()
    if n==1:return "C'était son seul coup légal."
    a=b.copy(stack=False);a.push(m)
    if a.is_checkmate():return ''
    av=passe(b);t=b.piece_type_at(m.from_square)
    mat_av=mats(av) if av else None;mat_ap=mats(a)
    if mat_av and not mat_ap:return f"Sinon, c'était mat en {chess.square_name(mat_av.to_square)}."
    if mat_ap:
        tous=True
        for x in list(b.legal_moves):
            b.push(x);k=mats(b);b.pop()
            if not k:tous=False;break
        return "Aucun coup n'évite le mat." if tous else ''
    if av is None:return ''
    if promo(av) and not promo(a):return "Il retarde la promotion de ton pion."
    P=prises(av);Q=prises(a);meu=m.from_square in P and m.to_square not in Q
    if meu and sum(Q.values())<sum(P.values()):return f"Il sauve {SON[t]}, que tu pouvais prendre."
    for s in sorted(P,key=lambda s:-P[s]):
        if s!=m.from_square and s not in Q and a.piece_type_at(s) and a.color_at(s)==b.turn:return f"Il protège {SON[a.piece_type_at(s)]} en {chess.square_name(s)}." if a.attackers(b.turn,s)-b.attackers(b.turn,s) else ''
    if a.is_check():return "Il donne échec pour gagner un coup."
    z=passe(a)
    if z:
        k=mats(z)
        if k and not (av and mats(b)):return f"À son tour, il menace mat en {chess.square_name(k.to_square)}."
        N=prises(z);N0=prises(b);n2=[s for s in N if s not in N0 and m.to_square in z.attackers(z.turn,s)]
        if n2:
            s=max(n2,key=lambda s:N[s]);return f"Il attaque {SON[z.piece_type_at(s)].replace('sa ','ta ').replace('son ','ton ')} en {chess.square_name(s)}."
    me=not b.turn;pions=[s for s in b.pieces(1,me)]
    if t==6 and pions:
        s=max(pions,key=lambda s:chess.square_rank(s) if me else 7-chess.square_rank(s));r=chess.square_rank(s) if me else 7-chess.square_rank(s)
        if r>=3 and chess.square_distance(m.to_square,s)<chess.square_distance(m.from_square,s):return "Son roi se rapproche de ton pion."
    if t==1:
        f=chess.square_file(m.to_square);r=chess.square_rank(m.to_square);libre=not any(abs(chess.square_file(s)-f)<2 and (chess.square_rank(s)>r if b.turn else chess.square_rank(s)<r) for s in pions)
        d=7-r if b.turn else r
        if libre and d<=4:return "Son pion passé avance."+(f" Il est à {d} cases de la promotion." if d>1 else " Il est à une case de la promotion.")
    return ''
if __name__=='__main__':
    C=collections.Counter()
    for F in('../problemes.json','../problemes-2.json'):
        D=json.load(open(F))
        for p in D:
            if not p.get('s'):continue
            b=chess.Board(p['fen'])
            for i,(san,t) in enumerate(p['s']):
                try:m=b.parse_san(san)
                except ValueError:m=b.parse_san(san+'=Q')
                if i%2 and any(t.startswith(f) for f in FLOU):p['s'][i][1]=r=raison(b,m);C[r.split(' en ')[0] if r else '(rien)']+=1
                b.push(m)
        json.dump(D,open(F,'w'),ensure_ascii=False,separators=(',',':'))
    for k,v in C.most_common(40):print(v,k)
