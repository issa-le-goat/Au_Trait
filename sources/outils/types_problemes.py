"""Fabrique problemes-2.json : les types demandes en plus (zugzwang, coups brillants, sous-promotions, pat, huit coups et plus,
roi et pions, pieges d'ouverture, schemas de pensee) et de quoi nourrir le mode Non-stop.

    python3 outils/types_problemes.py <dossier de travail> <stockfish.js>

Le dossier contient cand.json (outils/trier_base.py), pat.json (outils/chercher_pats.py) et a.csv (extrait de la base ouverte de Lichess, CC0).
Aucune position n'est inventee. Chaque coup de chaque solution est rejoue, puis controle par Stockfish : il doit etre le meilleur, et loin devant le deuxieme."""
import sys,json,csv,random,collections,subprocess,threading,math,zlib,os,re
import chess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import explications as X
W,SF=(sys.argv[1:3]+[""])[:2];random.seed(8);NB=int(os.environ.get('NOEUDS',160000))
D=json.load(open('../problemes.json'));cle=lambda f:' '.join(f.split()[:2]);vus={cle(p['fen']) for p in D};ids={p['id'] for p in D}
gain=lambda s:2/(1+math.exp(-.00368208*s))-1
class Moteur:
    def __init__(s):
        s.p=subprocess.Popen(['node',SF],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,bufsize=1);s.d('uci','setoption name Hash value 32','isready');s.att('readyok')
    def d(s,*l):s.p.stdin.write('\n'.join(l)+'\n');s.p.stdin.flush()
    def att(s,m):
        r=[]
        for l in s.p.stdout:
            if l.startswith(m):return r
            r.append(l)
    def ev(s,fen,n=2,nd=NB,sm=None):
        s.d(f'setoption name MultiPV value {n}','position fen '+fen,f'go nodes {nd}'+(' searchmoves '+sm if sm else ''));o={}
        for l in s.att('bestmove'):
            w=l.split()
            if 'multipv' in w and 'pv' in w and 'lowerbound' not in w and 'upperbound' not in w:
                i=w.index('score');v=int(w[i+2]);o[int(w[w.index('multipv')+1])]=(v if w[i+1]=='cp' else (10000-abs(v))*(1 if v>0 else -1),w[w.index('pv')+1])
        return [o[k] for k in sorted(o)]
