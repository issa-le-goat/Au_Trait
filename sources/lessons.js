const LESS=[
{t:'Que faire quand on ne sait pas quoi jouer',d:'Cherche ta pièce la plus mal placée, et améliore-la.',s:[
{f:'r1bq1rk1/ppp2ppp/2np1n2/2b1p3/2B1P3/2PP1N2/PP3PPP/RNBQ1RK1 w - - 0 7',x:'L\'ouverture est finie et rien n\'est à prendre. Ne pousse pas un pion au hasard : cherche la pièce qui ne fait rien. Ici, le cavalier b1 et le fou c1 dorment encore.',h:['b1','c1']},
{f:'r1bq1rk1/ppp2ppp/2np1n2/2b1p3/2B1P3/2PP1N2/PP3PPP/RNBQ1RK1 w - - 0 7',x:'À toi : réveille le cavalier b1.',q:['Nbd2'],ok:'Oui. Il pourra continuer vers f1 puis g3, tout près du roi noir.',no:'Ce n\'est pas la pièce endormie dont on parle. Regarde le coin b1.'},
{f:'r1bq1rk1/ppp2ppp/2np1n2/2b1p3/2B1P3/2PP1N2/PP1N1PPP/R1BQR1K1 w - - 0 8',x:'La route complète : d2, f1, g3, et enfin f5. Une pièce qui a un trajet vaut mieux qu\'une menace d\'un coup.',a:[['d2','f1'],['f1','g3'],['g3','f5']]}]},
{t:'L\'avant-poste',d:'Une case que les pions adverses ne peuvent plus attaquer.',s:[
{f:'6k1/5ppp/3p4/2pNp3/2P1P3/8/5PPP/6K1 w - - 0 1',x:'Le cavalier en d5 est installé pour toujours : aucun pion noir ne peut le chasser, et ses propres pions le soutiennent. C\'est un avant-poste.',h:['d5'],a:[['c4','d5'],['e4','d5']]},
{f:'r1bq1rk1/pp2bppp/2n1pn2/3p4/3P4/2NBPN2/PP3PPP/R1BQ1RK1 w - - 0 9',x:'Trouve la case forte pour ton cavalier f3 : au centre, soutenue par un pion.',q:['Ne5'],ok:'Exactement. En e5, il est soutenu par d4 et il regarde f7 et c6.',no:'Cherche une case centrale défendue par ton pion d4.'}]},
{t:'Le pion isolé',d:'Fort au milieu de partie, faible en finale.',s:[
{f:'r1bq1rk1/pp3ppp/2nb1n2/3p4/8/2N1BN2/PPP1BPPP/R2Q1RK1 w - - 0 10',x:'Le pion d5 n\'a plus de voisin en c ni en e : aucun pion ne peut le défendre. La case juste devant lui, d4, est idéale pour toi.',h:['d5','d4']},
{f:'r1bq1rk1/pp3ppp/2nb1n2/3p4/8/2N1BN2/PPP1BPPP/R2Q1RK1 w - - 0 10',x:'La règle : bloque-le avant de l\'attaquer. Quel cavalier va devant le pion ?',q:['Nd4'],ok:'Bien. Le cavalier est juste devant : le pion d5 ne peut plus avancer.',no:'Ce coup n\'arrête pas le pion d5. La case à occuper est d4, juste devant lui.'},
{f:'6k1/pp3ppp/8/3p4/3K4/8/PP3PPP/8 w - - 0 1',x:'En finale, il devient une cible : ton roi se place devant et l\'attaque. C\'est pour ça que celui qui attaque un pion isolé veut échanger les pièces.',h:['d5'],a:[['d4','d5']]}]},
{t:'Bon fou, mauvais fou',d:'Tout dépend de la couleur de tes pions.',s:[
{f:'2b3k1/pp3ppp/4p3/3pP3/3P4/3B4/PP3PPP/6K1 w - - 0 1',x:'Le fou noir en c8 est gêné par ses propres pions sur cases blanches : c\'est un mauvais fou. Le tien en d3 circule librement.',h:['c8','e6','d5','d3']},
{f:'2b3k1/pp3ppp/4p3/3pP3/3P4/3B4/PP3PPP/6K1 w - - 0 1',x:'La règle : place tes pions sur la couleur opposée à ton fou. Et si ton fou est mauvais, essaie de l\'échanger.',a:[['d3','h7'],['d3','a6']]}]},
{t:'Les tours et les colonnes ouvertes',d:'Une tour derrière ses pions ne sert à rien.',s:[
{f:'r4rk1/pp3ppp/2n1pn2/8/8/2N1PN2/PP3PPP/R4RK1 w - - 0 14',x:'La colonne d n\'a plus de pion : elle est ouverte. Le premier qui y met une tour la contrôle. Vas-y.',q:['Rfd1','Rad1'],ok:'Voilà. Ta tour regarde maintenant jusqu\'en d8.',no:'Il faut une tour en d1, sur la colonne sans pion.'},
{f:'r5k1/pp3pp1/7p/8/8/7P/PP3PP1/2R3K1 w - - 0 1',x:'Une fois la colonne prise, le but est la septième rangée : c\'est là que dorment les pions adverses. Entre !',q:['Rc7'],ok:'Oui. La tour attaque deux pions d\'un coup : b7 et f7.',no:'Vise la rangée 7, où se trouvent les pions noirs.'}]},
{t:'Le pion passé',d:'Un pion que plus aucun pion ne peut arrêter.',s:[
{f:'6k1/5pp1/7p/3P4/8/8/5PPP/R5K1 w - - 0 1',x:'Le pion d5 est passé : pas de pion noir sur c, d ou e devant lui. La règle d\'or : la tour se place derrière.',h:['d5']},
{f:'6k1/5pp1/7p/3P4/8/8/5PPP/R5K1 w - - 0 1',x:'À toi : mets la tour derrière ton pion passé.',q:['Rd1'],ok:'Oui. Plus le pion avance, plus la tour a de place derrière lui.',no:'Jouable, mais on s\'entraîne ici à mettre la tour derrière le pion : colonne d.'},
{f:'8/3r4/8/3P4/8/6k1/8/3R2K1 w - - 0 1',x:'À l\'inverse, une tour placée devant le pion est coincée : elle ne peut plus bouger sans le laisser passer.',h:['d7'],a:[['d1','d5']]}]},
{t:'Échanger au bon moment',d:'Quand tu as une pièce de plus, simplifie.',s:[
{f:'3rk3/5pp1/7p/8/8/5N2/3R1PPP/6K1 w - - 0 1',x:'Tu as un cavalier de plus. Moins il reste de pièces, plus cet avantage pèse. Quel échange proposes-tu ?',q:['Rxd8+'],ok:'Très bien. Le roi reprend, et il ne reste que ton cavalier : l\'autre n\'a plus aucune pièce.',no:'Il y a un échange de tours possible tout de suite.'},
{f:'3k4/5pp1/7p/8/8/5N2/5PPP/6K1 w - - 0 1',x:'À retenir : si tu gagnes, échange les pièces, pas les pions. Si tu perds, échange les pions, pas les pièces : sans pion, on ne peut souvent plus gagner.'}]},
{t:'Mettre son roi à l\'abri',d:'La plupart des parties d\'amateurs se perdent sur un roi au centre.',s:[
{f:'r1bqk2r/ppp2ppp/2np1n2/2b1p3/2B1P3/2NP1N2/PPP2PPP/R1BQK2R w KQkq - 0 6',x:'Le centre peut s\'ouvrir à tout moment. Que fais-tu avant de lancer quoi que ce soit ?',q:['O-O'],ok:'Oui. Roi à l\'abri et tour en jeu, en un seul coup.',no:'Pense d\'abord à ton roi : il est encore en e1.'},
{f:'r1bq1rk1/ppp2ppp/2np1n2/2b1p3/2B1P3/2NP1N2/PPP2PPP/R1BQ1RK1 w - - 0 7',x:'Maintenant, ces trois pions sont ses murs. Ne les avance pas sans raison : chaque pas laisse des trous qu\'on ne rebouche jamais.',h:['f2','g2','h2']}]},
{t:'Attaquer sur l\'aile, répondre au centre',d:'Quoi répondre à une attaque de pions.',s:[
{m:'e4 c5 Nf3 d6 d4 cxd4 Nxd4 Nf6 Nc3 g6 Be3 Bg7 f3 O-O Qd2 Nc6 O-O-O',x:'Les blancs ont roqué du côté dame et vont pousser h4, h5 vers ton roi. Si tu attends, tu perds.',a:[['h2','h4'],['g2','g4']]},
{m:'e4 c5 Nf3 d6 d4 cxd4 Nxd4 Nf6 Nc3 g6 Be3 Bg7 f3 O-O Qd2 Nc6 O-O-O',x:'Tu as les noirs. Frappe au centre pour détourner leurs pièces.',q:['d5'],ok:'Le bon réflexe. Quand le centre s\'ouvre, leur attaque sur l\'aile ralentit.',no:'Regarde ton pion d6 : il peut ouvrir le centre.'}]},
{t:'Le roi en finale',d:'Quand les dames ont disparu, le roi devient une pièce d\'attaque.',s:[
{f:'8/5pk1/6p1/8/8/6P1/5PK1/8 w - - 0 1',x:'Plus personne ne peut mater ton roi. Il doit marcher vers le centre, tout de suite.',q:['Kf3'],ok:'C\'est ça. En finale, un roi actif vaut presque une pièce.',no:'Bouge ton roi vers le centre.'},
{f:'8/8/5k2/8/3P4/8/2K5/7R w - - 0 1',x:'Et avec une tour ? Sers-t\'en pour empêcher le roi adverse de s\'approcher de ton pion : coupe-lui une colonne.',q:['Re1'],ok:'Oui. Le roi noir ne peut plus passer la colonne e, et ton roi va accompagner le pion.',no:'Mets ta tour sur la colonne e, entre le roi noir et ton pion.'}]}
];
if(typeof module!='undefined')module.exports=LESS;
