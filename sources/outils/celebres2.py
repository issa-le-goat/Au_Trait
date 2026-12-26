"""Positions celebres en plus. Chaque partie est rejouee depuis le premier coup : la position ne peut pas etre fausse.
    python3 outils/celebres2.py <stockfish.js> : ecrit celebres2.json dans /tmp"""
import sys,os,json,chess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
SF=sys.argv[1]
import explications as X
L=[
('c16',"Le cavalier de Lasker","Piège du contre-gambit Albin",'d4 d5 c4 e5 dxe5 d4 e3 Bb4+ Bd2 dxe3 Bxb4 exf2+ Ke2','fxg1=N+',
 ["Sous-promotion au septième coup ! Le cavalier donne échec. Une dame se ferait simplement reprendre par la tour."],
 "Une dame en g1 serait prise par la tour, et les blancs garderaient leur fou. Le cavalier, lui, donne échec. Si la tour le prend, ...Fg4+ gagne la dame blanche. C'est l'un des rares pièges d'ouverture avec une sous-promotion.","Le cavalier donne échec, une dame serait seulement reprise."),
('c17',"L'Immortelle du zugzwang","Sämisch contre Nimzowitsch, Copenhague, 1923",'d4 Nf6 c4 e6 Nf3 b6 g3 Bb7 Bg2 Be7 Nc3 O-O O-O d5 Ne5 c6 cxd5 cxd5 Bf4 a6 Rc1 b5 Qb3 Nc6 Nxc6 Bxc6 h3 Qd7 Kh2 Nh5 Bd2 f5 Qd1 b4 Nb1 Bb5 Rg1 Bd6 e4 fxe4 Qxh5 Rxf2 Qg5 Raf8 Kh1 R8f5 Qe3 Bd3 Rce1','h6',
 ["Un petit coup de pion, et les blancs abandonnent : presque chaque coup leur fait perdre quelque chose."],
 "Les noirs ne menacent presque rien, ils attendent. Mais les blancs doivent jouer, et leurs pièces sont si serrées que chaque coup abîme leur position. C'est le zugzwang le plus connu, en plein milieu de partie, avec presque toutes les pièces.","Un coup d'attente, et les blancs n'ont plus de bon coup."),
('c18',"Le roi qui monte à l'attaque","Short contre Timman, Tilburg, 1991",'e4 Nf6 e5 Nd5 d4 d6 Nf3 g6 Bc4 Nb6 Bb3 Bg7 Qe2 Nc6 O-O O-O h3 a5 a4 dxe5 dxe5 Nd4 Nxd4 Qxd4 Re1 e6 Nd2 Nd5 Nf3 Qc5 Qe4 Qb4 Bc4 Nb6 b3 Nxc4 bxc4 Re8 Rd1 Qc5 Qh4 b6 Be3 Qc6 Bh6 Bh8 Rd8 Bb7 Rad1 Bg7 R8d7 Rf8 Bxg7 Kxg7 R1d4 Rae8 Qf6+ Kg8 h4 h5','Kh2 Rc8 Kg3 Rce8 Kf4 Bc8 Kg5',
 ["Le roi part en promenade, au milieu de la partie !","Les noirs ne peuvent qu'attendre : toutes leurs pièces sont bloquées.","Il continue, tranquillement.","Les noirs attendent encore.","Il est déjà au milieu de l'échiquier.","Le fou attaque la tour, trop tard.","Le roi va en h6, et la dame fera mat en g7."],
 "La dame blanche tient déjà le roi noir enfermé, il manque une pièce pour l'aider. Toutes les pièces noires sont liées à la défense, alors le roi blanc peut venir lui-même jusqu'en h6. Les noirs ont abandonné.","Les noirs sont bloqués : le roi blanc vient lui-même faire mat."),
('c19',"La dame pour le roi de Paulsen","Paulsen contre Morphy, New York, 1857",'e4 e5 Nf3 Nc6 Nc3 Nf6 Bb5 Bc5 O-O O-O Nxe5 Re8 Nxc6 dxc6 Bc4 b5 Be2 Nxe4 Nxe4 Rxe4 Bf3 Re6 c3 Qd3 b4 Bb6 a4 bxa4 Qxa4 Bd7 Ra2 Rae8 Qa6','Qxf3 gxf3 Rg6+ Kh1 Bh3',
 ["Morphy donne sa dame pour un fou, et ouvre la colonne g.","Les blancs acceptent la dame.","La tour arrive avec échec.","Le seul coup.","Le fou attaque la tour et enferme le roi."],
 "Les pièces blanches de l'aile dame ne jouent pas : la tour, le fou et la dame sont loin. Morphy donne la dame pour ouvrir le roi, et ses trois pièces restantes suffisent.","La dame ouvre le roi, et les autres pièces blanches sont trop loin."),
('c20',"La tour que personne ne peut prendre","Steinitz contre von Bardeleben, Hastings, 1895",'e4 e5 Nf3 Nc6 Bc4 Bc5 c3 Nf6 d4 exd4 cxd4 Bb4+ Nc3 d5 exd5 Nxd5 O-O Be6 Bg5 Be7 Bxd5 Bxd5 Nxd5 Qxd5 Bxe7 Nxe7 Re1 f6 Qe2 Qd7 Rac1 c6 d5 cxd5 Nd4 Kf7 Ne6 Rhc8 Qg4 g6 Ng5+ Ke8','Rxe7+ Kf8 Rf7+ Kg8 Rg7+ Kh8 Rxh7+',
 ["La tour prend en e7, au milieu des pièces noires.","Si la dame prend, la tour c8 tombe avec échec. Le roi s'écarte.","Encore un échec. La dame ne peut toujours pas prendre.","Le roi fuit.","Toujours là. Si le roi prend, la dame d7 tombe avec échec.","Le roi arrive dans le coin.","La tour ouvre la colonne h. Von Bardeleben a quitté la salle sans jouer la suite."],
 "Pendant quatre coups, la tour blanche reste en prise et personne ne peut la prendre : la dame noire doit garder la tour c8, et le roi tomberait dans un échec décisif. Steinitz a ensuite montré un mat en dix coups.","La tour est en prise à chaque coup, et la prendre perd toujours."),
('c21',"La dame contre deux pièces","Nezhmetdinov contre Tchernikov, Rostov, 1962",'e4 c5 Nf3 Nc6 d4 cxd4 Nxd4 g6 Nc3 Bg7 Be3 Nf6 Bc4 O-O Bb3 Ng4 Qxg4 Nxd4 Qh4 Qa5 O-O Bf6','Qxf6 Ne2+ Nxe2',
 ["Au lieu de bouger sa dame, il la donne pour deux pièces !","Un échec au passage.","On reprend le cavalier."],
 "Les noirs voulaient répéter les coups et faire nulle. Nezhmetdinov donne sa dame pour deux pièces légères : le pion en f6 et les cases noires autour du roi restent faibles jusqu'à la fin de la partie, que les blancs ont gagnée.","Deux pièces pour la dame, et les cases noires sont à lui."),
]
F=[('c22',"Le dernier coup du championnat","Carlsen contre Karjakine, New York, 2016",'2R5/4bppk/1p1p4/5R1P/4PQ2/5P2/r4q1P/7K w - - 1 50','h8h7','Qh6+ Kxh6 Rh8#',
 ["La dame se donne, et c'est le coup qui termine le championnat du monde.","Si le pion prend, la tour prend en f7 et c'est mat.","Mat : l'autre tour garde la cinquième rangée."],
 "Deux façons de prendre, deux mats différents : si le roi prend, la tour fait mat en h8 ; si le pion prend, l'autre tour fait mat en f7. C'était le tout dernier coup du match pour le titre.","Le roi ou le pion prend la dame : c'est mat dans les deux cas.")]