FAM={'Sicilian_Defense':('la défense sicilienne','b'),'Italian_Game':("la partie italienne",'w'),'Giuoco_Piano':("la partie italienne",'w'),'French_Defense':('la défense française','b'),'Queens_Gambit_Declined':('le gambit dame','w'),'Queens_Gambit_Accepted':('le gambit dame','w'),'Caro-Kann_Defense':('la défense Caro-Kann','b'),'Scandinavian_Defense':('la défense scandinave','b'),'Ruy_Lopez':('la partie espagnole','w'),'English_Opening':("l'ouverture anglaise",'w'),'Philidor_Defense':('la défense Philidor','b'),'Scotch_Game':('la partie écossaise','w'),'Russian_Game':('la défense russe','b'),'Kings_Gambit_Accepted':('le gambit du roi','w'),'Kings_Gambit':('le gambit du roi','w'),'Kings_Gambit_Declined':('le gambit du roi','w'),'Bishops_Opening':("l'ouverture du fou",'w'),'Slav_Defense':('la défense slave','b'),'Alekhine_Defense':('la défense Alekhine','b'),'Pirc_Defense':('la défense Pirc','b'),'Modern_Defense':('la défense moderne','b'),'Kings_Indian_Defense':('la défense est-indienne','b'),'Vienna_Game':('la partie viennoise','w'),'Bird_Opening':("l'ouverture Bird",'w'),'Englund_Gambit_Complex':('le gambit Englund','b'),'Englund_Gambit':('le gambit Englund','b'),'Benoni_Defense':('la défense Benoni','b'),'Ponziani_Opening':("l'ouverture Ponziani",'w'),'Nimzo-Larsen_Attack':("l'attaque Larsen",'w'),'Danish_Gambit':('le gambit danois','w'),'Danish_Gambit_Accepted':('le gambit danois','w'),'Center_Game':('la partie du centre','w'),'Dutch_Defense':('la défense hollandaise','b'),'Elephant_Gambit':("le gambit de l'éléphant",'b'),'Semi-Slav_Defense':('la défense semi-slave','b'),'Grunfeld_Defense':('la défense Grünfeld','b'),'Nimzowitsch_Defense':('la défense Nimzowitsch','b'),'Owen_Defense':('la défense Owen','b'),'Blackmar-Diemer_Gambit':('le gambit Blackmar-Diemer','w'),'Four_Knights_Game':('la partie des quatre cavaliers','w'),'Trompowsky_Attack':("l'attaque Trompowsky",'w'),'Benko_Gambit':('le gambit Benko','b'),'Tarrasch_Defense':('la défense Tarrasch','b')}
SCH={'quietMove':('Le coup calme',"Tu trouves une menace, sans échec ni prise.","Quand les échecs ne mènent à rien, demande-toi : quel coup tranquille crée une menace qu'on ne peut plus parer ?"),
'clearance':('Le dégagement',"Tu libères une case ou une ligne pour une autre pièce.","Le schéma : « si seulement cette case était libre ». Repère la pièce à toi qui gêne, et fais-la partir avec une menace."),
'interference':("L'interception","Tu coupes la ligne entre deux pièces adverses.","Le schéma : deux pièces adverses se protègent de loin. Cherche la case entre elles, et pose une pièce dessus."),
'intermezzo':('Le coup intermédiaire',"Avant de reprendre, tu glisses un coup plus fort.","Le schéma : avant de reprendre, arrête-toi une seconde. Un échec ou une menace jouée d'abord change souvent tout."),
'xRayAttack':('Le rayon X',"Ta pièce agit à travers une pièce adverse.","Le schéma : regarde ce qu'il y a derrière la première pièce. Une tour ou une dame défend et attaque aussi à travers elle.")}
f2=lambda b,m:X.NM[b.piece_type_at(m.from_square)]
def suite(fen,mv):
    b=chess.Board(fen);o=[]
    for x in mv:o.append(b.copy());b.push_uci(x)
    return o,b
def uniq(e,fen,mv,nul=False,marge=.3):
    """chaque coup a trouver est le meilleur, nettement"""
    B,fin=suite(fen,mv)
    for i in range(1,len(mv),2):
        b=B[i];m=chess.Move.from_uci(mv[i]);z=b.copy();z.push(m)
        if z.is_checkmate():continue
        if b.legal_moves.count()==1:continue
        r=e.ev(b.fen())
        if not r or r[0][1]!=mv[i]:return None
        if nul:
            if abs(r[0][0])>60 or (len(r)>1 and r[1][0]>-250):return None
        else:
            if r[0][0]<150 or (len(r)>1 and gain(r[0][0])-gain(r[1][0])<marge):return None
    return True
def fiche(c,r,fen,mv,th,why,court,pid=None,src=''):
    b=chess.Board(fen);b.push_uci(mv[0]);me=b.turn;d0=b.fen();s=[]
    for x in mv[1:]:
        m=chess.Move.from_uci(x);t=X.say(b,m,me);s.append([b.san(m),t]);b.push(m)
    h=pid or 'x'+format(zlib.crc32(cle(d0).encode()),'08x')
    return dict(id=h,c=c,fen=d0,r=r,th=th,s=s,why=why,court=court,l=mv[0][:4])
opp=lambda me:'noirs' if me else 'blancs'
def bilan(fen,mv):
    B,b=suite(fen,mv);me=B[1].turn
    if b.is_checkmate():return "À la fin, c'est mat."
    d=X.mat(b,me)-X.mat(B[1],me);return f"À la fin, tu as gagné {d} point{'s' if d>1 else ''}." if d>0 else "À la fin, l'avantage est décisif."
