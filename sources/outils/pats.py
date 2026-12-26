"""Choisit les vrais sauvetages par le pat dans des parties libres (CC0) : un seul coup tient la nulle, et c'est lui qui prepare le pat.
Le niveau (r) est estime : personne n'a encore note ces positions.   python3 outils/pats.py <dossier> <stockfish.js>"""
import sys,os,json,random
sys.argv=[sys.argv[0]]+sys.argv[1:]
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import types_problemes as T,chess
X=T.X;W=sys.argv[1];A=json.load(open(W+'/pat.json'))[0];random.seed(4);random.shuffle(A);e=T.Moteur();out=[];pris=set();form={}
def prise(b):
    """toutes les prises qui font pat, et le nombre de reponses"""
    n=[];
    for x in b.legal_moves:
        b.push(x);s=b.is_stalemate();b.pop()
        if s:n.append(x)
    return n
for gid,fen,av,tr,bal,elo in A:
    if len(out)>=60:break
    if gid in pris:continue
    b=chess.Board(fen);me=b.turn;S={x[0] for x in tr};r=e.ev(fen,2)
    if len(r)<2 or abs(r[0][0])>40 or r[1][0]>-220 or r[0][1] not in S:continue
    s=[];n=0;z=b.copy();ok=False
    while n<6:
        r=e.ev(z.fen(),2,300000)
        if abs(r[0][0])>40 or len(r)>1 and r[1][0]>-180:break
        m=chess.Move.from_uci(r[0][1]);sac=False;y=z.copy();y.push(m);P=prise(y);t=z.piece_type_at(m.from_square)
        s.append([z.san(m),'']);n+=1
        if y.is_stalemate():
            s[-1][1]=f"C'est pat : les {T.opp(me)} n'ont plus de coup légal, et leur roi n'est pas en échec. Partie nulle.";z=y;ok=True;break
        s[-1][1]=(f"Tu donnes {X.le(t)}, avec échec. " if y.is_check() else f"Tu donnes {X.le(t)}. " if y.is_attacked_by(not me,m.to_square) else '')+("Si l'autre prend, c'est pat.") if P else X.say(z,m,me)
        if P and (len(P)==y.legal_moves.count() or n>=1 and y.legal_moves.count()<=len(P)):ok=True;z=y;break
        a=e.ev(y.fen(),1)[0][1]
        q=y.copy();q.push_uci(a)
        if q.is_stalemate():ok=True;z=y;break
        s.append([y.san(chess.Move.from_uci(a)),X.say(y,chess.Move.from_uci(a),me)]);z=q
    if len(s)%2==0 and s:s.pop()
    if not ok or not s:continue
    k=(s[-1][0].rstrip('+#')[0],len(s));form[k]=form.get(k,0)+1
    if form[k]>10:form[k]-=1;continue
    N=len(s)//2+1;fin=z;dr=fin.is_stalemate()
    pr=[x for x in fin.legal_moves if fin.is_capture(x)] if not dr else []
    why=(f"Tu as {-bal} points de retard : en jouant normalement, tu perds. " )+(f"Mais après ton dernier coup, les {T.opp(me)} n'ont plus aucun coup légal, et leur roi n'est pas en échec : c'est pat." if dr else "Mais ton roi peut se mettre là où il n'aura plus aucune case : si l'autre prend ce qui te reste, c'est pat." if s[-1][0][0]=='K' else "Mais ton roi n'a déjà plus de case. Il te reste un seul pion libre : tu t'en débarrasses, et si on le prend, tu n'as plus aucun coup légal. C'est pat." if s[-1][0][0] in 'abcdefgh' else "Mais ton roi n'a plus de case. Tu donnes ta dernière pièce libre : si on la prend, tu n'as plus aucun coup légal, et c'est pat.")+" Quand tout semble perdu, compte tes coups légaux : moins tu en as, plus le pat est proche."
    h='t'+format(T.zlib.crc32(T.cle(fen).encode()),'08x')
    pris.add(gid);out.append(dict(id=h,c='pat',fen=fen,r=min(2300,(1250 if '+' in s[0][0] else 1500)+180*(N-1)+(150 if N==1 and '+' not in s[0][0] else 0)+random.randrange(0,120)),th='Partie nulle par le pat',s=s,why=why,court="Plus aucun coup légal : c'est pat, donc nulle." if dr else "Si l'autre prend, tu n'as plus aucun coup légal : c'est pat.",l=av[:4]))
    if len(out)%5==0:print(len(out),flush=True)
json.dump(out,open(W+'/sortie-pat.json','w'),ensure_ascii=False);print(len(out),form)
for p in out[:6]:print(json.dumps(p,ensure_ascii=False))
