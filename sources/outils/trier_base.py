# Lit deux depots publics tires de la base ouverte de Lichess (CC0) : lichess-puzzle-extractor et lichess-combined-puzzle-game-db
import zipfile,struct,csv,sys,json,collections,multiprocessing as mp
import chess
Z='/home/claude/src2/lichess-puzzle-extractor/puzzles.zip'
def lire(n):
    b=zipfile.ZipFile(Z).read(n);k=struct.unpack('<I',b[:4])[0];i=4
    for _ in range(k):
        r,l=struct.unpack('<HB',b[i:i+3]);i+=3;f=b[i:i+l].decode();i+=l;m=b[i];i+=1;yield r,f,b[i:i+m].decode();i+=m
def job(n):
    th,ti=n.split('/');out=collections.defaultdict(list);tot=0
    for r,f,m in lire(n):
        tot+=1;mv=m.split();np=len(mv);bd=f.split()[0];sb=f.split()[1]=='w' # trait adverse, donc je suis l'autre camp
        me=not sb  # True: blancs
        mine=[c for c in bd if c.isalpha() and c.isupper()==me];his=[c for c in bd if c.isalpha() and c.isupper()!=me]
        nb=sum(c.upper() in 'NBRQ' for c in mine)
        row=(r,f,m,th)
        if np>=16:out['long'].append(row)
        if th=='underPromotion':out['sous'].append(row)
        if th=='zugzwang':out['zug'].append(row)
        if nb==0 and any(len(x)>4 for x in mv[1::2]):out['pions'].append(row)
        if th in('quietMove','clearance','interference','intermezzo','xRayAttack') and 8<=np<=14:out['sch'].append(row)
        if th in('sacrifice','attraction','clearance','interference','deflection','mateIn4','mateIn5','mateIn3') and r>=1700 and 4<=np<=12:out['bri'].append(row)
        if nb<=2 and len(his)>len(mine)-1 and np>=4:
            b=chess.Board(f)
            for x in mv:b.push_uci(x)
            ok=b.is_stalemate()
            if not ok and not b.is_checkmate():
                for x in b.legal_moves:
                    if b.is_capture(x) or b.is_check():
                        b.push(x);s=b.is_stalemate();b.pop()
                        if s:ok=True;break
            if ok:out['pat'].append(row)
    return n,tot,dict(out)
if __name__=='__main__':
    N=[i.filename for i in zipfile.ZipFile(Z).infolist() if i.filename.endswith('.bin') and 'reserve' not in i.filename]
    A=collections.defaultdict(list);T=0
    with mp.Pool(2) as p:
        for n,t,o in p.imap_unordered(job,N):
            T+=t
            for k,v in o.items():A[k]+=v
    print(T,{k:len(v) for k,v in A.items()})
    json.dump(A,open('cand.json','w'))