def zug(e,x):
    r,f,m,_=x;mv=m.split();B,b=suite(f,mv);me=B[1].turn
    for i in range(2,len(mv)+1,2):
        z=B[i] if i<len(mv) else b
        if B[i-1].is_capture(chess.Move.from_uci(mv[i-1])):continue
        if z.is_check() or z.is_game_over():continue
        v=e.ev(z.fen(),1);
        if not v or -v[0][0]<250:continue
        n=z.copy();n.push(chess.Move.null())
        if n.is_check() or not n.is_valid():continue
        p=e.ev(n.fen(),1)
        if p and p[0][0]<=130 and gain(-v[0][0])-gain(p[0][0])>=.45:
            if not uniq(e,f,mv):return None
            nb=z.legal_moves.count();k=B[i-1].san(chess.Move.from_uci(mv[i-1]));O=opp(me)
            return fiche('zugzwang',r,f,mv,'Zugzwang',f"Après {X_fr(k)}, tu ne menaces presque rien. Mais les {O} doivent jouer, et {'leur seul coup légal abîme' if nb==1 else f'leurs {nb} coups légaux abîment tous'} la position. S'ils pouvaient passer leur tour, ils tiendraient. {bilan(f,mv)} En finale, pose-toi la question : « et si c'était à lui de jouer ? »",f"Zugzwang : les {O} doivent jouer, et tout coup est mauvais.")
X_fr=lambda s:s.translate(str.maketrans({'K':'R','Q':'D','R':'T','B':'F','N':'C'}))
def bri(e,x):
    r,f,m,th=x;mv=m.split();B,b=suite(f,mv);z=B[1];me=z.turn;c=chess.Move.from_uci(mv[1]);t=z.piece_type_at(c.from_square)
    if t in(1,6) or z.is_check() and z.legal_moves.count()<3:return
    a=z.copy();a.push(c);pris=X.V[z.piece_type_at(c.to_square)] if z.piece_type_at(c.to_square) else 0
    if X.V[t]-pris<2:return
    if not any(y.to_square==c.to_square for y in a.legal_moves):return
    ap=-X.q(a);
    if ap-X.mat(z,me)>-2:return
    if not uniq(e,f,mv):return
    N=X.un(t)
    acc=mv[2][2:4]==mv[1][2:4]
    return fiche('brillants',r,f,mv,'Coup brillant',f"{X.cap(N)} en cadeau en {mv[1][2:4]}, et c'est pourtant le meilleur coup, loin devant les autres. {('Si les '+opp(me)+' la prennent' if t in X.FEM else 'Si les '+opp(me)+' le prennent')+', la suite est forcée.' if acc else 'Les '+opp(me)+' ne la prennent même pas : cela ne les sauverait pas.' if t in X.FEM else 'Les '+opp(me)+' ne le prennent même pas : cela ne les sauverait pas.'} {bilan(f,mv)} Pour trouver ce genre de coup, regarde les échecs et les menaces sans compter les points tout de suite.",f"Tu donnes {N}, et la position s'écroule.")
