const OPENINGS=[
{id:'italienne',name:'Partie italienne',side:'w',level:'Débutant',idea:"Le fou vise f7, la case la plus faible des noirs (seul le roi la défend). Tu développes vite, tu roques, puis tu pousses au centre.",
trunk:`e4 Le pion prend sa place au centre. Il surveille d5 et f5, et il ouvre le passage au fou f1 et à la dame.
e5 Les noirs prennent leur part du centre et libèrent leur fou f8.
Nf3 Le cavalier sort et attaque le pion e5 : les noirs doivent le protéger.
Nc6 Les noirs défendent e5 en sortant une pièce.
Bc4 Le fou vise f7, le point faible près du roi, et prépare le petit roque.`,
vars:[
{name:'Giuoco Pianissimo',idea:"Le jeu lent et solide : c3 et d3 d'abord, l'attaque ensuite. C'est la version la plus jouée aujourd'hui.",plan:"Amène ton cavalier par d2, f1 puis g3 vers l'aile roi, puis prépare la poussée d4 quand elle est bien soutenue.",line:`Bc5 Les noirs font pareil : leur fou vise f2.
c3 Ton pion prépare l'avancée du pion en d4 et donne une case de repli au fou en c2.
Nf6 Leur cavalier sort et attaque le pion e4.
d3 Ton pion protège e4 simplement. On garde d4 pour plus tard.
d6 Leur pion protège e5 et ouvre le fou c8.
O-O Le roi est à l'abri et la tour rejoint le jeu.
O-O Les noirs font pareil : leur roi se met à l'abri.
Re1 La tour soutient e4 et la future poussée d4. Elle libère aussi f1 pour le cavalier.
a6 Leur pion donne la case a7 au fou, à l'abri d'un échange.
Bb3 Le fou recule avant d'être attaqué, mais il reste sur la même diagonale : il vise toujours f7.
Ba7 Le fou recule aussi, sur la même diagonale : un pion en d4 ne l'attaquera plus.
h3 Ton pion empêche le fou noir de venir en g4, où il gênerait ton cavalier f3.
h6 Les noirs font pareil : ils empêchent ton fou de venir en g5.
Nbd2 Début du trajet Cd2, f1, g3 : le cavalier part vers le roi noir.`},
{name:'Gambit Evans',idea:"On offre le pion b4 pour gagner du temps et bâtir un grand centre.",plan:"Tu as un pion de moins mais plus d'espace et de pièces actives. Attaque avant que les noirs finissent leur développement.",line:`Bc5 Les noirs font la même chose. Leur fou en c5 va bientôt être attaqué.
b4 On laisse prendre un pion exprès, pour attirer leur fou et l'attaquer ensuite. Ça s'appelle un gambit.
Bxb4 Les noirs prennent le pion. C'est leur meilleure réponse.
c3 Le pion attaque leur fou : il doit bouger, et on pourra ensuite avancer en d4.
Ba5 Le fou recule, mais il vise toujours le pion c3.
d4 Le but du gambit : occuper tout le centre.
exd4 Les noirs prennent, sinon le centre blanc les étouffe.
O-O On ne reprend pas tout de suite : le roi d'abord, l'attaque suit.
Nge7 Le cavalier sort. Les noirs se préparent à roquer, puis à avancer en d5.
cxd4 On a deux pions côte à côte au centre, en e4 et d4 : c'est la meilleure place.
d5 La bonne réaction : les noirs attaquent le centre tout de suite.
exd5 On ouvre la colonne e face au roi resté au centre.
Nxd5 Le cavalier bloque le pion d4 depuis une belle case.`},
{name:'Deux cavaliers : attaque Fegatello',idea:"L'attaque « foie frit » : on sacrifie un cavalier en f7 pour traîner le roi noir au centre.",plan:"Le cavalier d5 est cloué par ton fou. Ajoute des attaquants : d4, 0-0, Te1. Le roi en e6 ne trouve pas d'abri.",line:`Nf6 Les noirs attaquent e4 au lieu de copier ton fou.
Ng5 Deux pièces visent f7. Attention, la menace est réelle.
d5 La seule bonne défense : ce pion se met sur la route du fou.
exd5 On prend et on attaque aussi le cavalier c6.
Nxd5 L'erreur la plus fréquente. Le bon coup était le cavalier en a5.
Nxf7 Le sacrifice ! Il attaque la dame et la tour, donc le roi doit prendre.
Kxf7 Le roi est forcé de sortir.
Qf3+ Échec et attaque du cavalier d5 en même temps.
Ke6 Forcé pour garder le cavalier d5 : le roi s'expose au centre.
Nc3 Le cavalier attaque d5 à son tour. Le cavalier noir en d5 ne peut pas bouger, sinon son roi serait en échec.`},
{name:'Deux cavaliers : 5...Ca5',idea:"La bonne réponse des noirs : ils donnent un pion contre de l'activité.",plan:"Tu as un pion de plus. Replie-toi calmement, roque, et rends le développement plus tard si nécessaire.",line:`Nf6 Leur cavalier ne défend pas : il attaque ton pion e4 à son tour.
Ng5 On attaque f7 deux fois.
d5 Leur pion bloque la diagonale du fou.
exd5 Le pion prend et menace c6.
Na5 Le bon coup : le cavalier attaque le fou au lieu de reprendre.
Bb5+ On sauve le fou avec échec.
c6 Leur pion bloque l'échec et offre un pion pour ouvrir le jeu.
dxc6 On accepte le pion.
bxc6 Leur pion reprend en attaquant à nouveau le fou.
Be2 Le fou recule sur une case sûre. Il pourra protéger le roi.
h6 Leur pion chasse le cavalier g5.
Nf3 Le cavalier revient en attaquant e5.
e4 Leur pion attaque le cavalier : on doit encore bouger. Pour leur pion perdu, les noirs gagnent des coups.
Ne5 Le cavalier s'installe au centre au lieu de reculer.`}]},
{id:'espagnole',name:'Partie espagnole',side:'w',level:'Intermédiaire',idea:"Le fou met la pression sur le cavalier c6, le défenseur du pion e5. Les blancs construisent lentement un centre fort avec c3 et d4.",
trunk:`e4 Ton pion prend le centre et ouvre les lignes du fou et de la dame.
e5 Les noirs revendiquent aussi le centre.
Nf3 Ton cavalier attaque e5 en sortant.
Nc6 Leur cavalier défend e5.
Bb5 Le fou attaque le défenseur d'e5. La menace est lointaine, mais la pression dure.`,
vars:[
{name:'Fermée',idea:"La grande ligne classique : chacun finit son développement avant le choc au centre.",plan:"Maintiens le centre, joue Cbd2, f1, g3 et vise l'aile roi. Les noirs chercheront du jeu sur la colonne c.",line:`a6 Leur pion attaque le fou : il doit prendre le cavalier, ou reculer.
Ba4 Le fou recule et vise toujours le cavalier c6. Prendre ce cavalier puis le pion e5 ne gagnerait rien : la dame noire reprendrait le pion en passant par d4.
Nf6 Leur cavalier sort et attaque e4.
O-O On roque sans défendre e4 : le pion se regagne facilement.
Be7 Solide : prépare le roque et ferme la colonne e.
Re1 Ta tour protège e4, et maintenant Fxc6 menace vraiment e5.
b5 Leur pion chasse le fou pour de bon.
Bb3 Le fou trouve une belle diagonale vers f7.
d6 Leur pion soutient e5 et libère le fou c8.
c3 Ton pion prépare la venue d'un pion en d4 et garde le fou grâce à la case c2.
O-O Le roi noir est à l'abri.
h3 Ton pion empêche Fg4 avant de jouer d4.
Na5 Leur cavalier attaque le fou et libère le pion c.
Bc2 Le fou reste sur la diagonale qui regarde h7.
c5 Les noirs prennent de la place et contestent d4.
d4 Le centre est enfin poussé, avec un bon soutien.
Qc7 La dame protège e5 et regarde la colonne c.`},
{name:'Défense berlinoise',idea:"Les dames s'échangent tôt et on arrive à une finale où la structure compte.",plan:"Ta majorité de pions à l'aile roi est saine, la leur est doublée. Active ton roi et avance e et f au bon moment.",line:`Nf6 Leur cavalier attaque le pion e4 tout de suite.
O-O Le roi se met à l'abri d'abord. Si les noirs prennent e4, on ouvrira la colonne e contre leur roi.
Nxe4 Les noirs prennent le pion.
d4 On ouvre le centre pendant que le roi noir y est encore.
Nd6 Le cavalier recule en attaquant ton fou.
Bxc6 On échange avant de perdre le fou.
dxc6 Leur pion reprend en ouvrant la dame et le fou.
dxe5 On regagne le pion et on chasse le cavalier.
Nf5 Le cavalier va sur sa meilleure case.
Qxd8+ On échange les dames : le roi noir perd le droit de roquer.
Kxd8 Forcé : la dame a été prise, il faut reprendre. Le roi reste au centre, mais sans les dames, le danger est petit.
Nc3 Le cavalier sort. Les noirs ont deux pions l'un derrière l'autre sur la colonne c : ils seront difficiles à défendre.`},
{name:"Variante d'échange",idea:"On donne la paire de fous contre une meilleure structure de pions.",plan:"Cherche les échanges de pièces : en finale de pions pure, ta majorité à l'aile roi gagne.",line:`a6 Demande au fou de choisir : prendre le cavalier, ou reculer.
Bxc6 Le fou prend le cavalier : les noirs auront deux pions l'un derrière l'autre sur la colonne c.
dxc6 Prendre vers le bord paraît bizarre, mais cela ouvre le fou c8 et la dame.
O-O Le pion e5 est maintenant vraiment menacé.
f6 Leur pion protège e5 solidement.
d4 On échange un pion au centre. Du côté du roi, on aura ensuite quatre pions contre trois.
exd4 Les noirs échangent : sinon, tu pourrais prendre e5 à ton tour.
Nxd4 Le cavalier va au centre, où il surveille beaucoup de cases.
c5 Leur pion chasse le cavalier et propose l'échange des dames.
Nb3 Le cavalier se retire et vise c5.
Qxd1 Les noirs échangent pour profiter de leurs fous.
Rxd1 La tour se place sur une colonne sans pion. Il reste peu de pièces, et on a quatre pions contre trois du côté du roi.`}]},
{id:'ecossaise',name:'Partie écossaise',side:'w',level:'Débutant',idea:"On ouvre le centre dès le troisième coup. Le jeu est direct, avec beaucoup d'activité et peu de théorie.",
trunk:`e4 Ton pion prend place au centre.
e5 Les noirs répondent au centre.
Nf3 Ton cavalier attaque e5.
Nc6 Leur cavalier défend e5.
d4 On frappe le centre tout de suite.
exd4 Les noirs prennent : défendre e5 leur coûterait trop.`,
vars:[
{name:'Classique 4...Fc5',idea:"Les noirs attaquent ton cavalier d4, tu le soutiens en développant.",plan:"Garde ton cavalier fort en d4, termine ton développement et joue f4 si les noirs traînent.",line:`Nxd4 Le cavalier domine le centre.
Bc5 Leur fou attaque le cavalier d4.
Be3 Ton fou sort et défend ton cavalier. Il menace aussi de prendre : Cxc6, puis Fxc5.
Qf6 Leur dame attaque d4 aussi : trois pièces visent maintenant cette case.
c3 Ton pion soutient d4 une bonne fois.
Nge7 Leur cavalier sort en gardant la dame active.
Bc4 Le fou vise f7.
Ne5 Leur cavalier attaque le fou : il doit bouger, et ils gagnent un coup.
Be2 Le fou recule et prépare le roque.
Qg6 Leur dame attaque e4 et g2.
O-O On ignore la menace : prendre e4 donnerait Cb5 et une forte attaque.
d6 Les noirs protègent mieux le cavalier e5.`},
{name:'Variante Mieses',idea:"Le pion e5 gagne de l'espace pendant que la dame noire gêne ses propres pièces.",plan:"Développe avec Fb2 et g3, puis joue contre le roi noir qui a du mal à roquer.",line:`Nxd4 On reprend au centre.
Nf6 Leur cavalier attaque e4.
Nxc6 On échange pour pouvoir pousser e5.
bxc6 Leur pion reprend vers le centre.
e5 Ton pion chasse le cavalier et prend de la place.
Qe7 Leur dame attaque e5 et évite de bouger le cavalier.
Qe2 Ta dame défend e5. Les deux dames bloquent leur fou, c'est normal ici.
Nd5 Le cavalier s'installe au centre.
c4 Le pion attaque le cavalier : il doit encore bouger.
Ba6 Leur fou cloue le pion c4 sur la dame.
b3 Ton pion protège c4 et prépare Fb2.`},
{name:'Gambit écossais',idea:"Au lieu de reprendre d4, on développe le fou vers f7.",plan:"Roque, joue f3 pour chasser le cavalier e4, puis occupe les cases noires.",line:`Bc4 On sacrifie le pion pour un tour de développement.
Nf6 La meilleure réponse : attaquer e4.
e5 On chasse le cavalier.
d5 Contre-attaque sur le fou. À connaître absolument.
Bb5 Le fou s'échappe en clouant le cavalier c6.
Ne4 Le cavalier prend un bel avant-poste.
Nxd4 On récupère le pion en attaquant c6.
Bd7 Le fou se met entre ton fou et le roi : le cavalier c6 peut de nouveau bouger.
Bxc6 On échange pour continuer à attaquer.
bxc6 Les noirs ont les deux fous mais des pions fragiles.
O-O Ton roi est à l'abri, prêt à jouer f3.`}]},
{id:'gambit-dame',name:'Gambit dame',side:'w',level:'Intermédiaire',idea:"On propose le pion c4 pour détourner le pion d5 du centre. Ce n'est pas un vrai gambit : le pion se récupère presque toujours.",
trunk:`d4 Ton pion prend le centre avec un pion déjà protégé par la dame.
d5 Les noirs empêchent un pion d'aller en e4.
c4 Ton pion attaque d5 par le côté. Si le pion prend, tu domines le centre.`,
vars:[
{name:'Refusé',idea:"Les noirs tiennent le centre avec e6, au prix d'un fou c8 enfermé.",plan:"Mets la pression sur la colonne c et prépare e4. Les noirs vont se libérer par ...e5 ou ...c5.",line:`e6 Leur pion soutient d5 solidement, mais enferme le fou c8.
Nc3 Ton cavalier attaque aussi d5.
Nf6 Leur cavalier défend d5 en sortant.
Bg5 Ton fou cloue le cavalier qui défend d5.
Be7 Leur fou chasse la pièce qui gênait le cavalier.
e3 Ton pion soutient d4 et ouvre le fou f1.
O-O Le roi se met à l'abri.
Nf3 Ton cavalier sort et surveille e5.
Nbd7 Leur cavalier soutient f6 sans bloquer le pion c.
Rc1 La tour prend la colonne c avant son ouverture.
c6 Leur pion protège mieux d5.
Bd3 Le fou vise h7.
dxc4 Les noirs attendent que ton fou ait bougé pour prendre : il doit perdre un coup.
Bxc4 Il reprend quand même, bien placé.
Nd5 Les noirs proposent des échanges, pour avoir plus de place.`},
{name:'Accepté',idea:"Les noirs prennent c4 et rendent le pion pour se développer librement.",plan:"Tu as un centre mobile. Joue Td1, puis pousse d5 ou e4 selon la position.",line:`dxc4 Les noirs prennent, mais ne pourront pas garder le pion.
Nf3 Ton cavalier empêche un pion d'aller en e5 avant de reprendre.
Nf6 Leur cavalier empêche un pion d'aller en e4.
e3 Ton pion ouvre le fou, qui va reprendre c4.
e6 Leur pion libère le fou f8.
Bxc4 Le pion est récupéré, avec un fou actif.
c5 Leur pion attaque d4 avant qu'il devienne trop fort.
O-O Le roi est à l'abri avant que le centre s'ouvre.
a6 Leur pion prépare la venue d'un pion en b5 pour chasser le fou.
a4 Ton pion empêche un pion d'aller en b5.
Nc6 Leur cavalier attaque aussi d4.
Qe2 La dame laisse d1 à la tour, qui soutiendra d5.`},
{name:'Défense slave',idea:"Les noirs soutiennent d5 avec c6 pour garder le fou c8 libre.",plan:"Prépare e4 avec De2. Si tu y arrives, ton centre domine.",line:`c6 Leur pion soutient d5 sans enfermer le fou c8.
Nf3 Ton cavalier sort, sans se presser au centre.
Nf6 Leur cavalier surveille e4.
Nc3 Ton cavalier attaque d5 et surveille e4.
dxc4 Les noirs prennent avec l'idée de garder le pion par b5.
a4 Ton pion empêche un pion d'aller en b5. Le pion c4 reviendra.
Bf5 Le fou sort avant e6 : c'est tout l'intérêt de la Slave.
e3 Le fou f1 va reprendre c4.
e6 Maintenant que le fou est dehors, on peut fermer.
Bxc4 Pion récupéré, et ton fou arrive sur une belle diagonale vers f7.
Bb4 Leur fou cloue le cavalier et surveille e4.
O-O Ton roi est à l'abri, e4 sera le prochain but.`}]},
{id:'londres',name:'Système de Londres',side:'w',level:'Débutant',idea:"Un schéma simple à retenir : fou en f4, pions en e3 et c3, cavalier en d2. Il marche contre presque tout.",
trunk:`d4 Ton pion prend le centre avec un pion protégé.
d5 Les noirs bloquent e4.
Bf4 Le fou sort avant e3, sinon il resterait enfermé.
Nf6 Le cavalier sort sur sa meilleure case, et surveille e4.
e3 Ton pion soutient d4 et ouvre le fou f1.`,
vars:[
{name:'Schéma principal',idea:"La pyramide c3, d4, e3 est solide, et le cavalier saute en e5.",plan:"Cavalier en e5, puis f4 et Df3 : l'attaque sur le roi vient toute seule.",line:`e6 Solide, mais enferme le fou c8.
Nf3 Ton cavalier surveille e5, une bonne case pour tes pièces.
c5 Leur pion attaque d4, le pion qui tient tout ton centre.
c3 Tes pions se protègent l'un l'autre : c3 et e3 soutiennent d4.
Nc6 Leur cavalier attaque d4.
Nbd2 Le cavalier va en d2 pour laisser le pion c3 en place.
Bd6 Leur fou propose l'échange de ton bon fou.
Bg3 On n'échange pas. S'ils prennent, hxg3 ouvre la colonne h vers leur roi.
O-O Les noirs mettent leur roi à l'abri. Tes pièces vont maintenant se tourner vers lui.
Bd3 Le second fou vise h7.
b6 Leur pion fait une place au fou en b7.
Ne5 L'avant-poste du Londres : ce cavalier dirige l'attaque.`},
{name:'Contre ...Db6',idea:"Les noirs attaquent b2 tout de suite. Il faut répondre avec la dame.",plan:"Les noirs ont fermé avec ...c4 : frappe la chaîne par e4.",line:`c5 Leur pion attaque d4 rapidement.
c3 Ton pion soutient d4.
Nc6 Leur cavalier attaque aussi d4, avec le pion c5.
Nd2 Ton cavalier sort et garde l'œil sur c4 et e4.
Qb6 Leur dame attaque le pion b2, laissé seul par le fou.
Qb3 La bonne réponse : protéger b2 en proposant l'échange.
c4 Les noirs prennent de la place au lieu d'échanger.
Qc2 La dame garde un œil sur e4.
g6 Leur pion prépare Ff5 pour bloquer la diagonale.
e4 On avance un pion pour ouvrir le centre avant qu'ils soient prêts.`}]},
{id:'sicilienne',name:'Défense sicilienne',side:'b',level:'Avancé',idea:"Tu empêches d4 avec un pion de l'aile. La position devient déséquilibrée : les blancs attaquent au roi, toi à l'aile dame.",
trunk:`e4 Les blancs prennent le centre.
c5 Tu surveilles d4 sans imiter. S'ils poussent d4, tu échanges un pion de l'aile contre un pion central.`,
vars:[
{name:'Najdorf',idea:"Le petit coup a6 contrôle b5 et prépare e5 ou b5. C'était l'arme de Fischer et de Kasparov.",plan:"Attaque par ...b5, ...Cb6 et la colonne c. Vise aussi la poussée ...d5.",line:`Nf3 Leur cavalier prépare la venue d'un pion en d4.
d6 Ton pion surveille e5 et ouvre le fou c8.
d4 Les blancs ouvrent le jeu.
cxd4 Tu échanges ton pion c contre un pion central : tu as la majorité au centre.
Nxd4 Le cavalier va au centre, où il surveille beaucoup de cases.
Nf6 Ton cavalier attaque e4 et force les blancs à le défendre.
Nc3 Leur cavalier défend e4.
a6 Ce petit coup s'appelle la Najdorf : il empêche les pièces blanches de venir en b5, et ton pion pourra y aller.
Be3 Le fou sort. Avec la dame et le grand roque, ce plan s'appelle l'attaque anglaise.
e5 Ton pion chasse le cavalier et prend de la place.
Nb3 Le cavalier était attaqué par ton pion e5 : il se retire.
Be6 Le fou surveille d5, la case devenue faible.
f3 Leur pion protège e4 et prépare la venue d'un pion en g4.
Be7 Ton fou prépare le roque.
Qd2 Leur dame prépare le grand roque.
O-O Ton roi est prêt, la course commence.
O-O-O Les deux rois ne sont pas du même côté : chacun va avancer ses pions vers le roi de l'autre.
Nbd7 Le cavalier ira en b6 et soutient tout le centre.`},
{name:'Dragon',idea:"Ton fou en g7 vise toute la grande diagonale jusqu'à b2.",plan:"Ouvre des lignes vers le roi en c1. Ton fou g7 est ta meilleure pièce, ne l'échange pas.",line:`Nf3 Leur cavalier prépare la venue d'un pion en d4.
d6 Ton pion surveille e5.
d4 Les blancs ouvrent le centre pour sortir leurs pièces plus vite.
cxd4 Échange favorable au centre.
Nxd4 Le cavalier reprend, et se retrouve au milieu de l'échiquier.
Nf6 Ton cavalier attaque e4.
Nc3 Leur cavalier défend e4.
g6 Le Dragon : le fou va sur la grande diagonale.
Be3 Leur fou soutient d4 et prépare Dd2.
Bg7 Le fou vise d4, c3 et b2.
f3 Leur pion empêche Cg4 et protège e4.
O-O Le roi se met derrière le fou.
Qd2 Leur dame prépare Fh6 pour échanger ton fou.
Nc6 Ton cavalier attaque d4.
O-O-O Les blancs vont attaquer par h4 et h5.
d5 La réponse à une attaque sur l'aile : une frappe au centre.`},
{name:'Alapine 2.c3',idea:"Les blancs veulent un centre complet avec d4. Tu l'attaques immédiatement.",plan:"Le centre blanc est avancé : ton rôle est de le démolir pièce par pièce.",line:`c3 Leur pion prépare la venue d'un pion en d4 en gardant deux pions au centre.
Nf6 Tu attaques e4 : c3 n'est plus libre pour le cavalier blanc.
e5 Le pion avance et chasse ton cavalier.
Nd5 Ton cavalier est bien placé au centre. Pour le chasser, les blancs devraient encore jouer un pion.
d4 Les blancs construisent leur centre.
cxd4 Tu échanges un pion : leur centre devient plus petit, donc plus facile à attaquer.
Nf3 Leur cavalier sort avant de reprendre.
Nc6 Ton cavalier attaque d4 et e5.
cxd4 Le centre est rétabli.
d6 Tu attaques e5, la pointe du centre.
Bc4 Leur fou attaque ton cavalier.
Nb6 Il se retire en attaquant le fou.
Bb3 Le fou garde sa diagonale.
dxe5 Tu échanges un pion : les blancs ont moins de pions au centre.
d5 Les blancs poussent au lieu de reprendre.
Na5 Le cavalier fuit en visant le fou b3.
Nc3 Leur cavalier sort et soutient d5.
Nxb3 Tu gagnes les deux fous.`}]},
{id:'francaise',name:'Défense française',side:'b',level:'Intermédiaire',idea:"Tu laisses les blancs occuper le centre, puis tu l'attaques par d5 et c5. Solide, mais le fou c8 est à surveiller.",
trunk:`e4 Les blancs prennent le centre.
e6 Ton pion prépare la venue d'un pion en d5 avec un soutien. Le prix à payer : le fou c8 est enfermé.
d4 Les blancs ont maintenant deux pions au centre, e4 et d4.
d5 Tu attaques e4 aussitôt.`,
vars:[
{name:'Avance',idea:"Le centre est fermé. Tu attaques la base de la chaîne, le pion d4.",plan:"Bloque l'aile dame avec le cavalier en a5, puis attaque la tête e5 par ...f6.",line:`e5 Les blancs prennent de la place.
c5 La règle : on attaque une chaîne de pions par sa base, ici d4.
c3 Leur pion soutient d4.
Nc6 Ton cavalier attaque aussi d4.
Nf3 Leur cavalier protège aussi d4, puisque tu l'attaques.
Qb6 Ta dame vise d4 et b2 à la fois.
a3 Leur pion prépare la venue d'un pion en b4 pour prendre de la place.
c4 Tu empêches un pion d'aller en b4 : la prise en passant donnerait des cases faibles aux blancs.
Nbd2 Leur cavalier attaque c4.
Na5 Ton cavalier surveille b3 et verrouille l'aile.
Be2 Le fou sort et laisse la place au roque.
Bd7 Le fou sort par ici, il pourra aller en a4 ou soutenir b5.`},
{name:'Winawer',idea:"Le clouage en b4 abîme la structure blanche, en échange de tes cases noires.",plan:"Attaque les pions c doublés. Fais attention à ton roi : les blancs vont viser h7.",line:`Nc3 Leur cavalier défend e4.
Bb4 Tu gênes le cavalier : e4 est menacé.
e5 Le pion avance hors de danger.
c5 Tu frappes la base d4.
a3 Leur pion attaque le fou : il doit prendre ou reculer.
Bxc3+ Tu échanges pour doubler les pions blancs.
bxc3 La structure blanche est abîmée, mais ils ont deux fous.
Ne7 Le cavalier va vers f5 ou g6 et protège g7 indirectement.
Qg4 La dame attaque g7.
O-O Tu protèges g7 avec le roi.
Bd3 Le fou regarde h7, un pion important pour la sécurité de ton roi.
Nbc6 Tu sors tes pièces et augmentes la pression sur d4.`},
{name:"Variante d'échange",idea:"Position symétrique : ton fou c8 est libéré gratuitement.",plan:"Joue ...c6, ...Cbd7 et ...Te8. La position est égale, celui qui développe le mieux prend l'avantage.",line:`exd5 Les blancs échangent les pions au lieu d'avancer. Le jeu devient plus simple.
exd5 Bonne nouvelle : ton fou c8 est libre.
Nf3 Le cavalier sort vers le centre.
Nf6 Même idée de ton côté : le cavalier sort, et le roque approche.
Bd3 Le fou regarde h7, un pion important pour la sécurité de ton roi.
Bd6 Tu fais pareil : ton fou regarde h2, devant leur roi.
O-O Leur roi se met à l'abri, avant que la colonne e serve aux tours.
O-O Roque. La colonne e est la seule ouverte.
Bg5 Leur fou cloue ton cavalier.
Bg4 Tu cloues le leur : tout est symétrique.`}]},
{id:'caro-kann',name:'Défense Caro-Kann',side:'b',level:'Débutant',idea:"Comme la française, mais avec c6 : ton fou c8 peut sortir. Une structure très solide.",
trunk:`e4 Les blancs prennent le centre.
c6 Ton pion prépare la venue d'un pion en d5 sans enfermer le fou c8.
d4 Les blancs ont maintenant deux pions au centre, e4 et d4.
d5 Tu attaques e4.`,
vars:[
{name:'Classique',idea:"Tu échanges en e4 et tu sors le fou en f5 avant de jouer e6.",plan:"Position solide sans faiblesse : développe, roque, puis libère-toi par ...c5.",line:`Nc3 Leur cavalier défend e4.
dxe4 Tu échanges pour libérer ton jeu.
Nxe4 Le cavalier est central.
Bf5 Ton fou sort en attaquant le cavalier.
Ng3 Il se retire en attaquant le fou.
Bg6 Ton fou garde sa diagonale.
h4 Leur pion menace h5 pour enfermer le fou.
h6 Tu lui donnes la case h7.
Nf3 Leur cavalier vise e5.
Nd7 Tu surveilles e5 pour empêcher le cavalier de s'y installer.
h5 Leur pion prend de la place.
Bh7 Le fou est en sécurité.
Bd3 Les blancs échangent ton bon fou.
Bxd3 Tu échanges une pièce active.
Qxd3 La dame reprend, et se retrouve active au centre.
e6 Structure solide, et le fou c8 n'est plus un souci.`},
{name:'Avance',idea:"Ton fou sort en f5 et tu attaques d4 avec c5, comme dans une française améliorée.",plan:"Développe avec ...Ce7 et ...Cbc6, puis mets la pression sur le pion e5.",line:`e5 Leur pion prend de la place.
Bf5 La différence avec la française : le fou est dehors.
Nf3 Le cavalier sort et soutient les pions d4 et e5.
e6 Maintenant tu peux fermer.
Be2 Leur fou prépare le roque.
c5 Tu attaques la base d4.
Be3 Leur fou soutient d4.
cxd4 Tu ouvres la colonne c.
Nxd4 Le cavalier attaque ton fou f5.
Ne7 Tu protèges f5 en sortant.
O-O Leur roi est à l'abri, et la tour entre en jeu.
Nbc6 Ton cavalier attaque aussi d4 et e5.`},
{name:"Variante d'échange",idea:"Structure ouverte et claire. Attention à la pression sur b7.",plan:"Lance l'attaque de minorité : pousse b5 puis b4 pour affaiblir c3.",line:`exd5 Les blancs échangent : une colonne s'ouvre pour chacun, e pour eux, c pour toi.
cxd5 Tu reprends vers le centre.
Bd3 Leur fou empêche Ff5.
Nc6 Ton cavalier attaque d4.
c3 Leur pion soutient d4.
Nf6 Le cavalier sort et surveille e4.
Bf4 Le fou prend la bonne diagonale.
Bg4 Ton fou sort avant e6.
Qb3 Leur dame attaque b7, laissé seul par le fou.
Qd7 Ta dame protège b7 en gardant tout en place.
Nd2 Le cavalier sort. Peu importe si ton fou le gêne en b4.
e6 Tes pions se protègent l'un l'autre.`}]},
{id:'scandinave',name:'Défense scandinave',side:'b',level:'Débutant',idea:"Tu attaques e4 dès le premier coup. Peu de théorie à apprendre, des plans clairs.",
trunk:`e4 Les blancs prennent le centre.
d5 Tu attaques ce pion immédiatement.
exd5 La prise est le meilleur coup.`,
vars:[
{name:'2...Dxd5 et ...Da5',idea:"La dame sort tôt, mais trouve une bonne case en a5.",plan:"Structure c6 et e6, comme une Caro-Kann. Développe tout, puis cherche ...c5.",line:`Qxd5 Tu reprends avec la dame.
Nc3 Leur cavalier sort en l'attaquant.
Qa5 Une case sûre, qui gêne le cavalier c3.
d4 Les blancs prennent le centre.
Nf6 Ton cavalier sort et surveille e4 et d5.
Nf3 Le cavalier sort et protège d4.
c6 Ton pion donne une retraite à la dame et surveille d5.
Bc4 Le fou vise f7, la case que seul ton roi défend.
Bf5 Ton fou sort avant e6.
Bd2 Leur fou menace un saut du cavalier qui attaquerait ta dame.
e6 Tu fermes la diagonale du fou c4 et prépares Fb4.`},
{name:'Moderne 2...Cf6',idea:"Tu reprends avec le cavalier pour ne pas exposer la dame.",plan:"Le fou g7 et les cavaliers attaquent d4. Prépare ...e5.",line:`Nf6 Tu attaques d5 en sortant.
d4 Les blancs rendent le pion pour le centre.
Nxd5 Tu récupères le pion.
Nf3 Le cavalier sort et protège d4.
g6 Ton fou va viser d4.
c4 Leur pion chasse le cavalier.
Nb6 Il attaque c4.
Nc3 Leur cavalier renforce le centre.
Bg7 Ton fou attaque d4.
h3 Leur pion empêche Fg4.
O-O Ton roi est à l'abri. Tu peux maintenant attaquer leur centre.
Be3 Leur fou soutient d4.
Nc6 Ton cavalier vise d4 aussi, et ton pion pourra bientôt aller en e5.`}]},
{id:'est-indienne',name:'Défense est-indienne',side:'b',level:'Avancé',idea:"Contre d4, tu laisses le centre aux blancs, tu roques, puis tu le frappes avec e5 ou c5. Souvent une attaque féroce sur le roi blanc.",
trunk:`d4 Les blancs prennent le centre.
Nf6 Ton cavalier empêche un pion d'aller en e4 pour l'instant.
c4 Leur pion prend de la place.
g6 Ton pion fait une place au fou en g7.
Nc3 Leur cavalier prépare la venue d'un pion en e4.
Bg7 Ton fou vise la grande diagonale.
e4 Les blancs ont un centre énorme : c'est ta cible.
d6 Ton pion empêche un pion d'aller en e5 et prépare ta contre-attaque.`,
vars:[
{name:'Classique',idea:"Centre fermé : les blancs jouent à l'aile dame, toi tu attaques le roi.",plan:"Tour en f6 puis g6, pions h5 et g4 : l'assaut du roi blanc.",line:`Nf3 Le cavalier sort et protège d4, que ton fou g7 attaquera.
O-O Leur roi se met à l'abri avant que le combat commence.
Be2 Leur fou prépare le roque.
e5 Tu frappes le centre.
O-O Prendre e5 ne gagne rien : tu récupères le pion.
Nc6 Tu forces les blancs à décider.
d5 Ils ferment le centre.
Ne7 Le cavalier part vers l'aile roi.
Ne1 Leur cavalier libère f3 et vise d3.
Nd7 Tu dégages la route du pion f.
Be3 Leur fou regarde vers l'aile dame.
f5 L'attaque commence.
f3 Leur pion soutient e4.
f4 Tu chasses le fou et prends de la place.
Bf2 Ton pion f4 attaquait ce fou : il se retire.
g5 La vague de pions avance vers le roi blanc.`},
{name:'Sämisch',idea:"Les blancs blindent e4 avec f3. Tu réponds par c5.",plan:"Si le centre s'ouvre, ton fou g7 devient terrible. Cherche ...b5.",line:`f3 Leur pion protège e4 et prépare Fe3 avec Dd2.
O-O Ton roi se met à l'abri derrière le fou g7, avant de frapper le centre.
Be3 Leur fou sort et soutient d4.
c5 Tu frappes d4. C'est un vrai sacrifice de pion, qui donne de l'activité.
Nge2 Les blancs soutiennent d4 au lieu de prendre.
Nc6 Tu ajoutes de la pression.
Qd2 Leur dame prépare Fh6 et le grand roque.
a6 Ton pion prépare la venue d'un pion en b5 à l'aile dame.`},
{name:'Quatre pions',idea:"Les blancs avancent tout. Leur centre est grand mais fragile.",plan:"Ouvre la colonne e et occupe-la avec ta tour.",line:`f4 Les blancs ont quatre pions côte à côte au centre. C'est beaucoup, mais il faudra tous les protéger.
O-O Ne panique pas, roque d'abord.
Nf3 Le cavalier sort et soutient les pions d4 et e5.
c5 Tu attaques d4.
d5 Les blancs avancent au lieu d'échanger : ils prennent de la place, mais leur pion d5 devient une cible.
e6 Tu attaques le nouveau pion d5.
Be2 Leur fou prépare le roque.
exd5 Tu ouvres la colonne e.
cxd5 Leur pion reprend vers le centre.
Re8 Ta tour attaque e4.`}]}
];
// m: suite de coups menant à la position ; fen: position directe
const PUZZLES=[
{t:'Le mat du couloir',th:'Mat en 1',fen:'6k1/5ppp/8/8/8/8/5PPP/4R1K1 w - - 0 1',s:`Re8 La tour attaque toute la rangée 8.`,why:"Le roi est enfermé par ses propres pions f7, g7 et h7. Aucune pièce noire ne peut s'interposer. Pour l'éviter dans tes parties, avance un pion comme h6 : cela donne de l'air au roi."},
{t:'Le baiser de la dame',th:'Mat en 1',fen:'5rk1/5p1p/5PpQ/8/8/8/5PPP/6K1 w - - 0 1',s:`Qg7 La dame se colle au roi, protégée par le pion f6.`,why:"Le roi ne peut pas prendre la dame car le pion f6 la défend. Collée à lui, elle contrôle toutes ses cases de fuite. Un pion en f6 près du roque est un avantage énorme."},
{t:'Le mat du berger',th:'Mat en 1',m:'e4 e5 Bc4 Nc6 Qh5 Nf6',s:`Qxf7 La dame prend f7, protégée par le fou c4.`,why:"f7 n'est défendu que par le roi, et le roi ne peut pas prendre une pièce protégée. Les noirs devaient jouer ...g6 ou ...De7 avant de sortir le cavalier."},
{t:'Le mat du sot',th:'Mat en 1',m:'f3 e5 g4',s:`Qh4 La dame donne échec sur la diagonale h4-e1.`,why:"En avançant f et g, les blancs ont ouvert la diagonale de leur roi et bouché ses sorties. C'est le mat le plus rapide possible : ne pousse pas le pion f sans raison au début."},
{t:'Le mat arabe',th:'Mat en 1',fen:'7k/1R6/p4N2/8/8/8/5PPP/6K1 w - - 0 1',s:`Rh7 La tour vient coller le roi, protégée par le cavalier.`,why:"Le cavalier fait deux choses : il protège la tour en h7 et il contrôle g8. La tour couvre g7. C'est l'un des plus vieux mats connus."},
{t:'Les épaulettes',th:'Mat en 1',fen:'3rkr2/pp4pp/8/8/8/1Q6/5PPP/6K1 w - - 0 1',s:`Qe6 La dame se place face au roi, à deux cases.`,why:"Les tours en d8 et f8 bloquent leur propre roi, comme des épaulettes. La dame contrôle d7, e7 et f7 : il ne reste rien."},
{t:"Le cavalier étouffeur",th:'Mat en 1',m:'e4 c6 d4 d5 Nc3 dxe4 Nxe4 Nd7 Qe2 Ngf6',s:`Nd6 Le cavalier donne échec en plein cœur du camp noir.`,why:"Le pion e7 voudrait prendre, mais il est cloué par la dame en e2 : bouger exposerait le roi. Et toutes les cases du roi sont occupées par ses propres pièces."},
{t:'Piège du gambit Budapest',th:'Mat en 1',m:'d4 Nf6 c4 e5 dxe5 Ng4 Bf4 Nc6 Nf3 Bb4+ Nbd2 Qe7 a3 Ngxe5 axb4',s:`Nd3 Le cavalier donne mat au milieu des pièces blanches.`,why:"Le pion e2 est cloué par la dame noire en e7, donc il ne peut pas prendre en d3. Le roi est étouffé par ses pièces. Les blancs ont pris le fou sans regarder la menace."},
{t:'Le mat étouffé',th:'Mat en 2',fen:'r4r1k/pp4pp/7N/8/2Q5/8/5PPP/6K1 w - - 0 1',s:`Qg8 On sacrifie la dame ! Le roi ne peut pas la prendre : le cavalier la protège.
Rxg8 La tour est forcée de prendre, et elle bouche la dernière case du roi.
Nf7 Le cavalier saute par-dessus tout le monde.`,why:"Après le sacrifice, le roi est entouré par sa tour et ses deux pions. Il ne peut plus bouger, et on ne peut pas s'interposer devant un cavalier."},
{t:'Forcer le couloir',th:'Mat en 2',fen:'2rr2k1/5ppp/8/8/8/8/3Q1PPP/3R2K1 w - - 0 1',s:`Qxd8 On donne la dame pour supprimer un gardien de la rangée 8.
Rxd8 La seconde tour doit reprendre.
Rxd8 La tour termine sur la rangée 8.`,why:"Compte les attaquants et les défenseurs de d8 : deux contre deux, mais c'est toi qui prends en dernier. Et le roi n'a pas d'air derrière ses pions."},
{t:"Le mat d'Anastasie",th:'Mat en 2',fen:'5r1k/1p2Nppp/8/7Q/8/2R5/5PPP/6K1 w - - 0 1',s:`Qxh7 La dame attire le roi sur la colonne h.
Kxh7 Le roi doit prendre : il n'a pas d'autre coup.
Rh3 La tour donne mat sur la colonne ouverte.`,why:"Le cavalier e7 contrôle g8 et g6, les deux sorties du roi. Son propre pion g7 bouche la dernière. Il suffisait d'ouvrir la colonne h."},
{t:'Le mat de Boden',th:'Mat en 2',fen:'2kr3r/pp1n1ppp/2p5/8/5B2/5Q2/PPP1BPPP/4K2R w - - 0 1',s:`Qxc6 La dame casse le mur de pions devant le roi.
bxc6 Seule façon de parer l'échec.
Ba6 Le second fou arrive en diagonale.`,why:"Les deux fous se croisent comme des ciseaux : celui de f4 tient b8 et c7, celui de a6 donne échec et tient b7. Le roi est bloqué par sa tour et son cavalier."},
{t:"La partie de l'Opéra",th:'Mat en 2',m:'e4 e5 Nf3 d6 d4 Bg4 dxe5 Bxf3 Qxf3 dxe5 Bc4 Nf6 Qb3 Qe7 Nc3 c6 Bg5 b5 Nxb5 cxb5 Bxb5+ Nbd7 O-O-O Rd8 Rxd7 Rxd7 Rd1 Qe6 Bxd7+ Nxd7',s:`Qb8 Morphy donne sa dame pour détourner le cavalier.
Nxb8 Le cavalier doit prendre la dame, et il quitte la colonne d.
Rd8 La tour, protégée par le fou g5, termine.`,why:"Le cavalier d7 était le seul à fermer la colonne d. Une fois détourné, la tour et le fou suffisent. Morphy, Paris, 1858 : chaque pièce blanche a participé."},
{t:'Dame et tour en h',th:'Mat en 3',fen:'r4rk1/1p2q1p1/p3p1P1/3p4/8/1P6/P1P2P2/3QK2R w - - 0 1',s:`Rh8 La tour se sacrifie pour attirer le roi en h8.
Kxh8 Le roi doit prendre : il n'a pas d'autre coup.
Qh5 La dame arrive avec échec, sans laisser de répit.
Kg8 Le roi n'a pas d'autre case.
Qh7 Mat, protégé par le pion g6.`,why:"La tour bouchait la colonne h pour la dame. En la sacrifiant avec échec, tu libères la place sans laisser aux noirs le temps de réagir. Le pion g6 tient f7 et h7."},
{t:'Le mat de Réti',th:'Mat en 3',m:'e4 c6 d4 d5 Nc3 dxe4 Nxe4 Nf6 Qd3 e5 dxe5 Qa5+ Bd2 Qxe5 O-O-O Nxe4',s:`Qd8 La dame attire le roi sur la colonne d.
Kxd8 Le roi doit prendre : il n'a pas d'autre coup.
Bg5 Échec double : la tour et le fou attaquent en même temps.
Kc7 Le roi doit bouger, c'est la règle contre un échec double.
Bd8 Le fou donne mat, protégé par la tour.`,why:"Contre un échec double, on ne peut ni prendre ni s'interposer : seul le roi peut bouger. Ici, chaque fuite mène au mat. Réti contre Tartakover, Vienne, 1910."},
{t:'Le mat de Légal',th:'Mat en 3',m:'e4 e5 Nf3 d6 Bc4 Bg4 Nc3 g6',s:`Nxe5 On ignore le clouage ! Le cavalier part et laisse la dame.
Bxd1 Les noirs prennent la dame, et perdent. Avec ...dxe5, Dxg4 gagnait un pion.
Bxf7 Échec, protégé par le cavalier e5.
Ke7 Le roi n'a pas d'autre case.
Nd5 Deux cavaliers et un fou donnent le mat.`,why:"Un clouage sur la dame n'est pas absolu : on a le droit de bouger. Si les noirs prennent la dame, c'est mat. Sinon, tu gardes un pion de plus."},
{t:'La fourchette royale',th:'Fourchette',fen:'6k1/pp3ppp/2q5/3N4/8/8/PP3PPP/6K1 w - - 0 1',s:`Ne7 Le cavalier attaque le roi et la dame en même temps.
Kf8 Le roi doit bouger, et attaque le cavalier.
Nxc6 On gagne la dame.`,why:"L'échec oblige le roi à répondre, donc la dame reste en prise. Cherche les cases d'où ton cavalier touche deux pièces à la fois, en commençant par celles qui donnent échec."},
{t:'Le clouage gagnant',th:'Clouage',fen:'4k3/pp3ppp/8/4q3/8/2N5/PP3PPP/R4K2 w - - 0 1',s:`Re1 La tour cloue la dame contre son roi.
Qxe1 La dame ne peut pas quitter la colonne : elle prend au moins la tour.
Kxe1 Le roi reprend la dame.`,why:"Derrière la dame, il y a le roi : elle n'a pas le droit de sortir de la colonne e. Tu échanges ta tour contre une dame, et il te reste un cavalier de plus. Ton roi en f1 protégeait la tour : sans lui, ce coup perdrait."},
{t:"L'enfilade",th:'Enfilade',fen:'8/1q6/8/3k4/8/8/4B1P1/6K1 w - - 0 1',s:`Bf3 Le fou donne échec au roi. La dame est juste derrière.
Kc5 Le roi doit quitter la diagonale.
Bxb7 La dame n'a plus de bouclier.`,why:"L'enfilade est un clouage à l'envers : la pièce la plus précieuse est devant, elle doit partir, et on prend ce qui est derrière. Il te reste un pion, que tu peux amener au bout."},
{t:"L'échec à la découverte",th:'Découverte',m:'e4 e5 Nf3 Nf6 Nxe5 Nxe4 Qe2 Nf6',s:`Nc6 Le cavalier part, et la dame e2 donne échec derrière lui.
Be7 Les noirs mettent un fou devant leur roi.
Nxd8 La dame tombe.`,why:"Une seule pièce bouge, mais deux attaquent. Les noirs doivent s'occuper de l'échec et le cavalier fait ce qu'il veut. Dans la défense russe, il faut chasser le cavalier avec ...d6 avant de prendre e4."},
{t:"L'arche de Noé",th:'Pièce enfermée',alt:{6:'Be6'},m:'e4 e5 Nf3 Nc6 Bb5 a6 Ba4 d6 d4 b5 Bb3 Nxd4 Nxd4 exd4 Qxd4',s:`c5 Le pion attaque la dame : elle doit partir.
Qd5 Elle menace la tour a8 et f7.
Be6 Le fou bloque ses deux menaces, et il attaque encore la dame.
Qc6 Échec, le dernier espoir.
Bd7 Le fou se met devant le roi, et il attaque toujours la dame.
Qd5 La dame revient.
c4 Le fou b3 est enfermé par les pions.`,why:"Le fou n'a plus aucune case : a4, c4 et les pions blancs l'entourent. À chaque coup, les noirs attaquaient la dame, et elle devait bouger. Les blancs ne devaient pas reprendre en d4 avec elle."},
{t:"Le piège de l'éléphant",th:'Faux clouage',alt:{4:'Kxd8'},m:'d4 d5 c4 e6 Nc3 Nf6 Bg5 Nbd7 cxd5 exd5 Nxd5',s:`Nxd5 Le cavalier semblait cloué, mais on prend quand même !
Bxd8 Les blancs prennent la dame.
Bb4 Échec : les blancs n'ont qu'une seule réponse.
Qd2 La dame doit se mettre devant son roi.
Bxd2 On récupère la dame.
Kxd2 Le roi reprend.
Kxd8 On prend le fou : une pièce de plus.`,why:"Fais les comptes : les noirs donnent la dame et un pion, et récupèrent la dame, un cavalier et un fou. À la fin, ils ont une pièce de plus. Un clouage sur la dame peut toujours se rompre s'il y a un échec au bout."},
{t:'Le sacrifice grec',th:'Attaque du roi',fen:'rnbq1rk1/ppp1nppp/4p3/3pP3/1b1P4/2NB1N2/PPP2PPP/R1BQK2R w KQ - 0 1',s:`Bxh7 Le fou ouvre la maison du roi.
Kxh7 Les noirs prennent.
Ng5 Le cavalier arrive avec échec et libère la dame.
Kg8 Le roi rentre.
Qh5 La dame menace mat en h7.`,why:"Trois conditions rendent ce sacrifice bon : le fou prend h7, le cavalier peut aller en g5 et la dame en h5, et aucun cavalier noir ne défend depuis f6. Le pion e5 garantit la dernière."},
{t:'Attaquer la pièce clouée',th:'Clouage',fen:'4k3/ppp2ppp/2n5/1B6/3P4/8/PPP2PPP/4K3 w - - 0 1',s:`d5 Le pion attaque le cavalier, qui ne peut pas bouger.
a6 Les noirs tentent une contre-attaque.
dxc6 On gagne le cavalier.`,why:"Le fou cloue le cavalier contre le roi. Une pièce clouée ne peut pas fuir : attaque-la avec ce que tu as de moins cher, idéalement un pion."},
{t:'La percée de pions',th:'Finale',fen:'8/ppp5/8/PPP5/7k/8/8/7K w - - 0 1',s:`b6 Le pion du milieu se sacrifie d'abord.
axb6 Si le pion c prend, c'est a6 qui passe.
c6 Deuxième sacrifice, de l'autre côté.
bxc6 Forcé, sinon le pion c devient une dame.
a6 La route du pion a est libre.`,why:"Le roi noir est trop loin pour arrêter le pion a. Tu as donné deux pions, mais dans une course, seul compte le pion qui arrive au bout."},
{t:'La tour en arrière-garde',th:'Finale',fen:'R7/P4k2/8/8/8/8/r7/6K1 w - - 0 1',s:`Rh8 La tour quitte a8 : le pion menace de devenir une dame.
Rxa7 Les noirs doivent prendre le pion.
Rh7 Échec : la tour noire est derrière le roi, sur la même rangée.`,why:"C'est une enfilade sur la rangée 7. Le roi doit partir et la tour a7 tombe. Dans cette finale, le roi noir doit rester en g7 ou h7 pour l'éviter."}
];
const MATES=[
{id:'Q',name:'Roi et dame',pcs:'Q',max:10,key:'8/8/8/4k3/8/8/8/KQ6 w - - 0 1',fin:'4k3/4Q3/4K3/8/8/8/8/8 b - - 0 1',
idea:"La dame seule enferme le roi sur un bord. Ton roi vient ensuite l'aider à finir.",
steps:["Place la dame à un saut de cavalier du roi noir, donc en L : la cage est créée.","À chaque fois qu'il bouge, copie son mouvement avec la dame. La cage rétrécit.","Quand il est coincé sur le bord, arrête la dame. Laisse-lui deux cases.","Rapproche ton roi, puis donne mat avec la dame collée au roi ou sur la rangée du bord."],
trap:"Le pat ! Si le roi noir n'a plus de case et n'est pas en échec, la partie est nulle. Laisse-lui toujours une case tant que ce n'est pas mat."},
{id:'RR',name:'Deux tours',pcs:'RR',max:7,key:'8/8/8/3k4/8/8/8/RR4K1 w - - 0 1',fin:'R3k3/1R6/8/8/8/8/8/6K1 b - - 0 1',
idea:"L'escalier : les tours repoussent le roi rangée par rangée, sans l'aide de ton roi.",
steps:["Une tour coupe une rangée : le roi ne peut plus la franchir.","L'autre tour donne échec sur la rangée suivante. Le roi recule.","Les tours alternent, comme sur un escalier.","Si le roi attaque une tour, envoie-la à l'autre bout de sa rangée."],
trap:"Ne laisse pas le roi s'approcher de tes tours. Garde-les loin de lui, et sur deux colonnes différentes pour qu'elles ne se gênent pas."},
{id:'R',name:'Roi et tour',pcs:'R',max:16,key:'8/8/8/4k3/8/8/8/R3K3 w - - 0 1',fin:'R3k3/8/4K3/8/8/8/8/8 b - - 0 1',
idea:"La tour dessine une boîte, ton roi la pousse. Il faut les deux pièces ensemble.",
steps:["Avec la tour, coupe le roi noir : il est enfermé dans une boîte.","Rapproche ton roi pour soutenir la tour et prendre l'opposition (face à face, une case entre les deux).","Quand les rois sont face à face, un échec de tour fait reculer le roi noir d'une rangée.","S'ils ne sont pas face à face, joue un coup d'attente avec la tour, sur la même ligne."],
trap:"Ne donne pas échec trop tôt : un échec sans l'opposition laisse le roi s'échapper de la boîte. Vérifie aussi que ta tour n'est pas en prise."},
{id:'BB',name:'Deux fous',pcs:'BB',max:19,key:'8/8/8/4k3/8/8/8/2B1KB2 w - - 0 1',fin:'7k/8/4BBK1/8/8/8/8/8 b - - 0 1',
idea:"Côte à côte, les deux fous forment un mur en diagonale. On pousse le roi dans un coin.",
steps:["Centralise tes fous sur deux diagonales voisines : ils forment un mur.","Amène ton roi : il prend les cases que les fous laissent libres.","Réduis la cage diagonale par diagonale, vers n'importe quel coin.","Dans le coin, ton roi doit être à un saut de cavalier du coin (g6 ou f7 pour h8). Puis échec, échec, mat."],
trap:"Près du coin, le pat guette. Joue un coup d'attente avec un fou si le roi noir risque de ne plus avoir de case."},
{id:'BN',name:'Fou et cavalier',pcs:'BN',max:33,key:'5k2/5N2/5K2/8/4B3/8/8/8 w - - 0 1',fin:'k7/8/NK6/8/4B3/8/8/8 b - - 0 1',
idea:"Le mat le plus difficile. Il n'est possible que dans un coin de la couleur du fou.",
steps:["Centralise tout, puis pousse le roi vers un bord. Il ira se cacher dans le mauvais coin, celui que ton fou ne contrôle pas.","Depuis ce coin, fais la manœuvre en W du cavalier : f7, e5, d7, c5, b7.","Le cavalier et le roi ferment la bande, le fou prend les cases de sa couleur. Le roi noir glisse vers le bon coin.","Dans le bon coin : le fou donne échec, puis échec et mat."],
trap:"Le roi va essayer de s'enfuir au milieu de la manœuvre. Ne panique pas : le cavalier va en d7, et le fou lui coupe la route. Tu as 50 coups, c'est assez."}
];
if(typeof module!=='undefined')module.exports={OPENINGS,PUZZLES,MATES};
