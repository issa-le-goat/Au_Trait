"""Ajoute des problemes (400 a 900 par defaut) a problemes.json, depuis la base ouverte de Lichess (CC0).

    python3 outils/ajouter_faciles.py <lichess_db_puzzle.csv[.zst]> [nombre] [niveau min] [niveau max]

Aucune position n'est inventee. Chaque solution est rejouee, et le premier coup doit etre le seul bon :
un seul mat possible pour les mats, et la garantie de Lichess (un seul coup gagnant) pour les autres.
La verification avec chess.js est dans outils/verifier.js."""
import sys,csv,io,json,collections,random
import chess
sys.path.insert(0,'outils')
import explications as X
src,want=sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 240
BA,HA=[int(x) for x in (sys.argv[3:5] or (400,900))]
J='../problemes.json';D=json.load(open(J));have={p.get('id') for p in D+json.load(open('../problemes-2.json'))};place={p['fen'].split()[0] for p in D+json.load(open('../problemes-2.json')) if p.get('fen')}
if src.endswith('.zst'):
    import zstandard
    f=io.TextIOWrapper(zstandard.ZstdDecompressor().stream_reader(open(src,'rb')),encoding='utf-8')
else:f=open(src)
R=[r for r in csv.DictReader(f) if BA<=int(r['Rating'])<HA and r['PuzzleId'] not in have and int(r.get('Popularity') or 90)>=(85 if 'mate' in r['Themes'].split() else 60) and int(r.get('RatingDeviation') or 80)<=(95 if 'mate' in r['Themes'].split() else 130) and int(r.get('NbPlays') or 1000)>=(300 if 'mate' in r['Themes'].split() else 60) and len(r['Moves'].split())<=6]
random.seed(11);random.shuffle(R);print(len(R),'candidats')
K={'mats':['mateIn1','mateIn2'],'fourchettes':['fork'],'avantage':['hangingPiece','trappedPiece'],'enfilades':['skewer'],'clouages':['pin'],'decouvertes':['discoveredAttack','doubleCheck'],'promotion':['promotion']}
T={'fourchettes':'Fourchette','clouages':'Clouage','enfilades':'Enfilade','decouvertes':'Découverte','avantage':"Prise d'avantage",'promotion':'Promotion'}
part={'mats':.5,'fourchettes':.25,'avantage':.25,'promotion':.12,'enfilades':.12,'decouvertes':.1,'clouages':.1}
# le reste en premier, les mats completent : la base en contient surtout
bande=max(1,want//max(1,(HA-BA)//100));cnt=collections.Counter();out=[]
def mats1(b):
    n=0
    for m in b.legal_moves:
        b.push(m);n+=b.is_checkmate();b.pop()
    return n
def essaie(r,c):
    th=r['Themes'].split();mv=r['Moves'].split();n=len(mv)//2
    if c!='mats' and ('mate' in th or 'equality' in th):return
    b=chess.Board(r['FEN']);b.push_uci(mv[0]);d0=b.copy()
    if c=='mats':
        z=b.copy()
        for i,m in enumerate(mv[1:]):
            if i==len(mv)-2 and mats1(z)!=1:return
            if i==0 and n==2 and mats1(z):return
            z.push_uci(m)
        if not z.is_checkmate():return
    if d0.fen().split()[0] in place:return
    e,me,ps,s,mot,tk,gv,m0,first,pr=X.build(r)
    if c in('fourchettes','enfilades','clouages','decouvertes') and c not in mot:return
    X.PROMO[0]=pr
    if c=='promotion' and not pr:return
    if c!='promotion' and pr:return
    if not e.is_checkmate():
        d=X.mat(e,me)-m0
        if d<(1 if c=='promotion' else 2) or -X.q(e)<X.mat(e,me):return
    return dict(id=r['PuzzleId'],c=c,fen=d0.fen(),r=int(r['Rating']),th=f'Mat en {n}' if c=='mats' else T[c],s=s,why=X.why(c,e,me,mot,tk,gv,m0,th),l=mv[0][:4])
pris=set()
for tour,sans in((1,1),(4,1),(1,0),(9,0)):
    for r in R:
        if len(out)>=want:break
        a=int(r['Rating'])//100
        if r['PuzzleId'] in pris or cnt[a]>=bande:continue
        for c,ks in K.items():
            if sans and c=='mats':continue
            if not any(k in r['Themes'].split() for k in ks) or cnt[a,c]>=max(1,part[c]*bande*tour):continue
            p=essaie(r,c)
            if p:out.append(p);pris.add(p['id']);cnt[a]+=1;cnt[a,c]+=1;break
out.sort(key=lambda p:p['r'])
print(len(out),'ajoutes',collections.Counter(p['c'] for p in out),{k*100:v for k,v in cnt.items() if isinstance(k,int)})
json.dump(D+out,open(J,'w'),ensure_ascii=False,separators=(',',':'))