def sous(e,x):
    r,f,m,_=x;mv=m.split();B,b=suite(f,mv);me=B[1].turn
    J=[i for i in range(1,len(mv),2) if len(mv[i])>4 and mv[i][4]!='q']
    if not J or not uniq(e,f,mv,marge=.25):return
    i=J[0];z=B[i];q=z.copy();q.push_uci(mv[i][:4]+'q');nm=X.un(chess.Move.from_uci(mv[i]).promotion);a=z.copy();a.push_uci(mv[i])
    if q.is_stalemate():pq="Une dame ferait pat : partie nulle."
    else:
        v=e.ev(z.fen(),1,NB,mv[i][:4]+'q')
        if not v:return
        w=e.ev(z.fen(),1,NB,mv[i])
        if gain(w[0][0])-gain(v[0][0])<.25:return
        F=X.fork(a,chess.parse_square(mv[i][2:4]))
        pq=(f"Avec {X.le(chess.Move.from_uci(mv[i]).promotion)}, tu "+("donnes échec tout de suite" if a.is_check() else "gardes la bonne menace")+(", et tu attaques "+X.lst([X.at(a,y) for y in F[:3] if a.piece_type_at(y)!=6]) if len([y for y in F if a.piece_type_at(y)!=6]) else '')+". Une dame ne ferait pas mieux : "+("la partie serait nulle, ou presque." if v[0][0]>-120 else "tu serais perdant."))
        if v[0][0]>=120:pq=pq.split(' Une dame')[0]+" Une dame gagnerait beaucoup moins."
    return fiche('sousprom',r,f,mv,'Sous-promotion',f"Ici, il faut choisir {nm}, pas une dame. {pq} {bilan(f,mv)} Avant de promouvoir, regarde toujours si le roi adverse garde une case.",f"Tu prends {nm} : une dame {'ferait pat' if q.is_stalemate() else 'serait moins forte'}.")
def lon(e,x):
    r,f,m,_=x;mv=m.split();n=len(mv)//2
    if n<8 or not uniq(e,f,mv,marge=.2):return
    B,b=suite(f,mv);ch=sum(B[i+1].is_check() if i+1<len(B) else b.is_check() for i in range(1,len(mv),2))
    return fiche('marathon',r,f,mv,f'{n} coups à trouver',f"{n} coups d'affilée, et chaque fois un seul est bon. "+(f"{ch} fois sur {n}, c'est un échec : c'est ce qui rend le calcul possible. " if ch*2>=n else "Il y a peu d'échecs : il faut trouver un plan, pas seulement des coups forcés. ")+bilan(f,mv)+" Ne cherche pas tout d'un coup : trouve le but, puis calcule par tranches de trois coups.",f"{n} coups précis, un par un, jusqu'au gain.")
def pio(e,x):
    r,f,m,_=x;mv=m.split();B,b=suite(f,mv);me=B[1].turn
    if chess.popcount(B[1].occupied)>9 or len(mv)<6 or not uniq(e,f,mv,marge=.3):return
    h=collections.Counter(p.piece_type for p in B[1].piece_map().values() if p.color!=me);A=X.lots([t for t in(2,3,4,5) for _ in range(h[t])]) if any(h[t] for t in(2,3,4,5)) else ''
    k=sum(B[i].piece_type_at(chess.Move.from_uci(mv[i]).from_square)==6 for i in range(1,len(mv),2));q=[y for y in mv[1::2] if len(y)>4][0]
    return fiche('pions',r,f,mv,'Roi et pions',f"Tu n'as que ton roi et tes pions{', contre '+A if A else ''}. "+(f"Ton roi joue {k} coup{'s' if k>1 else ''} sur {len(mv)//2} : il ouvre le chemin, puis le pion passe. " if k else "Le pion court, et chaque coup compte : un temps perdu et il est rattrapé. ")+f"Il se transforme en {q[2:4]}. Compte toujours les coups qui restent au pion, et ceux du roi adverse pour le rattraper.","Le roi ouvre le chemin, et le pion devient dame." if k else "Le pion arrive juste à temps.")
def sch(e,x):
    r,f,m,th=x;mv=m.split()
    if not uniq(e,f,mv):return
    n,c,w=SCH[th];return fiche('schemas',r,f,mv,n,f"{w} Ici, le raisonnement tient {len(mv)//2} coups. {bilan(f,mv)}",c)