import subprocess
def ev(fen,n=2):
    p=subprocess.run(['node',SF],input=f'setoption name MultiPV value {n}\nposition fen {fen}\ngo nodes 1500000\n',capture_output=True,text=True,timeout=120) if 0 else None
    q=subprocess.Popen(['node',SF],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True);q.stdin.write(f'setoption name MultiPV value {n}\nposition fen {fen}\ngo nodes 1500000\n');q.stdin.flush();o={}
    for l in q.stdout:
        w=l.split()
        if 'multipv' in w and 'pv' in w:o[w[w.index('multipv')+1]]=(w[w.index('score')+1:w.index('score')+3],w[w.index('pv')+1])
        if l.startswith('bestmove'):break
    q.kill();return o
O=[]
def add(i,t,th,b,l,sol,tx,why,court):
    d0=b.fen();s=[];me=b.turn
    for k,m in enumerate(sol.split()):
        if k%2==0 and not i=='c22':e=ev(b.fen());print(i,m,b.parse_san(m).uci(),e)
        s.append([b.san(b.parse_san(m)),tx[k]]);b.push_san(m)
    if sol.endswith('#'):assert b.is_checkmate()
    O.append(dict(id=i,c='celebres',fen=d0,t=t,th=th,s=s,why=why,court=court,soft=1,l=l))
for i,t,th,m,sol,tx,why,court in L:
    b=chess.Board()
    for x in m.split():b.push_san(x)
    add(i,t,th,b,b.peek().uci()[:4],sol,tx,why,court)
for i,t,th,f,l,sol,tx,why,court in F:
    b=chess.Board(f);z=b.copy();z.push_san('Qh6+');y=z.copy();y.push_san('gxh6');y.push_san('Rxf7#');assert y.is_checkmate() and b.is_valid();add(i,t,th,b,'g8h7',sol,tx,why,court)
json.dump(O,open('/tmp/claude-0/s/353201261750/scratchpad/pz/celebres2.json','w'),ensure_ascii=False)
