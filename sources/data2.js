OPENINGS.push(
{id:'alien',name:'Gambit Alien',side:'w',level:'Piège',idea:"Contre la Caro-Kann, tu sacrifies un cavalier en f7 dès le sixième coup. C'est un mauvais coup si les noirs répondent bien, et un piège redoutable s'ils se trompent.",
trunk:`e4 On prend le centre.
c6 Cette réponse s'appelle la Caro-Kann : les noirs se préparent à avancer en d5.
d4 On prend tout le centre avec deux pions.
d5 Les noirs attaquent e4.
Nc3 On défend e4.
dxe4 Les noirs prennent : ton cavalier va pouvoir venir en e4.
Nxe4 Le cavalier est au centre.
Nf6 Les noirs proposent l'échange des cavaliers.
Ng5 Au lieu d'échanger, le cavalier vise f7.
h6 Le coup naturel : chasser le cavalier. C'est ce qu'on attend !
Nxf7 Tu laisses prendre ton cavalier exprès : le roi noir va devoir sortir. Ça s'appelle le gambit Alien.
Kxf7 Il attaquait la dame et la tour, donc la prise est forcée.`,
vars:[
{name:'Contre 7...Ff5 : le mat',idea:"Le développement le plus naturel des noirs peut finir en mat cinq coups plus tard.",plan:"Si les noirs évitent le mat, garde le cavalier en e5 et ouvre la colonne g avec g5.",line:`Nf3 On vise tout de suite e5.
Bf5 Les noirs sortent leur fou. Ça paraît normal, mais c'est dangereux ici.
Ne5+ Le cavalier arrive avec échec.
Kg8 Le roi rentre, mais il est enfermé.
Bc4+ Le fou prend la grande diagonale vers le roi.
e6 Leur pion bloque l'échec. Cd5 était plus solide.
g4 On attaque le fou f5, et surtout on vise le défenseur du pion e6.
Bh7 L'erreur qui paraît logique : le fou bouche la case h7 de son roi.
Bxe6# Mat ! Le roi est étouffé par ses propres pièces en f8, g7, h7 et h8.`},
{name:'Contre 7...Fg4',idea:"Les noirs clouent ton cavalier, mais ce clouage ne tient pas.",plan:"Tu as récupéré ta pièce et le roi noir reste mal placé. Joue simplement : 0-0, Te1, et vise e6.",line:`Nf3 Ton cavalier prépare Ce5.
Bg4 Les noirs immobilisent ton cavalier sur la dame.
Ne5+ Le clouage ne compte pas : le cavalier part avec échec.
Kg8 Le roi retourne se cacher, mais sa tour h8 reste enfermée derrière lui.
Nxg4 On récupère la pièce.
Nxg4 Les noirs reprennent ton cavalier. Leur cavalier est maintenant attaqué par ta dame.
Bc4+ Avant de reprendre la pièce, on donne d'abord échec.
e6 Leur pion bloque l'échec.
Qxg4 Matériel récupéré avec un pion de plus, et e6 est attaqué deux fois.`},
{name:'Contre 7...e6',idea:"Les noirs jouent solide. Tu as une pièce de moins, contre un pion et un roi noir gêné.",plan:"Installe un cavalier en e5, joue De2 et prépare c3 suivi de Fc2 et Dd3 pour viser h7.",line:`Nf3 Ton cavalier prépare Ce5.
e6 Leur pion ouvre une sortie au fou et donne de l'air au roi.
Bd3 Le fou vise g6 et h7, les cases affaiblies.
Bd6 Les noirs surveillent e5.
O-O Ton roi est à l'abri, pas le leur.
Nbd7 Leur cavalier protège aussi e5.
Re1 La tour regarde e6, leur point faible.
Re8 Ils protègent e6.
c3 On protège mieux d4 pour attaquer tranquillement ensuite.`},
{name:'Contre 7...c5, la meilleure défense',idea:"Les noirs contre-attaquent au centre. Il faut connaître cette ligne pour ne pas s'effondrer.",plan:"Le cavalier en g6 est très gênant. Attaque e6 avec Te1 et la dame, sans échanger les dames.",line:`Nf3 Ton cavalier prépare Ce5.
c5 La réaction la plus forte : frapper le centre.
Bc4+ On prend la diagonale avec échec.
e6 Leur pion bloque l'échec.
Ne5+ Le cavalier rejoint l'attaque.
Kg8 Le roi retourne se cacher, mais sa tour h8 reste enfermée derrière lui.
Ng6 Le cavalier attaque la tour h8, et elle n'a que h7.
cxd4 Les noirs prennent un second pion.
O-O On sort une pièce plutôt que de prendre la tour trop vite.
Bd6 Les noirs sortent leur fou et le gardent près de leur roi.
Qd3 La dame vise g6 et la diagonale vers h7.`}]},
{id:'moderne',name:'Défense moderne',side:'b',level:'Intermédiaire',idea:"Tu laisses les blancs prendre tout le centre et tu l'attaques de loin avec le fou en g7. Souple : tu gardes ton cavalier g8 et ton roi en réserve.",
trunk:`e4 Les blancs prennent le centre.
g6 Tu fais une place au fou en g7.
d4 Ils prennent tout le centre.
Bg7 Ton fou vise d4 et toute la grande diagonale.`,
vars:[
{name:'Le Tigre, contre Fe3',idea:"Le schéma ...a6 et ...b5 gagne de l'espace à l'aile dame avant de développer.",plan:"Joue ...Cd7, ...Fb7 et ...c5. Ne roque pas trop tôt : les blancs veulent attaquer ce côté.",line:`Nc3 Leur cavalier soutient e4.
d6 Ton pion surveille e5.
Be3 Les blancs préparent Dd2 et Fh6.
a6 Le coup du Tigre : prépare la venue d'un pion en b5.
Qd2 Leur dame prépare le grand roque.
b5 Tu prends de la place et menaces b4.
f3 Leur pion renforce e4.
Nd7 Ton cavalier prépare Fb7 et c5, en gardant g8 pour plus tard.
O-O-O Ils roquent du côté où tes pions avancent.
Bb7 Le second fou vise e4.
h4 Leur attaque commence.
h5 Tu bloques l'avancée du pion en h5. Règle utile dans cette ouverture.`},
{name:"Contre l'attaque autrichienne",idea:"Les blancs jouent f4 et veulent t'étouffer. Tu réponds par l'aile dame puis c5.",plan:"Quand e5 arrive, réponds par ...c5 : leur centre se fissure.",line:`Nc3 Leur cavalier soutient e4.
d6 Ton pion surveille e5.
f4 Les blancs occupent tout le centre avec leurs pions.
a6 Tu prépares la venue d'un pion en b5.
Nf3 Leur cavalier sort et soutient e5.
b5 Tu prends de la place et menaces b4.
Bd3 Leur fou protège e4.
Bb7 Ton fou attaque e4.
O-O Leur roi est à l'abri.
Nd7 Ton cavalier prépare la venue d'un pion en c5.
e5 Les blancs avancent et ferment ton fou g7.
c5 La réponse à connaître : tu frappes la base d4.`},
{name:'Contre le système classique',idea:"Les blancs se développent calmement. Tu as le temps de tout installer.",plan:"Cherche ...c5 et la case c4 pour ton cavalier.",line:`Nf3 Le cavalier sort et protège d4.
d6 Ton pion surveille e5.
Be2 Leur fou prépare le roque.
Nf6 Ton cavalier sort et attaque e4.
Nc3 Leur cavalier défend e4.
O-O Ton roi est en sécurité.
O-O Leur roi est à l'abri aussi. La partie peut commencer au centre.
c6 Ton pion surveille d5 et prépare la venue d'un pion en b5.
a4 Les blancs empêchent un pion d'aller en b5.
Nbd7 Ton cavalier prépare la venue d'un pion en e5.
Re1 Leur tour soutient e4.
e5 Tu frappes enfin le centre.`},
{name:'Contre c4',idea:"Les blancs prennent encore plus d'espace. Vise la case d4 avec tes pièces.",plan:"Centre fermé : joue ...f5 comme dans l'est-indienne.",line:`c4 Les blancs ont maintenant trois pions au centre.
d6 Ton pion surveille e5.
Nc3 Leur cavalier soutient le centre.
Nc6 Tu attaques d4 tout de suite.
Be3 Leur fou défend d4.
e5 Tu obliges les blancs à décider.
d5 Ils avancent : le centre est fermé, et la case d4 se libère pour ton cavalier.
Nd4 Ton cavalier s'installe au milieu de leur position.
Nge2 Ils veulent l'échanger.
Nxe2 Tu échanges avant de perdre un pion.
Bxe2 Ils reprennent avec le fou. Tu as échangé une pièce sans perdre de temps.
f5 La poussée typique : tu attaques la base du centre.`}]},
{id:'contre-alien',vs:'alien',name:'Contrer le gambit Alien',side:'b',level:'Utile',idea:"Tu joues la Caro-Kann et on te sacrifie un cavalier en f7. Reste calme : avec les bons coups, tu gardes la pièce de plus.",
trunk:`e4 Les blancs prennent le centre.
c6 C'est ta défense, la Caro-Kann : tu te prépares à avancer en d5.
d4 Les blancs ont maintenant deux pions au centre.
d5 Tu attaques e4.
Nc3 Ils défendent e4 avec leur cavalier.
dxe4 Tu prends, pour pouvoir sortir tes pièces librement.
Nxe4 Ils reprennent avec le cavalier, qui arrive au centre.
Nf6 Tu proposes l'échange.
Ng5 Attention, le piège se prépare en f7.`,
vars:[
{name:'Accepter, puis 7...c5',idea:"La réponse la plus forte : prendre la pièce et casser le centre.",plan:"Rends du matériel si nécessaire et échange les dames : sans dames, ton roi ne craint plus rien.",line:`h6 Tu demandes au cavalier ce qu'il veut.
Nxf7 Voilà le gambit : ils donnent un cavalier contre un pion, pour faire sortir ton roi.
Kxf7 Tu acceptes, tu n'as pas le choix.
Nf3 Ils visent e5.
c5 Le meilleur coup : leur centre disparaît, et l'attaque avec lui.
Bc4+ Le fou donne échec sur la diagonale. Un pion en e6 va la fermer.
e6 Tu fermes la diagonale.
Ne5+ Un second échec. Garde ton calme : ton roi a une bonne case en g8.
Kg8 Le roi rentre.
Ng6 Ils attaquent ta tour.
cxd4 Tu ne t'inquiètes pas : une tour enfermée vaut moins que le centre.
O-O Ils mettent leur roi à l'abri. Toi, tu as toujours une pièce de plus.
Bd6 Tu sors tes pièces et vises h2.
Qd3 Ils soutiennent g6.
Nc6 Toutes tes pièces sortent. Tu as l'avantage.`},
{name:'Accepter, puis 7...e6',idea:"La version simple à retenir : fermer la diagonale avant tout.",plan:"Mets ton roi en g8, développe la dame en c7 et prépare ...c5 ou ...e5.",line:`h6 Tu chasses le cavalier.
Nxf7 Voilà le gambit : ils donnent un cavalier contre un pion, pour faire sortir ton roi.
Kxf7 Tu prends. Le cavalier attaquait ta dame et ta tour, et il est gratuit.
Nf3 Ils visent e5.
e6 Tu fermes la diagonale c4-f7 avant l'échec.
Bd3 Ils visent h7.
Bd6 Tu surveilles e5, la case clé de leur attaque.
O-O Ils mettent leur roi à l'abri. Toi, tu as toujours une pièce de plus.
Re8 La tour protège e6.
c3 Ils protègent d4. Ce coup ne menace rien : profites-en.
Kg8 Ton roi a roqué à la main : la pièce de plus compte maintenant.`},
{name:"L'éviter avec 5...e6",idea:"Si tu ne veux pas de complications, tu peux refuser le débat.",plan:"Position normale de Caro-Kann : développe et joue ...c5.",line:`e6 Tu protèges f7 indirectement : le sacrifice ne marche plus, le fou n'a pas de diagonale.
N1f3 Leur second cavalier sort et soutient le premier.
h6 Maintenant tu peux chasser le cavalier.
Nh3 Il doit reculer : prendre f7 perdrait une pièce pour trop peu.
c5 Tu frappes le centre.
c3 Ils soutiennent d4.
Nc6 Tu sors tes pièces sans aucun problème.`}]},
{id:'contre-caro',vs:'caro-kann',name:'Contrer la Caro-Kann',side:'w',level:'Utile',idea:"La Caro-Kann est solide : il faut gagner de l'espace ou ouvrir le jeu avant que les noirs soient installés. Si tu aimes les pièges, vois aussi le gambit Alien.",
trunk:`e4 On prend le centre.
c6 Cette réponse s'appelle la Caro-Kann : les noirs se préparent à avancer en d5.
d4 Les blancs ont maintenant deux pions au centre.
d5 Les noirs attaquent e4.`,
vars:[
{name:"L'avance, système de Short",idea:"Tu gagnes de l'espace et tu te développes tranquillement.",plan:"Garde le pion e5, il gêne tout leur jeu. Attaque ensuite avec f4 ou c4.",line:`e5 On prend de la place et on gêne le cavalier g8.
Bf5 Leur fou sort.
Nf3 Le cavalier sort simplement. C'est un plan connu contre cette défense.
e6 Ils construisent un mur solide. Leur fou est déjà sorti, donc il n'est pas enfermé.
Be2 Ton fou prépare le roque sans se presser.
c5 Leur contre-attaque habituelle.
Be3 On soutient d4 en sortant.
cxd4 Ils échangent leur pion c contre ton pion d4 : la colonne c s'ouvre.
Nxd4 Le cavalier attaque le fou f5.
Ne7 Ils protègent le fou f5, que ton cavalier attaquait.
Nd2 Le second cavalier vient soutenir le premier.
Nbc6 Leur cavalier attaque d4.
N2f3 Tout est protégé, et tu as plus d'espace.`},
{name:'Attaque Panov',idea:"Tu ouvres le jeu avec c4. Tes pièces deviennent très actives.",plan:"Tu auras souvent un pion isolé en d4 : attaque l'aile roi et pousse d5 au bon moment.",line:`exd5 On échange d'abord.
cxd5 Ils reprennent avec le pion c, pour garder un pion au centre.
c4 L'attaque Panov : on conteste d5 aussitôt.
Nf6 Ils défendent d5.
Nc3 On remet la pression.
e6 Ils soutiennent d5.
Nf3 Ton cavalier sort, et tu te rapproches du roque.
Bb4 Ils immobilisent ton cavalier.
cxd5 On échange en d5 pour ouvrir le jeu et sortir nos pièces.
Nxd5 Ils reprennent avec le cavalier.
Bd2 On chasse la pièce qui gênait le cavalier.
Nc6 Leur cavalier sort et attaque d4.
Bd3 Le fou vise h7.
O-O Ils mettent leur roi à l'abri.
O-O Toi aussi, avec un jeu libre.`},
{name:'Classique avec h4',idea:"Tu gênes le fou de cases blanches avec h4 et h5.",plan:"Grand roque, puis c4 ou Ce5. Le pion h5 gêne leur roi pour toute la partie.",line:`Nc3 On défend e4.
dxe4 Ils prennent, pour libérer leur jeu et sortir leur fou en f5.
Nxe4 Tu reprends, avec un cavalier bien placé au centre.
Bf5 Le fou sort en attaquant.
Ng3 On l'attaque à notre tour.
Bg6 Ton cavalier l'attaquait : le fou recule en gardant sa diagonale.
h4 Ton pion menace h5 pour l'enfermer.
h6 Ils lui font une case.
Nf3 Ton cavalier vise e5.
Nd7 Ils surveillent e5.
h5 On prend de la place pour toute la partie.
Bh7 Le fou se cache.
Bd3 On échange leur meilleure pièce.
Bxd3 Ils acceptent l'échange : leur meilleur fou disparaît.
Qxd3 La dame est active, le grand roque se prépare.
e6 Ils construisent un mur solide. Leur fou est déjà sorti, donc il n'est pas enfermé.
Bf4 Ton fou sort et surveille e5.`}]},
{id:'contre-moderne',vs:'moderne',name:'Contrer la défense moderne',side:'w',level:'Utile',idea:"Les noirs te laissent le centre : prends-le, puis attaque avant qu'ils ne le grignotent. Trois façons, de la plus agressive à la plus sûre.",
trunk:`e4 On prend le centre.
g6 Ils font une place au fou en g7.
d4 On prend tout le centre, puisqu'on nous le laisse.
Bg7 Le fou vise d4.`,
vars:[
{name:'Attaque autrichienne',idea:"Trois pions au centre avec f4 : tu menaces e5 en permanence.",plan:"Joue De1 et Dh4, puis f5. L'attaque sur le roi roqué est très rapide.",line:`Nc3 On soutient e4.
d6 Ils surveillent e5.
f4 On a maintenant trois pions au centre.
Nf6 Ils attaquent e4.
Nf3 On sort une pièce et on soutient e5.
O-O Ils mettent leur roi derrière le fou g7.
Bd3 Le fou protège e4 et vise leur roi.
Na6 Ils préparent la venue d'un pion en c5.
O-O Notre roi est à l'abri.
c5 Ils frappent d4.
d5 On avance : leur cavalier a6 est mal placé.`},
{name:'Attaque Fe3 et Dd2',idea:"Un plan simple contre tout fou en g7 : échanger ce fou par Fh6, puis attaquer avec h4.",plan:"Fh6 pour échanger le fou, h4 et h5 pour ouvrir la colonne : leur roi n'a plus de défenseur.",line:`Nc3 On soutient e4.
d6 Leur pion surveille e5.
Be3 Ton fou prépare Dd2.
a6 Ils préparent la venue d'un pion en b5.
Qd2 La dame et le fou visent h6.
b5 Ils avancent leurs pions du côté où tu vas roquer. Il faudra attaquer plus vite qu'eux.
f3 On renforce e4 avant d'attaquer.
Nd7 Ils préparent la venue d'un pion en c5.
O-O-O On roque à l'opposé de l'attaque.
Bb7 Ils visent e4.
h4 L'attaque commence : h5 ouvrira la colonne h pour ta tour.`},
{name:'La version sûre avec c3',idea:"Le pion c3 bouche la diagonale de leur meilleur fou.",plan:"Garde ton centre et joue Te1, Cbd2, puis a4. Rien à calculer.",line:`Nf3 Ton cavalier sort et protège d4.
d6 Leur pion surveille e5.
c3 Ce pion ferme la route du fou g7.
Nf6 Ils attaquent e4.
Bd3 On protège e4.
O-O Ils mettent leur roi derrière le fou g7.
O-O Ton roi aussi est à l'abri. Tu peux jouer au centre sans crainte.
e5 Ils frappent le centre.
h3 On empêche Fg4.
Nc6 Leur cavalier sort, soutient e5 et attaque d4.
Re1 Le centre tient solidement.`}]},
{id:'contre-italienne',vs:'italienne',name:"Contrer l'italienne",side:'b',level:'Utile',idea:"Le fou en c4 vise f7. Développe vite, connais la parade ...d5, et tu n'as rien à craindre.",
trunk:`e4 Les blancs prennent le centre.
e5 Tu prends ta part.
Nf3 Ils attaquent e5.
Nc6 Tu défends e5 en sortant une pièce.
Bc4 Le fou vise f7.`,
vars:[
{name:'Contre la version calme',idea:"Tu copies leur plan, puis tu proposes l'échange de leur meilleur fou.",plan:"Après ...Fe6, prépare ...d5 : c'est toi qui prends le centre.",line:`Nf6 Tu attaques e4.
d3 Ils protègent e4, que ton cavalier attaquait.
Bc5 Ton fou vise f2.
c3 Ils préparent la venue d'un pion en d4.
a6 Tu fais une case de repli au fou.
O-O Ils mettent leur roi à l'abri.
d6 Tu soutiens e5.
Re1 Ils soutiennent e4.
Ba7 Le fou se met à l'abri de d4.
h3 Ils empêchent Fg4.
O-O Ton roi est en sécurité.
Nbd2 Le cavalier part vers g3.
Be6 Tu proposes d'échanger leur meilleur fou.`},
{name:'Contre Cg5',idea:"La seule attaque directe sur f7. Tu donnes un pion et tu prends l'initiative.",plan:"Tes pièces sortent avec des menaces. Roque, puis joue ...Te8 et vise h2.",line:`Nf6 Tu attaques e4.
Ng5 Deux pièces visent f7.
d5 La bonne parade : ton pion coupe la diagonale du fou vers f7.
exd5 Ils prennent, et leur pion attaque ton cavalier.
Na5 À retenir ! Reprendre en d5 permettrait le sacrifice en f7.
Bb5+ Le fou se sauve avec échec.
c6 Tu bloques l'échec en offrant un pion. En échange, tes pièces sortiront très vite.
dxc6 Ils prennent le pion offert.
bxc6 Tu attaques encore le fou.
Be2 Ton pion c6 attaquait le fou : il recule.
h6 Tu chasses le cavalier.
Nf3 Le cavalier recule aussi, et attaque e5.
e4 Ton pion attaque le cavalier : il doit encore bouger.
Ne5 Il s'installe au centre.
Bd6 Tu l'attaques en sortant. Toutes tes pièces jouent.`},
{name:'Contre le gambit Evans',idea:"Prends le pion, puis rends-le pour te libérer.",plan:"Échange des pièces : sans attaque, leur centre devient une faiblesse.",line:`Bc5 Ton fou sort et vise f2.
b4 Le gambit Evans : ils offrent un pion pour gagner du temps.
Bxb4 Tu prends le pion. C'est tout à fait jouable.
c3 Leur pion attaque ton fou : tu dois bouger, et ils gagnent un coup.
Ba5 Le meilleur recul : il gêne c3.
d4 Ils prennent le centre.
exd4 Tu prends. C'est à eux de montrer que ça valait un pion.
O-O Ils continuent à sortir leurs pièces.
Nge7 Le coup sûr : il prépare la venue d'un pion en d5 et le roque.
cxd4 Ils reprennent, avec deux pions au centre.
d5 Tu casses leur centre.
exd5 Ils prennent, et leur pion attaque ton cavalier.
Nxd5 Ton cavalier domine le centre. Leur attaque est finie.`},
{name:'Contre d4 rapide',idea:"Les blancs ouvrent le centre. Il existe une suite précise qui égalise totalement.",plan:"Roque du côté dame et profite de ta majorité de pions.",line:`Nf6 Tu attaques e4.
d4 Ils ouvrent le jeu.
exd4 Tu prends. C'est à eux de montrer que ça valait un pion.
O-O Ils roquent au lieu de reprendre.
Nxe4 Tu prends aussi celui-ci.
Re1 Ils immobilisent ton cavalier.
d5 Tu le protèges en attaquant le fou.
Bxd5 Ils donnent leur fou pour attirer ta dame en d5, juste devant le coup suivant.
Qxd5 Tu reprends avec la dame.
Nc3 Le pion d4 et le cavalier e4 sont cloués : ils attaquent la dame.
Qa5 La bonne case pour la dame.
Nxe4 Ils récupèrent la pièce : ton cavalier e4 ne pouvait pas partir sans ouvrir la colonne sur ton roi.
Be6 Tu fermes la colonne e. Tu as un pion de plus et les deux fous.`}]},
{id:'contre-espagnole',vs:'espagnole',name:"Contrer l'espagnole",side:'b',level:'Utile',idea:"Le fou en b5 met une pression durable. Tu peux simplifier, jouer actif, ou compliquer.",
trunk:`e4 Les blancs prennent le centre.
e5 Tu prends ta part.
Nf3 Ils attaquent e5.
Nc6 Ton cavalier protège ton pion e5.
Bb5 Ce coup donne son nom à l'ouverture espagnole : le fou attaque le cavalier qui protège e5.`,
vars:[
{name:'Le mur de Berlin',idea:"Tu échanges les dames et tu obtiens une position très difficile à battre.",plan:"Ton roi va en e8 ou c8. Garde la paire de fous et bloque les pions de l'aile roi.",line:`Nf6 Tu attaques e4.
O-O Ils roquent.
Nxe4 Tu prends le pion.
d4 Ils ouvrent le centre.
Nd6 Tu recules en attaquant le fou.
Bxc6 Ils prennent ton cavalier. Tu vas reprendre avec le pion d, pour ouvrir ta dame et ton fou.
dxc6 Tu ouvres le fou c8.
dxe5 Ils reprennent le pion.
Nf5 Ton cavalier va sur sa meilleure case.
Qxd8+ Ils échangent les dames. Sans elles, ton roi au centre ne risque presque rien.
Kxd8 Ton roi ne risque rien sans les dames.
Nc3 Leur cavalier sort vers le centre.
Ke8 Le roi laisse d8 à la tour.
h3 Ils préparent la venue d'un pion en g4.
h5 Tu les en empêches.`},
{name:'Espagnole ouverte',idea:"Tu prends e4 et tu joues activement avec un cavalier au centre.",plan:"Utilise ton cavalier e4 et le pion d5. Attaque f2 avec ...Fc5.",line:`a6 Tu interroges le fou.
Ba4 Il garde la pression.
Nf6 Tu attaques e4.
O-O Ils roquent.
Nxe4 Tu prends : c'est l'espagnole ouverte.
d4 Ils ouvrent le centre pendant que ton roi y est encore. Pas de panique.
b5 Tu chasses le fou d'abord.
Bb3 Ton pion b5 l'attaquait : il recule, mais il regarde toujours d5 et f7.
d5 Tu soutiens ton cavalier.
dxe5 Ils reprennent le pion.
Be6 Tu protèges d5.
c3 Ils font de la place au fou.
Bc5 Ton fou vise f2.
Nbd2 Ils attaquent ton cavalier.
O-O Tu roques avec une position active.`},
{name:"Contre l'échange, le piège ...h5",idea:"Une réponse agressive : tu offres un fou pour ouvrir la colonne h.",plan:"Si les blancs prennent en g4, reprends avec le pion h : ta tour et ta dame attaquent h2.",line:`a6 Tu interroges le fou.
Bxc6 Ils prennent ton cavalier. Tu vas reprendre avec le pion d, pour ouvrir ta dame et ton fou.
dxc6 Tu ouvres tes lignes.
O-O Ils roquent. C'est ce qu'il te faut.
Bg4 Tu gênes le cavalier.
h3 Ils chassent le fou.
h5 Le piège ! S'ils prennent, hxg4 ouvre la colonne h sur leur roi.
d3 Ils refusent sagement.
Qf6 Tu ajoutes de la pression sur f3.
Nbd2 Le cavalier vient défendre f3, que ta dame et ton fou attaquent.
Ne7 Ton cavalier part vers g6 et f4.`}]},
{id:'contre-ecossaise',vs:'ecossaise',name:"Contrer l'écossaise",side:'b',level:'Utile',idea:"Le centre s'ouvre vite : développe-toi en attaquant leur cavalier d4 ou leur pion e4.",
trunk:`e4 Les blancs prennent le centre.
e5 Tu prends ta part.
Nf3 Ils attaquent e5.
Nc6 Ton cavalier protège ton pion e5.
d4 Ils ouvrent le centre.
exd4 Tu prends : ton pion e5 était attaqué, et tu fais sortir leur cavalier.`,
vars:[
{name:'Avec ...Fc5',idea:"Tu attaques le cavalier d4 avec toutes tes pièces.",plan:"Dame active et cavalier en e5 : roque et joue ...d6.",line:`Nxd4 Ils reprennent. Ce cavalier au centre devient ta cible.
Bc5 Tu attaques le cavalier.
Be3 Ils défendent le cavalier d4 en sortant leur fou.
Qf6 Ta dame attaque d4.
c3 Leur pion protège aussi d4.
Nge7 Tu sors tes pièces sans gêner ta dame.
Bc4 Ils visent f7.
Ne5 Tu chasses le fou.
Be2 Ton cavalier l'attaquait : le fou recule et prépare le roque.
Qg6 Tu attaques e4 et g2.
O-O Ils offrent le pion e4.
d6 Tu refuses : le prendre serait dangereux. Ta position est saine.`},
{name:'Avec ...Cf6',idea:"Tu attaques e4 directement. La position devient bizarre, mais elle te va bien.",plan:"Attaque le pion e5 avec ...Fg7 et ...0-0.",line:`Nxd4 Ils reprennent. Ce cavalier au centre devient ta cible.
Nf6 Tu attaques e4.
Nxc6 Ils échangent les cavaliers, pour pousser ensuite e5.
bxc6 Tu reprends vers le centre.
e5 Ils chassent ton cavalier.
Qe7 Tu cloues le pion e5.
Qe2 Leur dame protège e5. Maintenant, ton cavalier f6 est vraiment attaqué.
Nd5 Une bonne case centrale.
c4 Ils te chassent encore.
Ba6 Tu cloues le pion c4.
b3 Ils le protègent.
g6 Ton fou ira en g7 attaquer e5.`},
{name:'Contre le gambit écossais',idea:"Si le fou va en c4 au lieu de reprendre, la clé est ...d5.",plan:"Tu as la paire de fous et un beau cavalier en e4.",line:`Bc4 Ce coup s'appelle le gambit écossais : ils laissent un pion pour sortir leurs pièces plus vite.
Nf6 Tu attaques e4.
e5 Ils poussent et attaquent ton cavalier. Ne le bouge pas tout de suite !
d5 Le coup à connaître : tu contre-attaques le fou.
Bb5 Ton pion d5 l'attaquait : il s'échappe et cloue ton cavalier c6.
Ne4 Ton cavalier prend le centre.
Nxd4 Ils récupèrent le pion.
Bd7 Tu protèges c6.
Bxc6 Ils prennent : chacun donne une pièce de même valeur.
bxc6 Tu as les deux fous.
O-O Ils roquent.
Bc5 Ton fou vise f2. Tu es très bien.`}]},
{id:'contre-gambit-dame',vs:'gambit-dame',name:'Contrer le gambit dame',side:'b',level:'Utile',idea:"Quatre réponses selon ton style : solide, souple, simple ou piégeuse.",
trunk:`d4 Les blancs prennent le centre.
d5 Tu les empêches de jouer e4.
c4 Ils attaquent d5.`,
vars:[
{name:'Solide : la Tartakover',idea:"Tu refuses le pion et tu règles le problème du fou c8 avec ...b6.",plan:"Joue ...Fe6, ...c5 et place les tours en c8 et d8.",line:`e6 Tu soutiens d5.
Nc3 Leur cavalier attaque d5.
Nf6 Tu défends encore.
Bg5 Ils immobilisent ton cavalier.
Be7 Tu chasses la pièce qui gênait le cavalier.
e3 Ils soutiennent d4.
O-O Ton roi est à l'abri.
Nf3 Le cavalier sort, surveille e5 et prépare le roque.
h6 Tu demandes au fou de se décider.
Bh4 Il garde le contact.
b6 Ce pion fait de la place à ton fou : il sortira en b7 ou en e6.
cxd5 Ils échangent en d5 pour savoir où ira ton fou c8.
Nxd5 Tu proposes des échanges.
Bxe7 Ils acceptent l'échange des fous.
Qxe7 Ta dame est active.
Nxd5 Un échange de plus : chacun donne une pièce de même valeur.
exd5 Tu reprends : ton fou c8 est libre.`},
{name:'Souple : la Slave',idea:"Tu soutiens d5 avec c6, et ton fou c8 sort.",plan:"Contrôle e4 avec le fou et les cavaliers, puis joue ...e5.",line:`c6 Tu soutiens d5 sans enfermer ton fou.
Nf3 Le cavalier sort, surveille e5 et prépare le roque.
Nf6 Tu surveilles e4.
Nc3 Leur cavalier attaque aussi d5.
dxc4 Tu prends ce pion maintenant : leur fou devra reprendre et perdre un coup.
a4 Ils empêchent un pion d'aller en b5.
Bf5 Ton fou sort, il surveille e4.
e3 Ils vont reprendre c4.
e6 Tu fermes derrière ton fou.
Bxc4 Ils ont repris leur pion. C'était prévu : pendant ce temps, tu as sorti tes pièces.
Bb4 Tu gênes le cavalier.
O-O Ils roquent.
O-O Toi aussi : position solide et active.`},
{name:'Simple : accepter',idea:"Tu prends c4, tu le rends, et tu échanges les dames.",plan:"En finale égale, développe avec ...b5, ...Fb7 et ...Re7.",line:`dxc4 Tu prends, sans vouloir garder le pion.
Nf3 Ils empêchent un pion d'aller en e5.
Nf6 Tu empêches un pion d'aller en e4.
e3 Ils vont reprendre.
e6 Tu ouvres ton fou.
Bxc4 Ils ont repris leur pion. C'était prévu : pendant ce temps, tu as sorti tes pièces.
c5 Tu attaques d4.
O-O Ils roquent.
a6 Tu prépares la venue d'un pion en b5.
dxc5 Ils prennent c5 : les dames se retrouvent face à face, sans rien entre elles.
Qxd1 Tu échanges les dames.
Rxd1 La tour reprend. Ton roi peut encore roquer, tout va bien.
Bxc5 La position est égale et facile à jouer.`},
{name:"Piège de Lasker",idea:"Le contre-gambit Albin cache une sous-promotion en cavalier, dès le septième coup !",plan:"Si les blancs évitent le piège avec Cf3, joue ...Cc6, ...Fe6 et le grand roque.",line:`e5 Ce coup s'appelle le contre-gambit Albin : tu laisses un pion pour occuper le centre.
dxe5 Ils prennent le pion offert.
d4 Ton pion devient très gênant.
e3 L'erreur naturelle. Il fallait jouer Cf3.
Bb4+ Tu donnes échec.
Bd2 Ils mettent une pièce devant leur roi.
dxe3 L'idée surprenante : tu laisses prendre ton fou, et ton pion avance.
Bxb4 Ils prennent le fou.
exf2+ Ton pion avance avec échec.
Ke2 Seule case : prendre en f2 perdrait la dame.
fxg1=N+ Ton pion arrive au bout et devient un cavalier, avec échec ! Une dame se ferait prendre tout de suite.
Rxg1 Ils prennent le cavalier.
Bg4+ Ton fou donne échec au roi. Il doit partir, et tu prends la dame d1 qui était derrière.`}]},
{id:'contre-londres',vs:'londres',name:'Contrer le Londres',side:'b',level:'Utile',idea:"Le fou est parti en f4, donc le pion b2 est seul. Attaque-le, ou joue solide et échange ce fou.",
trunk:`d4 Les blancs prennent le centre.
d5 Tu empêches un pion d'aller en e4.
Bf4 Le Londres : b2 n'est plus protégé par ce fou.`,
vars:[
{name:'Actif : ...c5 et ...Db6',idea:"Tu attaques b2 dès le quatrième coup et tu obliges les blancs à réfléchir.",plan:"Gagne de l'espace avec ...b5 et ...b4 à l'aile dame.",line:`c5 Tu attaques d4 immédiatement.
e3 Ils soutiennent d4 et ouvrent la route à leur fou f1.
Nc6 Ton cavalier attaque d4.
c3 Leur pyramide de pions, c3, d4, e3. Solide, mais b2 n'a plus de défenseur.
Qb6 Tu attaques b2.
Qb3 Ils proposent l'échange.
c4 Tu prends de la place et chasses la dame.
Qc2 Ton pion c4 l'attaquait : elle recule.
Nf6 Ton cavalier défend d5. C'est indispensable avant de sortir le fou.
Nf3 Leur cavalier sort et surveille e5.
Bf5 Le coup malin : si la dame prend, Dxb2 attaque la tour a1 et gagne gros. Il marche car d5 est défendu et leur cavalier est encore en b1.
Qc1 Elle doit reculer encore.
e6 Tu sors tes pièces avec plusieurs coups d'avance.`},
{name:'Solide : ...e6 et ...Fd6',idea:"Tu proposes l'échange de leur bon fou.",plan:"Installe ton cavalier en e4 : c'est la case faible de leur schéma.",line:`Nf6 Ton cavalier sort et surveille e4.
e3 Ils ouvrent le fou f1.
e6 Tu ouvres le tien.
Nf3 Leur cavalier sort et surveille e5.
Bd6 Tu attaques leur meilleur fou.
Bg3 Ils le gardent.
O-O Ton roi est à l'abri.
Bd3 Ils visent h7.
b6 Ton second fou ira en b7.
Nbd2 Le cavalier passe par d2, pour laisser le pion c3 en place.
Bb7 Il surveille e4.
Ne5 Leur cavalier s'installe en e5, où aucun pion ne peut le chasser.
c5 Tu attaques la base d4 : le cavalier e5 perdra son soutien.`}]},
{id:'contre-sicilienne',vs:'sicilienne',name:'Contrer la sicilienne',side:'w',level:'Utile',idea:"Deux façons : ouvrir avec d4 et attaquer le roi, ou choisir une ligne simple qui évite la théorie.",
trunk:`e4 On prend le centre.
c5 Cette réponse s'appelle la sicilienne : les noirs attaquent d4 avec un pion du côté.`,
vars:[
{name:'Contre la Najdorf',idea:"L'attaque anglaise : grand roque et pions g4, g5.",plan:"Pousse g5, puis h4 et Rb1. Celui qui ouvre une ligne en premier gagne.",line:`Nf3 Ton cavalier prépare la venue d'un pion en d4.
d6 Leur pion surveille e5.
d4 On ouvre le centre.
cxd4 Ils échangent leur pion c contre ton pion du centre.
Nxd4 Notre cavalier reprend et se place au centre.
Nf6 Ils attaquent e4.
Nc3 On défend e4, que leur cavalier attaque.
a6 Ce petit coup s'appelle la Najdorf : il empêche nos pièces de venir en b5.
Be3 Le fou sort. Avec la dame et le grand roque, ce plan s'appelle l'attaque anglaise.
e5 Ils chassent le cavalier.
Nb3 Leur pion e5 attaquait ton cavalier : il recule.
Be6 Ils surveillent d5.
f3 On protège e4 et on prépare la venue d'un pion en g4.
Be7 Ils préparent le roque.
Qd2 On prépare le grand roque.
O-O Ils roquent.
O-O-O Les deux rois ne sont pas du même côté : tes pions peuvent avancer vers leur roi.
Nbd7 Leur dernière petite pièce sort, et soutient e5.
g4 Les pions avancent vers leur roi.`},
{name:'Contre le Dragon',idea:"L'attaque yougoslave : échanger le fou g7, puis ouvrir la colonne h.",plan:"Fh6, h4, h5, et si besoin sacrifie sur h5. C'est presque un mode d'emploi.",line:`Nf3 Ton cavalier prépare la venue d'un pion en d4.
d6 Leur pion surveille e5.
d4 On ouvre le centre.
cxd4 Ils échangent leur pion c contre ton pion du centre.
Nxd4 Notre cavalier reprend et se place au centre.
Nf6 Ils attaquent e4.
Nc3 On défend e4, que leur cavalier attaque.
g6 Les noirs vont placer leur fou en g7. Cette défense s'appelle le Dragon.
Be3 Ton fou prépare Dd2.
Bg7 Leur fou vise loin.
f3 Ton pion empêche Cg4.
O-O Ils roquent.
Qd2 On vise h6.
Nc6 Leur cavalier sort et attaque d4.
Bc4 Ton fou empêche un pion d'aller en d5 et vise f7.
Bd7 Ils préparent la colonne c.
O-O-O L'attaque peut commencer.
Rc8 La tour vise ton roi.
Bb3 Le fou se met à l'abri.
Ne5 Ils visent c4.
h4 En route vers h5.`},
{name:"Simple : l'Alapine",idea:"Le coup c3 évite toute la théorie et te donne un centre clair.",plan:"Développe, roque, et utilise ton pion d4 pour gagner de l'espace.",line:`c3 On prépare la venue d'un pion en d4.
d5 C'est la réponse la plus jouée.
exd5 On prend : leur dame va devoir sortir tôt.
Qxd5 La dame sort, mais Cc3 n'est pas possible.
d4 On prend le centre.
Nf6 Leur cavalier sort et prépare le roque.
Nf3 Ton cavalier sort vers le centre, et tu te rapproches du roque.
e6 Ils se préparent à roquer.
Bd3 Le fou vise h7.
Nc6 Leur cavalier attaque d4.
O-O Ton roi est à l'abri, jeu facile.`},
{name:'Agressif : le gambit Morra',idea:"Tu donnes un pion pour des lignes ouvertes et une attaque rapide.",plan:"Tours en d1 et c1, dame en e2. Attends la poussée e5 ou un sacrifice en e6 ou d5.",line:`d4 On ouvre tout de suite.
cxd4 Ils prennent le pion.
c3 Voilà le gambit : on offre un pion pour sortir toutes nos pièces en premier.
dxc3 Ils acceptent : un pion de plus pour eux, de l'avance pour toi.
Nxc3 On sort une pièce avec un coup d'avance.
Nc6 Leur cavalier sort et surveille d4 et e5.
Nf3 Ton cavalier sort vers le centre, et tu te rapproches du roque.
d6 Ils empêchent un pion d'aller en e5.
Bc4 Le fou vise f7.
e6 Ils ferment la diagonale.
O-O Le roi est à l'abri, les tours arrivent.
Nf6 Leur cavalier sort et prépare le roque.
Qe2 On laisse d1 à la tour.
Be7 Ils préparent le roque.
Rd1 La tour regarde leur dame. L'attaque suit.`}]},
{id:'contre-francaise',vs:'francaise',name:'Contrer la française',side:'w',level:'Utile',idea:"Leur fou c8 est enfermé : garde-le comme ça. L'avance et la Tarrasch sont les plus claires.",
trunk:`e4 On prend le centre.
e6 Cette réponse s'appelle la française : les noirs se préparent à avancer en d5.
d4 Les blancs ont maintenant deux pions au centre.
d5 Ils attaquent e4.`,
vars:[
{name:"L'avance",idea:"Tu fermes le centre et tu gagnes de l'espace.",plan:"Protège d4 coûte que coûte, puis attaque l'aile roi.",line:`e5 On ferme : leur fou c8 est enfermé.
c5 Ils attaquent la base.
c3 On soutient d4.
Nc6 Leur cavalier attaque aussi d4.
Nf3 On ajoute un défenseur à d4.
Qb6 Ils visent d4 et b2.
a3 On prépare la venue d'un pion en b4.
Nh6 Le cavalier va vers f5.
b4 On prend de la place et on règle le problème de b2.
cxd4 Ils échangent les pions en d4, pour ouvrir la colonne c.
cxd4 On garde la chaîne.
Nf5 Ils attaquent d4.
Bb2 On le protège une fois de plus : tout tient.`},
{name:'La Tarrasch',idea:"Avec Cd2, tu évites le clouage en b4.",plan:"Attaque leur pion e6 et la case e5, avec Te1 et Ff4.",line:`Nd2 Le cavalier sort et défend e4. Le fou noir peut venir le gêner en b4, ce n'est pas grave.
Nf6 Ils attaquent e4.
e5 On prend de la place.
Nfd7 Ton pion e5 attaquait le cavalier : il recule, et gêne ses propres pièces.
Bd3 Le fou vise h7.
c5 Ils attaquent d4.
c3 On soutient d4 avec un pion.
Nc6 Leur cavalier attaque aussi d4.
Ne2 Le cavalier protège d4 et laisse f3 à l'autre.
cxd4 Ils échangent les pions en d4, pour ouvrir la colonne c.
cxd4 On garde le centre.
f6 Ils attaquent la tête de la chaîne.
exf6 On ouvre : e6 devient faible.
Nxf6 Ils reprennent avec le cavalier. Leur pion e6 ne peut plus être défendu par un pion.
Nf3 Ton cavalier surveille e5.
Bd6 Leur fou surveille e5 aussi, et regarde ton roi.
O-O Ton roi est à l'abri. Leur pion e6 est la cible.`},
{name:"L'échange",idea:"La ligne la plus simple si tu n'as pas envie de théorie.",plan:"Position symétrique où tu as un temps de plus. Joue Te1 et Ce5.",line:`exd5 On échange les pions : la position devient claire et facile à jouer.
exd5 Ils reprennent. Leur fou c8 est libre maintenant.
Nf3 On sort une pièce de plus.
Nf6 Ils font comme toi : le cavalier sort.
Bd3 Le fou vise h7.
Bd6 Ils te copient encore : leur fou vise h2.
O-O On roque en premier.
O-O Eux aussi. Mais c'est à toi de jouer : tu as un coup d'avance.
Bg5 On cloue leur cavalier avant qu'ils le fassent.`}]},
{id:'contre-scandinave',vs:'scandinave',name:'Contrer la scandinave',side:'w',level:'Utile',idea:"Leur dame sort trop tôt : gagne des temps en l'attaquant, et développe-toi plus vite.",
trunk:`e4 On prend le centre.
d5 Cette réponse s'appelle la scandinave : les noirs attaquent e4 tout de suite.
exd5 On prend, c'est le plus fort.`,
vars:[
{name:'Contre ...Da5',idea:"Tu te développes naturellement puis tu exploites la dame avec Cd5.",plan:"Leur structure est abîmée : roque et joue De2, puis c4.",line:`Qxd5 La dame reprend.
Nc3 On l'attaque en sortant.
Qa5 La dame recule là où elle est en sécurité.
d4 On prend le centre.
Nf6 Leur cavalier sort et surveille d5 et e4.
Nf3 Ton cavalier sort, surveille e5 et protège d4.
c6 Une retraite pour la dame.
Bc4 Le fou vise f7.
Bf5 Leur fou sort.
Bd2 On prépare un saut du cavalier qui démasque le fou.
e6 Leur pion avance et protège d5.
Nd5 Voilà le saut du cavalier ! Il laisse passer le fou d2, qui attaque la dame.
Qd8 La dame rentre chez elle : elle a perdu du temps, et toi tu en as gagné.
Nxf6+ On prend le cavalier avec échec, pour abîmer les pions devant leur roi.
gxf6 Leur aile roi est abîmée.
Bb3 Le fou se met à l'abri. Tu as une position plus saine.`},
{name:'Contre ...Dd6',idea:"La dame en d6 est active, mais ton cavalier peut l'embêter.",plan:"Garde le cavalier fort au centre, puis joue Ff4 dès que possible.",line:`Qxd5 La dame reprend.
Nc3 On l'attaque.
Qd6 La dame recule en d6, où elle surveille le centre.
d4 On prend le centre et on ouvre la route au fou c1.
Nf6 Leur cavalier sort et surveille d5 et e4.
Nf3 Ton cavalier sort, surveille e5 et protège d4.
c6 Leur pion surveille d5.
Ne5 On prépare Ff4, qui viserait la dame.
Nbd7 Ils contestent e5.
Nc4 On attaque la dame.
Qc7 La dame doit encore bouger : un coup de gagné pour toi.
Qf3 On empêche un pion d'aller en e5 et on prépare Ff4.`},
{name:'Contre ...Cf6',idea:"Ils retardent la reprise. Rends le pion et prends tout le centre.",plan:"Avec plus d'espace, joue Dd2, Fh6 et d5.",line:`Nf6 Ils veulent reprendre du cavalier.
d4 On rend le pion contre le centre.
Nxd5 Ils reprennent leur pion avec le cavalier. Tu vas pouvoir l'attaquer.
c4 On chasse le cavalier.
Nb6 Il attaque c4.
Nf3 Ton cavalier sort, surveille e5 et protège d4.
g6 Leur fou ira en g7.
Nc3 On renforce d5.
Bg7 Leur fou attaque d4.
h3 On empêche Fg4, qui clouerait ton cavalier et affaiblirait d4.
O-O Ils mettent leur roi à l'abri.
Be3 On soutient d4.
Nc6 Leur cavalier attaque aussi d4.
Qd2 On prépare Fh6 et la tour en d1. Tu as plus d'espace.`}]},
{id:'contre-est-indienne',vs:'est-indienne',name:"Contrer l'est-indienne",side:'w',level:'Utile',idea:"Ils préparent une attaque sur ton roi. Sois plus rapide à l'aile dame, ou enlève-leur l'envie d'attaquer.",
trunk:`d4 On prend le centre.
Nf6 Ils surveillent e4.
c4 On prend de la place.
g6 Les noirs vont placer leur fou en g7. Cette défense s'appelle l'est-indienne.
Nc3 On prépare la venue d'un pion en e4.
Bg7 Le fou vise d4.
e4 On prend tout le centre.
d6 Ils surveillent e5.`,
vars:[
{name:"L'attaque baïonnette",idea:"Avec b4, tu lances l'aile dame immédiatement.",plan:"Pousse c5, ouvre la colonne c et entre en c7 avant leur attaque.",line:`Nf3 On sort une pièce de plus.
O-O Ils roquent.
Be2 Ton fou prépare le roque.
e5 Ils frappent le centre.
O-O On ne prend rien pour l'instant : le roi se met à l'abri.
Nc6 Leur cavalier attaque aussi d4 : ils te demandent de choisir, avancer ou échanger.
d5 On ferme et on prend de la place.
Ne7 Le cavalier part vers ton roi.
b4 La baïonnette : l'aile dame démarre.
Nh5 Ils visent f4.
Re1 On laisse f1 au fou si Cf4.
f5 Leur attaque commence : ce pion veut aller jusqu'à ton roi.
Ng5 Le cavalier vise e6, une case formidable.`},
{name:'La Sämisch',idea:"Avec f3, tu protèges tout et tu peux attaquer toi-même leur roi.",plan:"Grand roque, puis g4 : c'est toi qui attaques à l'aile roi.",line:`f3 Le centre devient en béton.
O-O Ils roquent.
Be3 Ton fou prépare Dd2.
e5 Ils attaquent ton centre avec leur pion e.
d5 On avance : le centre est fermé, et leur fou g7 est bloqué par ses propres pions.
Nh5 Ils préparent la venue d'un pion en f5.
Qd2 On prépare le grand roque.
f5 Ils poussent f5 pour attaquer e4, la base de ton centre.
O-O-O Le roi quitte la zone de danger.
Nd7 Leur cavalier sort et soutient e5.
Bd3 On vise f5 et h7.`},
{name:"L'échange, sans risque",idea:"Tu échanges les dames : leur attaque n'existe plus.",plan:"Finale tranquille : joue Cd5 et occupe la colonne d.",line:`Nf3 On sort une pièce de plus.
O-O Ils roquent.
Be2 Le fou sort et laisse la place au roque.
e5 Ils attaquent ton centre avec leur pion e.
dxe5 On échange les pions.
dxe5 Ils reprennent avec le pion d : la colonne d est ouverte.
Qxd8 On échange les dames : plus d'attaque.
Rxd8 La tour reprend. Sans les dames, ils ne peuvent plus attaquer ton roi.
Bg5 On cloue le cavalier et on menace Cd5.
Nbd7 Ils protègent le cavalier f6, que ton fou attaque.
O-O-O La tour arrive sur la colonne ouverte.`}]}
);