def pie(e,x):
    r,f,m,fam,pid=x;mv=m.split();nom,cote=FAM[fam];B,b=suite(f,mv);me='w' if B[1].turn else 'b';ct=me!=cote
    if not uniq(e,f,mv):return
    n=B[1].fullmove_number;de=re.sub(r'^le ','du ',re.sub(r"^(la|l')",lambda q:'de '+q[1],nom))
    return fiche('pieges',r,f,mv,('Contre ' if ct else 'Piège ')+(nom if ct else de),f"On est au coup {n}, dans {nom}. {'Ton adversaire vient de se tromper dans sa propre ouverture' if ct else 'Ton adversaire a mal répondu à ton ouverture'}. {bilan(f,mv)} En début de partie, après chaque coup adverse, vérifie ton roi, f7 ou f2, puis les pièces sans défense.",f"Une faute au coup {n-1 if me=='w' else n}, et tu la punis tout de suite.",pid)
def pat(e,x):
    r,f,m=x;mv=m.split();B,b=suite(f,mv);z=B[1];me=z.turn
    if not uniq(e,f,mv,True):return
    dr=b.is_stalemate();mm=mv[-1]
    return fiche('pat',r,f,mv,'Partie nulle par le pat',(f"Tu as {-X.mat(z,me)} points de retard : impossible de gagner. " if X.mat(z,me)<-1 else "La position est perdue en jouant normalement. ")+(f"Mais après ton dernier coup, les {opp(me)} n'ont plus aucun coup légal : c'est pat." if dr and b.turn!=me else "Mais ton roi n'a plus de case, et tes pions sont bloqués. Tu donnes ta dernière pièce libre : si on la prend, tu n'as plus aucun coup légal, et c'est pat.")+" Quand tout est perdu, compte tes coups légaux : moins tu en as, plus le pat est proche.","Tu donnes ta dernière pièce libre : la prendre, c'est faire pat." if not(dr and b.turn!=me) else "Plus aucun coup légal : c'est pat, donc nulle.")
KO={'mats':['mateIn2','mateIn3','mateIn4'],'fourchettes':['fork'],'avantage':['trappedPiece','intermezzo','defensiveMove','quietMove','hangingPiece'],'enfilades':['skewer'],'clouages':['pin'],'decouvertes':['discoveredAttack','doubleCheck'],'promotion':['promotion'],'echanges':['capturingDefender','deflection','attraction']}
TH={'fourchettes':'Fourchette','clouages':'Clouage','enfilades':'Enfilade','decouvertes':'Découverte','avantage':"Prise d'avantage",'promotion':'Promotion','echanges':'Échange'}
VR=threading.Lock();CO=collections.Counter()
def ordi(e,x):
    r,f,m,row=x;mv=m.split();th=row['Themes'].split();n=len(mv)//2
    with VR:
        C=sorted((c for c in KO if any(k in th for k in KO[c])),key=lambda c:CO[c])
        if not C or 'equality' in th:return
        b,me,ps,s,mot,tk,gv,m0,first,pr=X.build(row);X.PROMO[0]=pr;mat=b.is_checkmate();c=None
        for q in C:
            if (q=='mats')!=mat:continue
            if q in('fourchettes','enfilades','clouages','decouvertes') and q not in mot:continue
            if (q=='promotion')!=bool(pr):continue
            c=q;break
        if not c or (not mat and (X.mat(b,me)-m0<1 or -X.q(b)<X.mat(b,me))):return
        w=X.why(c,b,me,mot,tk,gv,m0,th)
    if not uniq(e,f,mv,marge=.25):return
    CO[c]+=1
    p=fiche(c,r,f,mv,f'Mat en {n}' if c=='mats' else TH[c],w,'',row['PuzzleId']);p['s']=s;return p
def strat(L,bornes,n,prix=lambda x:0):
    """melange, puis prend tour a tour dans chaque tranche de niveau"""
    T=[[x for x in L if a<=x[0]<z] for a,z in bornes]
    for t in T:random.shuffle(t);t.sort(key=prix)
    o=[]
    while any(T):
        for t in T:
            if t:o.append(t.pop(0))
    return o
