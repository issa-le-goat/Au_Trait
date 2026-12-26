# Lit deux depots publics tires de la base ouverte de Lichess (CC0) : lichess-puzzle-extractor et lichess-combined-puzzle-game-db
import bz2,json,chess,collections,multiprocessing as mp,sys,csv
sys.path.insert(0,'.')
from trier_base import lire,Z
import zipfile
def truc(b):
    """coups du camp au trait qui preparent un pat : apres m, une prise adverse laisse le camp sans coup"""
    me=b.turn
    if chess.popcount(b.occupied_co[me]&~b.pawns&~b.kings)>2:return []
    o=[]
    for m in b.legal_moves:
        b.push(m);ok=None
        if b.is_stalemate():ok='direct'
        else:
            for x in b.legal_moves:
                if b.is_capture(x):
                    b.push(x)
                    if b.is_stalemate():ok='prise'
                    b.pop()
                    if ok:break
        b.pop()
        if ok:o.append((m.uci(),ok))
    return o
V={1:1,2:3,3:3,4:5,5:9,6:0}
def bal(b):return sum(V[t]*(chess.popcount(b.pieces_mask(t,b.turn))-chess.popcount(b.pieces_mask(t,not b.turn))) for t in V)
def partie(l):
    d=json.loads(l);g=d['game'];r=[]
    b=chess.Board();mv=g.get('moves','').split()
    for i,s in enumerate(mv):
        try:b.push_san(s)
        except Exception:break
        if i<50:continue
        if bal(b)<=-2:
            t=truc(b)
            if t:r.append((g['id'],b.fen(),b.peek().uci(),t,bal(b),max(int(g['players'][c].get('rating',0)) for c in('white','black'))))
    return r
def zj(n):
    o=[]
    for r,f,m in lire(n):
        b=chess.Board(f);M=m.split()
        for i,x in enumerate(M):
            b.push_uci(x)
            if i%2==0 and bal(b)<=0 and (t:=[q for q in truc(b) if i+1<len(M) and q[0]==M[i+1]]):o.append((r,f,m,n,i+1,t));break
    return o
if __name__=='__main__':
    with mp.Pool(2) as p:
        A=[]
        for r in p.imap_unordered(partie,bz2.open('/home/claude/src2/lichess-combined-puzzle-game-db/combined_puzzle_db_first_50k.ndjson.bz2','rt'),200):A+=r
        print('parties',len(A),len({x[0] for x in A}),flush=True);json.dump([A,[]],open('pat.json','w'));sys.exit()
        N=[i.filename for i in zipfile.ZipFile(Z).infolist() if i.filename.endswith('.bin') and 'reserve' not in i.filename and any(k in i.filename for k in('ndgame','defens','unclass','sacri','hang','defl','attrac','zug','quiet','under','exposed'))]
        B=[]
        for r in p.imap_unordered(zj,N):B+=r
        print('base',len(B),B[:3])
    json.dump([A,B],open('pat.json','w'))