def main():
    C=json.load(open(W+'/cand.json'));R=list(csv.DictReader(open(W+'/a.csv')));Pt=json.load(open(W+'/pat-cand.json'))
    bon=[r for r in R if int(r['Popularity'])>=85 and int(r['NbPlays'])>=200 and int(r['RatingDeviation'])<=95]
    pg=[(int(r['Rating']),r['FEN'],r['Moves'],r['OpeningFamily'],r['PuzzleId']) for r in R if 'opening' in r['Themes'] and r['OpeningFamily'] in FAM and int(r['Popularity'])>=80 and int(r['NbPlays'])>=100 and len(r['Moves'].split())>=4]
    app={'Sicilian_Defense','Italian_Game','French_Defense','Caro-Kann_Defense','Scandinavian_Defense','Ruy_Lopez','Scotch_Game','Queens_Gambit_Declined','Queens_Gambit_Accepted','Kings_Indian_Defense'}
    cf=collections.Counter()
    def rang(x):cf[x[3]]+=1;return cf[x[3]]//(3 if x[3] in app else 1)
    H=lambda a,b,p=200:[(k,k+p) for k in range(a,b,p)]
    TR=[('zugzwang',zug,strat([x for x in C['zug'] if len(x[2].split())>=6],H(1300,2700),0),100),('brillants',bri,strat(C['bri'],H(1700,2900),0),120),('sousprom',sous,strat(C['sous'],H(1300,2900),0),70),('marathon',lon,strat(C['long'],H(1300,2900),0,lambda x:-min(12,len(x[2].split())//2)*(random.random()<.4)),70),('pions',pio,strat(C['pions'],H(1300,2500),0),90),('schemas',sch,strat([x for x in C['sch']],H(1500,2700),0),110),('pieges',pie,strat(pg,H(700,2300),0,rang),130),('pat',pat,Pt,60),('ordi',ordi,strat([(int(r['Rating']),r['FEN'],r['Moves'],r) for r in bon],H(900,2700),0),440),('facile',ordi,strat([(int(r['Rating']),r['FEN'],r['Moves'],r) for r in R if 400<=int(r['Rating'])<950 and int(r['Popularity'])>=80 and int(r['NbPlays'])>=100 and 'mate' not in r['Themes']],[(k,k+100) for k in range(400,950,100)],0),160)]
    sel=os.environ.get('SEULS');out=collections.defaultdict(list);L=threading.Lock()
    TR=[t for t in TR if not sel or t[0] in sel.split(',')]
    file=[(n,fn,x,q) for n,fn,A,q in TR for x in A];cs=collections.Counter();it=collections.defaultdict(collections.deque)
    for n,fn,x,q in file:it[n].append((fn,x,q))
    borne=json.loads(os.environ.get('MAX','{}'))
    def tr():
        e=Moteur()
        while 1:
            with L:
                n=next((n for n in it if it[n] and len(out[n])<it[n][0][2] and cs[n]<2500),None)
                if not n:break
                fn,x,q=it[n].popleft();cs[n]+=1
                th=x[3] if n in('schemas',) else None
                if th and sum(p['_t']==th for p in out[n])>=q//5+4:continue
                r2=x[0]//200 if n!='facile' else -1
                if n!='pat' and sum(p['r']//200==r2 for p in out[n])>=q//5+2:continue
            try:p=fn(e,x)
            except (chess.IllegalMoveError,AssertionError,ValueError) as z:print('!',n,z);continue
            if not p:continue
            with L:
                if cle(p['fen']) in vus or p['id'] in ids or len(out[n])>=q:continue
                vus.add(cle(p['fen']));p['_t']=th;out[n].append(p)
                if len(out[n])%10==0:print(n,len(out[n]),'/',cs[n],flush=True);json.dump(out,open(W+'/sortie-'+(sel or 'tout')+'.json','w'),ensure_ascii=False)
        e.d('quit')
    T=[threading.Thread(target=tr) for _ in range(2)];[t.start() for t in T];[t.join() for t in T]
    json.dump(out,open(W+'/sortie-'+(sel or 'tout')+'.json','w'),ensure_ascii=False);print({k:(len(v),cs[k]) for k,v in out.items()})
if __name__=='__main__':main()
