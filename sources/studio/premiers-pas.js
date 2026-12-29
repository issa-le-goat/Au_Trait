/* ==== premiers pas : du tout premier regard sur l'echiquier jusqu'a la lecture des coups ====
   P.pp {plateau:1, pion:1, ..., mats:n, z:1 si la personne n'a jamais joue, saute, reg, oc}
   Quatre sortes d'etapes, une idee par ecran :
   dit  on montre   {t, f, x, m: coups joues tout seuls, r: cases entourees (ou la case d'une piece : toutes ses cases), a: fleches, c: cases teintees, n: coup decoupe,
                     va: [case, ...visites] la piece y va et revient, ch: [case, ...chemin] elle suit le chemin, es: [[de, vers]] elle essaie, une croix rouge, elle revient ('roi' : toutes les cases autour du roi)}
   joue a toi       {t, f, q, ok: coups acceptes, 'e4' tous ceux de cette piece, '!' tous ceux qui ne laissent rien a prendre, '*' tous, '#' mat, '+' echec, b: pourquoi c'est bien, w: si c'est autre chose, wm: selon le coup, p: coup joue avant, ap: animation apres la bonne reponse}
   touche une case  {t, f, q, c: cases acceptees, b}
   quiz un choix    {t, f, q, o: reponses, i: la bonne, b: pourquoi} */
const pfF=s=>s.includes(' ')?s:s+' w - - 0 1',PF0='rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1',
pDit=(f,x,o={})=>({t:'dit',f:pfF(f),x,...o}),pJoue=(f,ok,q,b,w,o={})=>({t:'joue',f:pfF(f),ok,q,b,w,...o}),pTouche=(f,c,q,b,o={})=>({t:'touche',f:pfF(f),c,q,b,...o}),pQuiz=(f,q,o,i,b,x={})=>({t:'quiz',f:pfF(f),q,o,i,b,...x});
/* g : groupe. s : apres la premiere partie, jamais exige. fin : le mot de la fin */
const PAS=[
{k:'plateau',g:0,n:"l'échiquier",N:"L'échiquier et le but du jeu",T:"L'échiquier",fin:'Tu connais le jeu.',fx:'Deux camps, chacun son tour, et un roi à attraper. Maintenant, on apprend les pièces une par une.',x:"Ta tour va tout droit. Le cavalier noir est sur la même ligne.",e:[
 pDit(PF0,"Voici l'échiquier. Il a 64 cases, des claires et des foncées.<br>Toi, tu joues les pièces blanches, en bas. L'autre joueur a les noires, en haut."),
 pDit(PF0,"Devant, tu as huit pions. Ce sont les petits, tous pareils.",{r:['a2','b2','c2','d2','e2','f2','g2','h2']}),
 pDit(PF0,"Derrière, il y a les pièces plus fortes. On va les trouver ensemble.",{r:['a1','b1','c1','d1','e1','f1','g1','h1']}),
 pTouche(PF0,['e1'],"Touche ton roi. Il porte une croix sur la tête.","Oui, c'est lui. C'est la pièce la plus importante : si on attrape ton roi, tu perds la partie."),
 pTouche(PF0,['d1'],"Touche ta dame. Elle porte une couronne, juste à côté du roi.","Oui. La dame est ta pièce la plus forte."),
 pTouche(PF0,['a1','h1'],"Touche une de tes tours. Elles ressemblent à une tour de château, dans les coins.","Oui. Tu en as deux, une dans chaque coin."),
 pTouche(PF0,['b1','g1'],"Touche un de tes cavaliers. Ils ont une tête de cheval.","Oui. Tu en as deux, à côté des tours."),
 pTouche(PF0,['c1','f1'],"Il reste les fous. Leur tête est pointue. Touche un de tes fous.","Oui. Il y en a un de chaque côté du roi et de la dame."),
 pDit(PF0,"On joue chacun son tour, une seule pièce à la fois. Les blancs commencent toujours.<br>Et on est obligé de jouer : on ne peut pas passer son tour.",{m:['e4','e5','Nf3','Nc6']}),
 pDit('4k3/8/8/8/8/2n5/8/2R1K3',"Pour prendre une pièce, tu vas sur sa case. Elle sort de l'échiquier, et la tienne reste à sa place.<br>On ne peut pas prendre ses propres pièces.",{m:['Rxc3']}),
 pJoue('4k3/8/8/3R2n1/8/8/8/4K3',['d5g5'],"À toi : prends le cavalier noir avec ta tour. Touche ta tour, puis touche le cavalier.","Bravo, tu viens de prendre une pièce. Tu peux toucher les cases, ou faire glisser la pièce avec le doigt.","Ta tour peut prendre le cavalier. Touche d'abord la tour, puis le cavalier."),
 pDit('4R1k1/5ppp/8/8/8/8/8/6K1 b - - 0 1',"Le but du jeu : coincer le roi de l'autre.<br>Ici, ta tour attaque le roi noir, et il n'a plus aucun endroit où aller. C'est « échec et mat » : tu as gagné.",{a:[['e8','g8']]})]},

{k:'pion',g:1,n:'le pion',N:'Le pion',d:['4k3/8/8/8/8/8/4P3/4K3 w - - 0 1','e2e4'],fin:'Tu sais jouer le pion.',fx:'Il avance tout droit, et il prend en diagonale. C\'est la seule pièce qui prend autrement qu\'elle avance.',x:"Le pion avance tout droit, et prend en diagonale.",e:[
 pDit('4k3/8/8/8/8/8/4P3/4K3',"Voici un pion. Il avance tout droit, une case à la fois. Regarde.<br>Les deux rois sont là parce qu'ils restent toujours sur l'échiquier. Pour l'instant, ne t'en occupe pas.",{m:['e3']}),
 pJoue('4k3/8/8/8/8/4P3/8/4K3',['e3e4'],"À toi : avance-le encore d'une case. Touche le pion, puis touche la case devant lui.","Oui, tout simplement.","C'est le pion qui doit avancer."),
 pDit('4k3/8/8/8/4P3/8/8/4K3',"Il ne recule jamais, et il ne va pas sur le côté. Une fois avancé, il ne revient plus.",{es:[['e4','e3'],['e4','d4'],['e4','f4']]}),
 pDit('4k3/4p3/8/8/8/8/4P3/4K3',"Ce pion n'a pas encore bougé. Pour son premier coup, il a le choix : une case, ou deux.<br>Après, c'est toujours une seule.",{va:['e2','e3','e4']}),
 pJoue('4k3/4p3/8/8/8/8/4P3/4K3',['e2e4'],"C'est son premier coup. Avance-le de deux cases.","Voilà. Maintenant, il avancera d'une case à la fois.","Deux cases d'un coup, avec le pion."),
 pDit('4k3/4p3/8/8/4P3/8/8/4K3 b - - 0 1',"Le pion noir avance aussi de deux cases. Les voilà face à face, et ils se bloquent : un pion ne prend pas tout droit, et il ne saute pas.",{m:['e5'],es:[['e4','e5']]}),
 pDit('4k3/8/8/3n1n2/4P3/8/8/4K3',"Pour prendre, le pion change de direction. Il prend en diagonale, c'est-à-dire en biais, une case devant lui, à gauche ou à droite.",{va:['e4','d5','f5']}),
 pJoue('4k3/8/8/3n1n2/4P3/8/8/4K3',['e4d5','e4f5'],"À toi : prends un des deux cavaliers, celui que tu veux.","Oui. Un pion a pris un cavalier, c'est une très bonne affaire.","Ton pion doit aller sur la case d'un cavalier, en biais."),
 pJoue('4k3/8/8/3pr3/3P4/8/8/6K1',['d4e5'],"Ton pion ne peut prendre qu'une seule de ces deux pièces. Laquelle ?","Oui, la tour. Le pion noir est juste devant le tien : il le bloque, mais il ne peut pas être pris.","Le pion prend en diagonale, pas tout droit."),
 pDit('8/P7/8/7k/8/8/8/4K3',"Et s'il arrive tout au bout de l'échiquier, il se transforme en une autre pièce. Presque toujours, on choisit une dame.",{m:['a8=Q']})]},

{k:'tour',g:1,n:'la tour',N:'La tour',d:['4k3/8/8/8/8/8/8/R3K3 w - - 0 1','a1a6'],fin:'Tu sais jouer la tour.',fx:"Tout droit, aussi loin que la route est libre. Tu as compris comment ça marche : maintenant, je te montre un peu moins de flèches.",x:'La tour ne va pas en diagonale, et ne saute pas.',e:[
 pDit('4k3/8/8/8/2R5/8/8/4K3',"La tour va tout droit : devant, derrière, à gauche ou à droite. Aussi loin qu'elle veut. Regarde-la bouger.",{va:['c4','c8','c1','a4','h4'],r:'c4'}),
 pJoue('4k3/8/8/8/2R5/8/8/4K3','c4',"À toi : déplace ta tour où tu veux. Touche-la, et ses cases possibles s'affichent.","Oui. Une seule ligne droite à chaque coup.","C'est la tour qu'il faut bouger."),
 pDit('4k3/8/8/2p5/8/8/8/2R1K3',"Elle ne saute par-dessus personne. Une pièce noire sur sa route : elle peut la prendre, mais elle s'arrête là.",{va:['c1','c5'],es:[['c1','c7']]}),
 pDit('4k3/8/8/8/2P5/8/8/2R1K3',"Et si c'est une de tes pièces, elle s'arrête juste avant.",{va:['c1','c3'],es:[['c1','c4']]}),
 pJoue('4k3/8/8/2R2p2/8/8/8/4K3',['c5f5'],'À toi : prends le pion.','Oui, tout droit sur le côté.','Le pion est sur la même ligne que ta tour.'),
 pJoue('4k3/1r6/8/8/1R6/8/8/4K3',['b4b7'],"Prends l'autre tour.","Oui. Elle pouvait prendre la tienne aussi : tu as été plus rapide.",'Regarde droit devant ta tour, vers le haut.'),
 pJoue('4k3/3p4/8/3P4/3R3p/8/8/4K3',['d4h4'],'Un seul des deux pions noirs est à prendre. Lequel ?',"Oui. L'autre était caché derrière ton propre pion.",'Ton propre pion bloque la route vers le haut. Regarde sur le côté.')]},

{k:'fou',g:1,n:'le fou',N:'Le fou',d:['4k3/8/8/8/8/8/8/2B1K3 w - - 0 1','c1g5'],fin:'Tu sais jouer le fou.',fx:'En diagonale, toujours sur la même couleur.',x:'Le fou va seulement en diagonale.',e:[
 pDit('6k1/8/8/8/3B4/8/8/4K3',"Le fou se déplace en diagonale, c'est-à-dire en biais. Aussi loin qu'il veut, dans les quatre directions.",{va:['d4','h8','a1','a7','g1'],r:'d4'}),
 pJoue('6k1/8/8/8/3B4/8/8/4K3','d4',"À toi : déplace ton fou où tu veux.","Oui, toujours en biais.","C'est le fou qu'il faut bouger."),
 pDit('4k3/8/8/8/8/8/8/2B1KB2',"Regarde les cases : un fou sur une case foncée reste toute la partie sur les foncées. L'autre reste sur les claires.",{va:['c1','h6','a3'],r:'c1'}),
 pDit('6k1/8/5n2/8/3B4/2P5/8/4K3',"Comme la tour, il ne saute pas. Il prend la première pièce noire sur sa route, et il s'arrête devant les tiennes.",{va:['d4','f6'],es:[['d4','h8'],['d4','c3']]}),
 pJoue('4k3/8/6p1/8/8/3B4/8/4K3',['d3g6'],'À toi : prends le pion.','Oui, en suivant la diagonale.',"Suis les cases claires en biais, jusqu'au pion."),
 pJoue('4k3/8/8/r7/8/8/3B4/4K3',['d2a5'],'Prends la tour.','Oui. De loin, un fou se fait vite oublier : pense à regarder les longues diagonales.',"La tour est au bout de l'autre diagonale."),
 pJoue('6k1/1p2p3/8/8/4B3/8/8/4K3',['e4b7'],'Quel pion ton fou peut-il prendre ?',"Oui. L'autre est droit devant lui, et le fou ne va jamais tout droit.",'Un des deux pions est sur sa diagonale.')]},

{k:'dame',g:1,n:'la dame',N:'La dame',d:['6k1/8/8/8/8/8/8/3QK3 w - - 0 1','d1d6'],fin:'Tu sais jouer la dame.',fx:'Tout droit ou en diagonale, aussi loin qu\'elle veut.',x:'La dame va droit ou en diagonale, mais ne saute pas.',e:[
 pDit('k7/8/8/8/3Q4/8/8/6K1',"La dame, c'est une tour et un fou réunis. Elle va tout droit ou en diagonale, aussi loin qu'elle veut.<br>C'est ta pièce la plus forte.",{va:['d4','d8','h4','a7','a1'],r:'d4'}),
 pJoue('k7/8/8/8/3Q4/8/8/6K1','d4',"À toi : déplace ta dame où tu veux.","Oui. Aucune autre pièce ne va aussi vite.","C'est la dame qu'il faut bouger."),
 pJoue('7k/8/8/r2Q4/8/8/8/4K3',['d5a5'],'Prends la tour, tout droit.','Oui, comme une tour.','La tour est sur la même ligne.'),
 pJoue('k7/6b1/8/8/8/2Q5/8/4K3',['c3g7'],'Prends le fou, en diagonale.','Oui, comme un fou.',"Suis la diagonale jusqu'au fou."),
 pDit('k7/1r6/8/3Q4/8/8/8/4K3',"Attention : elle est précieuse. Si tu prends cette tour, le roi noir reprend ta dame juste après.<br>On dit que la tour est protégée.",{m:['Qxb7+','Kxb7']}),
 pJoue('k7/1r6/8/3Q3n/8/8/8/4K3',['d5h5'],'Prends la pièce que personne ne protège.',"Oui. Personne ne peut reprendre ta dame.",'Celle-là est protégée par le roi : tu perdrais ta dame.')]},

{k:'cavalier',g:1,n:'le cavalier',N:'Le cavalier',d:['4k3/8/8/8/8/8/8/1N2K3 w - - 0 1','b1c3'],fin:'Tu sais jouer le cavalier.',fx:"C'est la pièce la plus difficile à voir venir. Avec un peu d'habitude, le L devient évident.",x:'Le cavalier fait un L : deux cases tout droit, puis une sur le côté.',e:[
 pDit('k7/8/8/8/3N4/8/8/6K1',"Le cavalier dessine un L : deux cases tout droit, puis une case sur le côté.<br>Voici un de ses L.",{ch:['d4','d5','d6','e6'],a:[['d4','d6'],['d6','e6']],r:['e6']}),
 pDit('k7/8/8/8/3N4/8/8/6K1',"Il peut faire ce L dans tous les sens. Au milieu de l'échiquier, ça fait huit cases possibles.",{va:['d4','e6','f5','f3','e2','c2','b3','b5','c6']}),
 pJoue('k7/8/8/8/3N4/8/8/6K1','d4',"À toi : fais faire un L à ton cavalier, dans le sens que tu veux.","Oui, c'est bien un L.","C'est le cavalier qu'il faut bouger."),
 pJoue('4k3/8/3p4/8/4N3/8/8/4K3',['e4d6'],'À toi : prends le pion.','Oui : deux cases vers le haut, une vers la gauche.','Deux cases vers le haut, une sur le côté.'),
 pDit(PF0,"C'est la seule pièce qui saute par-dessus les autres. Au début de la partie, il peut déjà sortir, alors que les pions sont devant lui.",{va:['b1','c3','a3']}),
 pJoue('4k3/8/8/8/8/5r2/5PPP/6NK',['g1f3'],'Saute par-dessus tes pions et prends la tour.','Oui, tes pions ne le gênent pas du tout.','Sers-toi du cavalier : il saute.'),
 pJoue('4k3/8/8/3q4/8/2N5/8/4K3',['c3d5'],'Prends la dame.','Oui, une dame pour rien : bien joué.','Un seul L mène à la dame.')]},

{k:'roi',g:1,n:'le roi',N:'Le roi',d:['4k3/8/8/8/8/8/8/4K3 w - - 0 1','e1e2'],fin:'Tu sais jouer le roi.',fx:"Une seule case à la fois, jamais sur une case attaquée. Tu connais maintenant toutes les pièces.",x:"Le roi avance d'une seule case, jamais sur une case attaquée.",e:[
 pDit('k7/8/8/8/4K3/8/8/8',"Le roi avance d'une seule case, dans tous les sens.",{va:['e4','e5','f5','f4','f3','e3','d3','d4','d5']}),
 pDit('k2r4/8/8/8/4K3/8/8/8',"Il n'a pas le droit d'aller sur une case où une pièce noire pourrait le prendre.<br>Ici, la tour surveille toute sa colonne. Ton roi ne peut donc pas aller à gauche.",{a:[['d8','d1','#c22a1c']],es:[['e4','d5'],['e4','d4'],['e4','d3']]}),
 pJoue('4k3/8/8/8/8/3p4/4K3/8',['e2d3'],'Ce pion attaque ton roi. Prends-le.',"Oui. Le roi peut prendre aussi, si personne ne protège la pièce.",'Ton roi peut prendre le pion.'),
 pJoue('4r1k1/8/8/8/8/8/8/4K3','*',"Ton roi est attaqué par la tour. Mets-le à l'abri.","Oui, la tour ne peut plus l'atteindre ici.",''),
 pJoue('6k1/8/3p4/4p3/4K3/4p3/8/8',['e4e3'],"Un des deux pions noirs du milieu est protégé par un autre. Prends celui qui ne l'est pas.","Oui. L'autre était protégé par un pion : ton roi n'avait pas le droit de le prendre.",'Regarde le pion juste derrière ton roi.')]},

{k:'valeur',g:1,n:'la valeur des pièces',N:'Combien vaut chaque pièce',T:'La valeur',fin:'Tu sais faire une bonne affaire.',fx:"Avant de prendre, pose-toi une question : est-ce qu'on peut me reprendre ?",x:"Ce coup n'est pas possible.",e:[
 pDit(PF0,"Toutes les pièces n'ont pas la même force. On leur donne des points, pour s'y retrouver.",{v:1}),
 pDit(PF0,"Ces points ne se gagnent pas, personne ne les compte à la fin. Ils servent juste à savoir si un échange est bon.<br>Le roi n'a pas de prix : si on attrape le tien, la partie est finie."),
 pJoue('7k/8/8/8/1n1R3q/8/8/K7',['d4h4'],"Ta tour peut prendre le cavalier ou la dame. Prends ce qui vaut le plus.","Oui, la dame : 9 points, contre 3 pour le cavalier.","Le cavalier vaut 3 points. L'autre pièce en vaut 9.",{v:1}),
 pQuiz('6k1/2p5/3p4/8/8/8/3R4/6K1',"Ta tour peut prendre le pion du milieu. Mais l'autre pion le protège. Bonne idée ?",['Oui, je gagne un pion','Non, je perds ma tour'],1,"Tu gagnes 1 point avec le pion, puis il reprend ta tour, qui en vaut 5.",{m:['Rxd6','cxd6']}),
 pQuiz('6k1/2p5/3r4/8/4N3/8/8/6K1',"Ton cavalier peut prendre la tour. Un pion la protège. Bonne idée ?",['Oui, je gagne plus que je perds','Non, il va me reprendre'],0,"Il reprend ton cavalier, mais tu as gagné une tour. Tu prends 5 et tu donnes 3.",{m:['Nxd6','cxd6']}),
 pJoue('6k1/2p5/3p4/6b1/4N3/8/8/4K3',['e4g5'],"Ton cavalier peut prendre le pion ou le fou. Une seule de ces prises est bonne.","Oui, le fou n'était protégé par personne. C'est une pièce gratuite.","Ce pion est protégé par un autre : tu perdrais ton cavalier.")]},

{k:'danger',g:1,s:1,n:'les pièces en danger',N:'Une pièce en danger',T:'En danger',fin:'Tu as le bon réflexe.',fx:"Avant chaque coup, demande-toi : qu'est-ce que son dernier coup attaque ? C'est ce qui fait gagner le plus de parties quand on débute.",x:"Cette pièce ne va pas là.",e:[
 pDit('5bk1/5p1p/6p1/8/3R4/8/5PPP/6K1 b - - 0 1',"Le fou noir vient de bouger. Après chacun de ses coups, pose-toi une question : qu'est-ce qu'il attaque maintenant ?",{m:['Bg7'],a:[['g7','d4','#c22a1c']]}),
 pTouche('6k1/5pbp/6p1/8/3R4/8/5PPP/6K1',['d4'],"Touche la pièce que son fou attaque.","Oui, ta tour. Le fou va en diagonale, et rien ne l'arrête avant elle."),
 pDit('6k1/5pbp/6p1/8/3R4/8/5PPP/6K1',"Si tu ne la vois pas et que tu joues autre chose, il la prend. Une tour perdue pour rien.",{m:['h3','Bxd4']}),
 pJoue('6k1/5pbp/6p1/8/3R4/8/5PPP/6K1','!',"On revient en arrière. Première solution : bouge ta tour sur une case où personne ne peut la prendre.","Oui, elle est à l'abri.","Regarde bien : une de tes pièces peut encore être prise.",{nt:1}),
 pJoue('6k1/5pbp/6p1/8/3N4/8/2P1PPPP/6K1',['c2c3','e2e3'],"Deuxième solution : la protéger. Avance un pion pour que, s'il prend ton cavalier, tu puisses reprendre son fou.","Oui. S'il prend ton cavalier, ton pion reprend le fou : 3 points contre 3, tu ne perds rien.","Un pion protège en biais. Lequel peut se mettre juste derrière ton cavalier, sur le côté ?"),
 pJoue('6k1/5ppp/8/8/6b1/5N1P/5PP1/6K1',['h3g4'],"Troisième solution, la meilleure quand elle existe : prendre l'attaquant.","Oui. Plus d'attaquant, et tu gagnes un fou.","Un de tes pions peut prendre le fou."),
 pQuiz('6k1/5ppp/8/8/4n3/8/3Q1PPP/6K1',"À toi de jouer. Est-ce que ta dame est en danger ?",['Non, elle est loin','Oui, le cavalier peut la prendre'],1,"Un L du cavalier arrive pile sur ta dame. Les cavaliers sont ceux qu'on oublie le plus souvent.",{ap:{ch:['e4','e3','e2','d2']}})]},

{k:'echec',g:2,n:"l'échec",N:'Échec au roi',fin:"Tu sais répondre à un échec.",fx:"Fuir, bloquer ou prendre. S'il n'y a aucun des trois, c'est échec et mat : c'est la leçon suivante.",x:"Ton roi serait encore attaqué, ou cette pièce ne va pas là.",e:[
 pDit('4k3/8/8/8/8/8/8/R5K1',"Quand une pièce attaque le roi, on dit « échec ». Ça veut dire : attention, au prochain coup je prends ton roi.",{m:['Ra8+'],a:[['a8','e8','#c22a1c']]}),
 pJoue('4k3/8/8/8/8/8/8/R5K1','+',"À toi. Attaque le roi noir avec ta tour, pour lui faire échec.","Oui, échec ! Il est obligé de s'en occuper tout de suite.","Ta tour doit se retrouver sur la même ligne que le roi noir."),
 pDit('4r1k1/8/8/8/8/8/3P1P2/4K3',"Si c'est ton roi qui est en échec, tu dois régler ça tout de suite. Tu n'as pas le droit de jouer autre chose.<br>Il y a trois façons.",{a:[['e8','e1','#c22a1c']]}),
 pJoue('4r1k1/8/8/8/8/8/3P1P2/3RK3','*',"Première façon : fuir. Ici, il n'y a qu'une case de libre où la tour ne voit pas ton roi.","Oui, ton roi est à l'abri.",""),
 pJoue('6k1/8/8/8/8/3B4/5PPP/r5K1',['d3f1'],"Deuxième façon : te mettre devant. Glisse ton fou entre la tour et ton roi.","Oui. Et si la tour prend ton fou, ton roi la reprend.","Ton fou bloque bien, mais la tour pourrait le prendre pour rien. Mets-le juste à côté de ton roi."),
 pJoue('6k1/8/8/8/1b6/P7/8/4K3',['a3b4'],"Troisième façon, souvent la meilleure : prendre la pièce qui attaque.","Oui. Plus d'attaquant, plus d'échec, et tu gagnes une pièce.","Ton roi serait à l'abri, mais il y a mieux : un de tes pions peut prendre ce fou."),
 pDit('4r1k1/8/8/8/8/8/4B3/4K3',"Un dernier point : tu n'as jamais le droit de mettre toi-même ton roi en danger.<br>Ici, ton fou protège ton roi. Il ne peut pas partir. Si l'appli refuse un coup, c'est souvent pour ça.",{a:[['e8','e2','#c22a1c']],es:[['e2','c4'],['e2','h5']]})]},

{k:'mats',g:2,n:'le mat',N:'Échec et mat',m:1,fin:'Tu sais mater.',fx:"Tu en sais assez pour jouer ta première partie. Il reste quelques règles utiles, et comment lire les coups.",x:"Ce coup n'est pas possible.",e:[
 pDit('6k1/5ppp/8/8/8/8/8/R5K1',"On va regarder un mat au ralenti. Voici le roi noir. Il est bien rangé derrière trois pions : ça a l'air sûr, et pourtant…",{r:['f7','g7','h7']}),
 pDit('6k1/5ppp/8/8/8/8/8/R5K1',"Ta tour va tout au bout. Elle attaque le roi : c'est un échec. Il doit trouver une solution.",{m:['Ra8#'],a:[['a8','g8','#c22a1c']]}),
 pDit('R5k1/5ppp/8/8/8/8/8/6K1 b - - 0 1',"Peut-il fuir sur le côté ? Non. Ta tour surveille toute la ligne du haut : il serait encore attaqué.",{a:[['a8','f8','#c22a1c']],es:[['g8','f8'],['g8','h8']]}),
 pDit('R5k1/5ppp/8/8/8/8/8/6K1 b - - 0 1',"Peut-il avancer ? Non plus. Ces trois cases sont déjà prises par ses propres pions.",{es:[['g8','f7'],['g8','g7'],['g8','h7']]}),
 pDit('R5k1/5ppp/8/8/8/8/8/6K1 b - - 0 1',"Et ses pions, ils ne peuvent pas revenir se mettre devant lui ? Non : un pion ne recule jamais.",{es:[['f7','f8'],['h7','h8']]}),
 pDit('R5k1/5ppp/8/8/8/8/8/6K1 b - - 0 1',"Et personne ne peut prendre ta tour, elle est trop loin.<br>Il ne peut ni fuir, ni se protéger, ni prendre l'attaquant : c'est échec et mat. La partie s'arrête, tu as gagné.",{a:[['a8','g8']]}),
 pJoue('6k1/5ppp/8/8/8/8/8/3R2K1','#','À toi de le refaire. Donne échec et mat avec ta tour.',"Regarde : il essaie toutes les cases, et aucune ne marche.",'Pas encore mat. Cherche la dernière ligne, tout en haut.',{ap:{es:'roi'}}),
 pQuiz('R5k1/5pp1/8/8/8/8/8/6K1 b - - 0 1',"Cette fois, il manque un pion. Ta tour attaque le roi noir. Est-ce que c'est mat ?",["Oui, c'est mat","Non, seulement échec"],1,"Il lui reste une case, là où le pion manque. Il s'y sauve : ce n'est qu'un échec.",{ap:{va:['g8','h7']}}),
 pJoue('7k/8/5K2/8/8/8/8/6Q1','#','Avec la dame, maintenant. Ton roi la protège : colle-la au roi noir.',"Il ne peut pas prendre ta dame, parce que ton roi la protège. Et elle garde toutes les autres cases.",'Pas mat. Où ta dame serait-elle collée au roi noir et protégée par le tien ?',{ap:{es:'roi'}}),
 pJoue('7k/R7/8/8/8/8/8/1R4K1','#',"Avec deux tours. Celle du haut garde déjà une ligne. Ferme l'autre.","Deux tours, deux lignes : le roi n'a plus de place. C'est un des mats les plus utiles.","Pas mat. Le roi est sur la dernière ligne : c'est elle qu'il faut attaquer.",{ap:{es:'roi'}})]},

{k:'pat',g:2,s:1,n:'le pat',N:'Le match nul',fin:'Tu ne te feras pas avoir.',fx:"Quand tu gagnes largement, vérifie toujours qu'il lui reste un coup à jouer.",x:"Ce coup n'est pas possible.",e:[
 pDit('7k/5Q2/6K1/8/8/8/8/8 b - - 0 1',"Aux échecs, il peut n'y avoir aucun gagnant.<br>Ici, c'est aux noirs de jouer. Leur roi n'est pas attaqué, mais il n'a plus aucune case. On appelle ça le « pat ». La partie est nulle.",{es:'roi'}),
 pQuiz('7k/6Q1/5K2/8/8/8/8/8 b - - 0 1',"Aux noirs de jouer. Mat, ou pat ?",['Mat, j\'ai gagné','Pat, match nul'],0,"Ta dame attaque le roi, et il ne peut aller nulle part. C'est mat.",{ap:{es:'roi'}}),
 pQuiz('k7/2Q5/8/8/8/8/8/6K1 b - - 0 1',"Aux noirs de jouer. Mat, ou pat ?",['Mat, j\'ai gagné','Pat, match nul'],1,"Personne n'attaque le roi noir, et il ne peut plus bouger. C'est pat, et c'est dommage : tu avais une dame de plus.",{ap:{es:'roi'}}),
 pJoue('7k/5K2/8/8/8/8/8/6Q1','#',"Donne échec et mat, sans tomber dans le pat.","Bien joué. Il est attaqué et n'a plus de case : cette fois, c'est mat.","Pas mat. Il faut attaquer le roi noir.",{wm:{g1g6:"Aïe, là c'est pat : le roi noir n'est pas attaqué, mais il n'a plus de case. Essaie d'attaquer le roi."},ap:{es:'roi'}}),
 pDit('4k3/8/8/8/8/8/8/4K3',"Il y a d'autres matchs nuls. Quand il ne reste que les deux rois, par exemple : personne ne peut plus gagner.<br>Ou quand la même position revient trois fois.")]},

{k:'reg',g:2,s:1,n:'les coups spéciaux',N:'Les coups spéciaux',d:null,fin:'Tu connais les coups spéciaux.',fx:"Le roque sert à presque toutes les parties. Les deux autres arrivent moins souvent.",x:"Ce coup n'est pas possible.",e:[
 pDit('4k3/8/8/8/8/8/5PPP/4K2R w K - 0 1',"Le roque met ton roi à l'abri. C'est le seul coup où deux pièces bougent en même temps : le roi va deux cases vers la tour, et la tour passe de l'autre côté.",{m:['O-O']}),
 pDit('4k3/8/8/8/8/8/5PPP/4K2R w K - 0 1',"Il faut trois choses : que le roi et cette tour n'aient jamais bougé, que les cases entre eux soient vides, et que le roi ne soit pas en échec, ni à l'arrivée, ni en passant.",{r:['f1','g1']}),
 pJoue('4k3/8/8/8/8/8/5PPP/4K2R w K - 0 1',['e1g1'],'À toi : avance ton roi de deux cases vers la tour.','Oui. Ton roi est bien caché derrière ses pions.',"Deux cases d'un coup, avec le roi."),
 pJoue('4k3/8/8/8/8/8/PPP5/R3K3 w Q - 0 1',['e1c1'],"Ça marche aussi de l'autre côté. Encore deux cases, vers l'autre tour.","Oui. On appelle celui-là le grand roque.","Deux cases d'un coup, avec le roi, vers la gauche."),
 pDit('4k3/3p4/8/4P3/8/8/8/4K3 b - - 0 1',"Un coup rare : la prise « en passant ». Un pion noir avance de deux cases et se retrouve juste à côté du tien.<br>Tu peux le prendre comme s'il n'avait avancé que d'une case. Mais tout de suite, pas plus tard.",{m:['d5','exd6']}),
 pJoue('4k3/8/8/3pP3/8/8/8/4K3 w - d6 0 1',['e5d6'],"Il vient d'avancer de deux cases. Prends-le en passant.","Oui, et son pion disparaît.",'Va en diagonale, juste derrière le pion noir.'),
 pJoue('8/4P3/8/8/8/8/k7/4K3',['e7e8'],"Un pion qui arrive au bout devient une autre pièce. Vas-y, et choisis la dame.","Un petit pion devenu une grande pièce. On appelle ça la promotion.","C'est le pion qui doit avancer.")]},

{k:'cases',g:3,s:1,n:'le nom des cases',N:'Le nom des cases',fin:'Tu sais nommer les cases.',fx:'Une lettre, puis un chiffre. Avec ça, tu peux apprendre à lire les coups.',x:"",e:[
 pDit(PF0,"Chaque case a un nom : une lettre et un chiffre. Comme à la bataille navale."),
 pDit('8/8/8/8/8/8/8/8',"Les lettres sont écrites en bas, de a à h.<br>Toutes les cases colorées sont dans la colonne e.",{c:['e1','e2','e3','e4','e5','e6','e7','e8']}),
 pDit('8/8/8/8/8/8/8/8',"Les chiffres sont écrits sur le côté gauche, de 1 à 8. On compte en partant du bas.<br>Voici la ligne 4.",{c:['a4','b4','c4','d4','e4','f4','g4','h4']}),
 pDit('8/8/8/8/8/8/8/8',"La case où la colonne e croise la ligne 4 s'appelle e4. On dit la lettre d'abord, puis le chiffre.",{c:['e1','e2','e3','e4','a4','b4','c4','d4'],r:['e4']}),
 pTouche('8/8/8/8/8/8/8/8',['e4'],'Touche la case e4.','Oui, e4.'),
 pTouche('8/8/8/8/8/8/8/8',['c6'],'Touche la case c6.','Oui. Colonne c, ligne 6.'),
 pTouche('8/8/8/8/8/8/8/8',['g1'],'Touche la case g1.','Oui, tout en bas.'),
 pQuiz('8/8/8/8/8/8/8/8',"Comment s'appelle la case entourée ?",['f3','c6','3f'],0,"Colonne f, ligne 3. Toujours la lettre en premier.",{r:['f3']}),
 pQuiz('8/8/8/8/8/8/8/8',"Et celle-ci ?",['e2','b4','b5'],2,"Colonne b, ligne 5.",{r:['b5']}),
 pTouche(PF0,['d8'],"Sur quelle case est la dame noire ? Touche-la.","Elle est en d8. La tienne est juste en face, en d1.")]},

{k:'lire',g:3,s:1,n:'comment lire un coup',N:'Lire un coup : Dxe5',fin:'Tu sais lire un coup.',fx:'Quelle pièce, si elle prend, et où elle va. Tout est là.',x:"Cette pièce ne va pas là.",e:[
 pDit('rnbqkbnr/pppp1ppp/8/4p3/4P3/8/PPPP1PPP/RNBQKBNR w KQkq - 0 2',"Pour écrire un coup, on dit quelle pièce bouge, puis sur quelle case elle arrive. C'est tout.",{m:['Nf3'],n:[['C','le cavalier'],['f3','va en f3']]}),
 pDit(PF0,"Chaque pièce a sa lettre, la première de son nom. Le pion est le seul à ne pas en avoir.",{l:1}),
 pQuiz('6k1/8/8/8/8/8/8/1R4K1',"Que veut dire Tb7 ?",['La tour va en b7','La tour est en b7 et part','Le pion b7 avance'],0,"T, c'est la tour. b7, c'est la case où elle arrive. On n'écrit pas d'où elle vient.",{m:['Rb7']}),
 pJoue('6k1/8/8/8/8/8/8/2B3K1',['c1g5'],"Joue Fg5.","Oui : F pour fou, et il arrive en g5.","F, c'est le fou. Cherche la case g5 : colonne g, ligne 5.",{n:[['F','le fou'],['g5','va en g5']]}),
 pDit(PF0,"Quand il n'y a pas de lettre, c'est un pion. « e4 » veut dire : un pion va en e4.",{m:['e4'],n:[['e4','un pion va en e4']]}),
 pJoue(PF0,['d2d4'],"Joue d4.","Oui, pas de lettre, donc un pion.","Pas de grande lettre, donc c'est un pion. Il doit arriver en d4."),
 pDit('6k1/8/8/4p3/8/8/4Q3/6K1',"Voici Dxe5. Le petit x au milieu veut dire « prend ».<br>Donc : la dame prend la pièce qui est en e5.",{m:['Qxe5'],n:[['D','la dame'],['x','prend'],['e5','en e5']]}),
 pQuiz('6k1/8/8/3b4/8/2N5/8/6K1',"Que veut dire Cxd5 ?",['Le pion c prend en d5','Le cavalier prend en d5','Le cavalier va en d5, sans prendre'],1,"C, c'est le cavalier. x, il prend. d5, c'est la case.",{m:['Nxd5']}),
 pJoue('6k1/5p2/8/1p3R2/8/8/8/6K1',['f5b5'],"Joue Txb5.","Oui : la tour prend en b5.","T, c'est la tour. x, elle prend. Où ça ? En b5.",{wm:{f5f7:"Là, c'est Txf7. On cherche la case b5."}}),
 pDit('6k1/8/8/3p4/4P3/8/8/6K1',"Et quand c'est un pion qui prend ? Il n'a pas de lettre, alors on écrit la colonne d'où il part.<br>« exd5 » : le pion de la colonne e prend en d5.",{m:['exd5'],n:[['e','le pion de la colonne e'],['x','prend'],['d5','en d5']]}),
 pJoue('6k1/8/8/3p4/2P1P3/8/8/6K1',['c4d5'],"Deux pions peuvent prendre. Joue cxd5.","Oui, celui de la colonne c.","La petite lettre c, c'est la colonne d'où part le pion.",{wm:{e4d5:"Celui-là part de la colonne e : ce serait exd5. Cherche le pion de la colonne c."}}),
 pQuiz('6k1/8/2n5/8/B7/8/8/6K1',"Regarde le coup. Comment on l'écrit ?",['Fc6','Fxc6','Cxc6'],1,"Le fou a pris le cavalier en c6. F, x, c6. On écrit la pièce qui bouge, pas celle qui est prise.",{av:['Bxc6']}),
 pDit('6k1/8/8/4p3/8/8/4Q3/6K1',"Sur les sites en anglais, les lettres changent. Qxe5, c'est exactement Dxe5.<br>À gauche, la lettre anglaise. À droite, celle de l'appli.",{m:['Qxe5'],l:2})]},

{k:'signes',g:3,s:1,n:'les petits signes',N:'Les petits signes : +, #, O-O',T:'Les petits signes',fin:'Tu sais lire une partie.',fx:"Tu viens de jouer le mat du berger, juste en lisant les coups. Contre quelqu'un qui le connaît, il ne marche pas : ne compte pas dessus à chaque partie.",x:"Cette pièce ne va pas là.",e:[
 pDit('4k3/8/8/8/8/8/8/R5K1',"Un + à la fin veut dire « échec ».<br>Ta8+ : la tour va en a8 et attaque le roi.",{m:['Ra8+'],n:[['T','la tour'],['a8','va en a8'],['+','échec']]}),
 pDit('6k1/5ppp/8/8/8/8/8/R5K1',"Un # à la fin veut dire « échec et mat ». La partie est finie.",{m:['Ra8#'],n:[['T','la tour'],['a8','va en a8'],['#','échec et mat']]}),
 pDit('4k3/8/8/8/8/8/5PPP/4K2R w K - 0 1',"O-O, c'est le petit roque : le roi se met à l'abri du côté où la tour est la plus proche.<br>O-O-O, c'est le grand roque, de l'autre côté.",{m:['O-O'],n:[['O-O','le petit roque']]}),
 pDit('8/4P3/8/8/8/8/k7/4K3',"e8=D : le pion arrive en e8 et devient une dame.",{m:['e8=Q'],n:[['e8','un pion va en e8'],['=D','il devient une dame']]}),
 pDit('6k1/8/8/8/8/8/6K1/R6R',"Parfois, deux pièces pareilles peuvent aller au même endroit. On ajoute alors une lettre pour dire laquelle.<br>Tad1 : la tour de la colonne a va en d1.",{m:['Rad1'],n:[['T','la tour'],['a','de la colonne a'],['d1','va en d1']]}),
 pQuiz('6k1/5ppp/8/8/8/8/8/3Q2K1',"Que veut dire Dd8# ?",['La dame prend en d8','La dame va en d8, échec','La dame va en d8, échec et mat'],2,"Le # est le signe du mat. Pour un simple échec, ce serait un +.",{m:['Qd8#']}),
 pDit(PF0,"Une partie s'écrit coup après coup, avec un numéro devant. « 1. e4 e5 » : au premier tour, les blancs jouent e4, les noirs répondent e5.<br>On en joue une ensemble ?",{m:['e4','e5'],n:[['1.','premier tour'],['e4','les blancs'],['e5','les noirs']]}),
 pJoue('rnbqkbnr/pppp1ppp/8/4p3/4P3/8/PPPP1PPP/RNBQKBNR w KQkq - 0 2',['f1c4'],"À toi : 2. Fc4","Oui, le fou en c4.","F, c'est le fou. Il doit arriver en c4."),
 pJoue('rnbqkbnr/pppp1ppp/8/4p3/2B1P3/8/PPPP1PPP/RNBQK1NR b KQkq - 1 2',['d1h5'],"Les noirs ont joué Cc6. À toi : 3. Dh5","Oui, la dame en h5.","D, c'est la dame. Elle part en diagonale jusqu'en h5.",{p:'Nc6'}),
 pJoue('r1bqkbnr/pppp1ppp/2n5/4p2Q/2B1P3/8/PPPP1PPP/RNB1K1NR b KQkq - 3 3',['h5f7'],"Les noirs ont joué Cf6, une erreur. À toi : 4. Dxf7#","Échec et mat ! Le fou protège la dame, le roi ne peut pas la prendre.","La dame prend en f7, à côté du roi noir.",{p:'Nf6'})]}];
const PPG=['Pour commencer','Les pièces','Le roi, et comment gagner','Lire les coups'];
/* qui a passe le petit test, ou fini l'ancienne version, n'est pas renvoye en arriere */
const ppV=()=>P.pp||{},ppNv=k=>k=='plateau'||k=='valeur'||k=='echec',ppF=k=>k=='mats'?ppV().mats>2:!!ppV()[k],ppAn=()=>ppV().mats>2&&PAS.every(p=>p.s||p.k=='mats'||ppNv(p.k)||ppF(p.k)),
ppNx=()=>ppAn()?undefined:(PAS.find(p=>!p.s&&!ppF(p.k)&&!(ppV().saute&&ppNv(p.k)))||{}).k,ppFini=()=>!ppNx(),ppTout=()=>PAS.every(p=>ppF(p.k)||ppAn()&&ppNv(p.k)),
/* la suite du cours, apres le mat : pour qui a commence par le vrai debut */
ppReste=()=>ppF('plateau')?(PAS.find(p=>p.s&&!ppF(p.k))||{}).k:undefined;
/* la prochaine chose a faire, pour la carte de l'accueil */
const ppMini=p=>mini((p.d||[p.e[0].f])[0]);
const ppCarte=()=>{const k=ppNx(),n=Object.keys(ppV()).length;if(k&&(n||P.lvl!==0)){const p=PAS.find(p=>p.k==k);return{go:'pas-'+k,t:n&&(ppF('plateau')||k!='plateau')?p.N:'Premiers pas',s:n&&k!='plateau'?'Continuer les premiers pas':'Ta première leçon',m:ppMini(p)}}if(P.pg&&P.pg.g&&P.pg.g.m.length)return{go:'premiere-jeu',t:'Ta partie contre Pépin',s:'Reprendre',m:mini(PRH[P.pg.g.h][0])};if(!prFait())return{go:'premiere-jeu',t:'Ta première partie',s:'Contre Pépin',m:mini(PRH.tf[0])};const r=ppFini()&&PAS.find(p=>p.k==ppReste());if(r)return{go:'pas-'+r.k,t:r.N,s:'Continuer les premiers pas',m:ppMini(r)};if(!dcV('fourchettes'))return{go:'declic-fourchettes',t:'Une pièce, deux cibles',s:'Trois minutes, une idée',m:mini(DEC.fourchettes[0][1])};return{go:'oc-italienne-0',t:'Partie italienne, le début',s:'Ta première ouverture',m:mini(fenOf(OPENINGS[0].vars[0].mv,9))}};
function pagePas(){P.last={h:'pas'};save();const nx=ppNx()||ppReste(),deb=Object.keys(ppV()).some(k=>ppF(k)&&PAS.some(p=>p.k==k));
 list('mats',top_('Premiers pas','Tout depuis le début, même sans avoir jamais joué.','<button class="back" data-go="mats">‹ Leçons</button>','aN')+`${nx?`<button class="act" data-go="pas-${nx}">${deb?'Continuer':'Commencer'}</button>`:''}</div></header><div class="g"><div class="in">${PPG.map((t,i)=>`<h2 class="sec">${t}</h2><div class="mn ppl">${PAS.filter(p=>p.g==i).map(p=>`<button data-go="pas-${p.k}"><span><b>${p.N}</b><small>${ppF(p.k)?'Fait':'À faire'}</small></span><i aria-hidden="true">›</i></button>`).join('')}</div>`).join('')}${ppNx()?'<button class="act sec2" data-go="pas-test">Je connais déjà</button><p class="foot">Trois questions, et tu passes directement à la suite.</p>':nx?'':'<button class="act" data-go="oc-italienne-0">Ma première ouverture</button>'}</div></div>`)}
/* une lecon refaite mene a la suivante ; une lecon nouvelle mene a la prochaine qui manque */
const ppApres=()=>!prFait()?'premiere':dcV('fourchettes')?'oc-italienne-0':'declic-fourchettes',
ppSuite=(k,re)=>{const i=PAS.findIndex(p=>p.k==k),L=PAS.slice(i+1),n=re?L[0]:L.find(p=>!ppF(p.k)&&!(ppV().saute&&ppNv(p.k)));return n?'pas-'+n.k:ppNx()?'pas-'+ppNx():ppApres()};
/* un coup decoupe, morceau par morceau */
const ppCoup=n=>`<div class="ppc" role="group" aria-label="${n.map(x=>x[0]).join('')} : ${n.map(x=>x[1]).join(', ')}">${n.map(x=>`<span><b>${x[0]}</b><small>${x[1]}</small></span>`).join('')}</div>`,
ppIco=k=>`<svg viewBox="0 0 45 45" aria-hidden="true"><use href="#${H('w'+k)}"/></svg>`,
ppVal=()=>`<div class="ppv">${[['P','Pion','1'],['N','Cavalier','3'],['B','Fou','3'],['R','Tour','5'],['Q','Dame','9']].map(([k,n,v])=>`<span>${ppIco(k)}<b>${v}</b><small>${n}</small></span>`).join('')}</div>`,
ppLet=en=>`<div class="ppv">${[['K','Roi','R','K'],['Q','Dame','D','Q'],['R','Tour','T','R'],['B','Fou','F','B'],['N','Cavalier','C','N'],['P','Pion','rien','rien']].map(([k,n,f,a])=>`<span>${ppIco(k)}<b>${en&&k!='P'?`${a}\u00a0=\u00a0${f}`:f}</b><small>${n}</small></span>`).join('')}</div>`;
/* pas de « ? » tout seul au debut d'une ligne */
const ppEsp=s=>s.replace(/ ([?!:;»])/g,'\u00a0$1').replace(/« /g,'«\u00a0'),PPNM={p:'un pion',n:'un cavalier',b:'un fou',r:'une tour',q:'la dame',k:'le roi'};
function playPas(p){P.last={h:'pas'};P.pp=P.pp||{};if(!P.pp.v){P.pp.v=1;journal('pas_debut')}save();
 /* on arrive d'une partie : l'ecran d'avant la lecon montre ce qui s'est passe */
 const Z=A.ppz&&A.ppz.k==p.k?A.ppz:null;A.ppz=null;if(Z)p={...p,e:[pDit(Z.f,Z.x,{m:Z.m,z:1}),...p.e]};const dos=j=>!!(Z&&Z.b&&!j);
 const M=p.e.length,re=ppF(p.k),li=PAS.findIndex(x=>x.k==p.k),ROUGE='#c22a1c',OR='var(--zw)';let j=0,g,last=null,msg='',fini=0,rate=0,aide=0,pris=null,err=0,neuf=0,vu=[];
 shell(p.T||p.N,'Premiers pas','pas');B.flip=dos(0);B.init();$('#board').classList.add('pas');$('#board').classList.toggle('gros',p.g==3);
 const cibles=(f,s)=>new Chess(f).moves({square:s,verbose:true}).map(m=>m.to),
 bon=(e,m)=>{const c=new Chess(g.fen());c.move(m);return typeof e.ok=='string'&&/^[a-h][1-8]$/.test(e.ok)?m.from==e.ok:e.ok=='!'?!c.moves({verbose:true}).some(x=>x.captured):e.ok=='#'?c.in_checkmate():e.ok=='+'?c.in_check():e.ok=='*'||e.ok.includes(m.from+m.to)},
 solu=e=>g.moves({verbose:true}).find(m=>bon(e,m)),
 barre=()=>{$('#moves').innerHTML=`<div class="s10p" role="img" aria-label="Étape ${j+1} sur ${M}">${p.e.map((_,i)=>`<i class="${i==j&&!(fini&&j+1==M)?'ici':i<=j?'fa':''}"></i>`).join('')}</div>`},
 marques=e=>{if(e.c&&e.t=='dit'){B.cells=e.c.map(n8);B.paint()}const L=[...(e.r?(typeof e.r=='string'?cibles(e.f,e.r):e.r).map(s=>[s,null,OR]):[]),...(e.a||[])];if(L.length)B.arrow(...L)},
 film=(L,f)=>{const pas=n=>{if(n>=L.length)return f&&f();wait(()=>{const m=g.move(L[n]);if(!m)return;last=m;B.show(g,last,null);pas(n+1)},n?1100:700)};pas(0)},
 /* une piece va voir et revient. Rond : possible. Croix rouge : impossible */
 roiEs=()=>{const k=ALL.find(s=>{const q=g.get(s);return q&&q.type=='k'&&q.color==g.turn()}),[x,y]=xy(k);return ALL.filter(s=>{const[X,Y]=xy(s);return s!=k&&Math.abs(X-x)<2&&Math.abs(Y-y)<2}).map(s=>[k,s])},
 bouge=(a,L,f)=>{const q=B.ps[a];if(!q||calm())return f();const n=i=>{if(i>=L.length){B.put(q.e,a);return wait(f,480)}B.put(q.e,L[i]);wait(()=>n(i+1),520)};q.e.style.zIndex=70;n(0)},
 anime=(e,f)=>{const S=[...(e.ch?[[e.ch[0],e.ch.slice(1),0]]:[]),...(e.va?e.va.slice(1).map(s=>[e.va[0],[s],0]):[]),...(e.es=='roi'?roiEs():e.es||[]).map(([a,b])=>[a,[b],1])];
  const n=i=>{if(i>=S.length)return f&&f();const[a,L,non]=S[i],c=L[L.length-1];wait(()=>{const q=B.ps[a],pose=()=>{vu.push([c,non?'x':null,non?ROUGE:OR]);B.arr=[...(e.a||[]),...vu];B.paint()};if(calm()||!q){pose();return n(i+1)}wait(pose,L.length*520-160);bouge(a,L,()=>n(i+1))},calm()?0:i?60:500)};n(0)};
 /* un autre plateau : on le repose a neuf, sinon une piece semble avoir bouge toute seule */
 function pose(e){const b=e.f.split(' ')[0],av=g&&g.fen().split(' ')[0];neuf=!!av&&av!=b;if(neuf){for(const s in B.ps)B.ps[s].e.remove();B.ps={}}g=new Chess(e.f)}
 /* la main tenue, puis lachee : fleche, puis la piece a bouger, puis rien. Deux erreurs la font revenir */
 const guide=e=>{if(e.t!='joue'||p.g==3)return 0;const n=p.e.filter(x=>x.t=='joue').indexOf(e);return li<3?[2,2,1][n]||0:li<8?[1][n]||0:0};
 function etape(){T++;const e=p.e[j];if(B.flip!=dos(j)){B.flip=dos(j);B.init()}pose(e);last=null;fini=0;msg='';aide=guide(e);err=0;pris=null;vu=[];B.nf=!!(e.ap||e.m&&p.e[j+1]&&p.e[j+1].es);B.tp=null;B.miss=null;
  if(e.t=='joue'&&e.p){B.show(g,null,null);panneau();return wait(()=>{last=g.move(e.p);draw()},600)}
  draw();if(e.t=='dit'){const fin=()=>{if(e.r)marques(e)};if(e.m)film(e.m,()=>{if(e.va||e.es||e.ch)anime(e,fin);else marques(e)});else if(e.va||e.es||e.ch)anime(e,fin)}if(e.av)film(e.av)}
 function draw(){const e=p.e[j];B.show(g,last,e.t=='joue'&&!fini?joue:null);B.tp=e.t=='touche'&&!fini?touche:null;
  B.miss=e.t=='joue'&&!fini?()=>{faux();msg=`Pas par là. ${p.x}`;draw()}:null;
  if(e.t=='dit'&&!e.m&&!(e.r&&(e.va||e.es||e.ch))||e.t=='quiz'&&!fini&&e.r)marques(e);
  if(e.t=='joue'&&!fini){/* aucune piece choisie d'avance : la toucher la lacherait */if(aide){const s=solu(e);B.arrow(aide>1?[s.from,s.to]:[s.from,null,OR])}}
  if(e.t=='touche'&&!fini&&aide)B.arrow(...e.c.map(s=>[s,null,OR]));
  if(e.t=='touche'&&fini)B.arrow([pris,null,OR]);
  panneau()}
 function panneau(){const e=p.e[j],der=j+1==M;barre();
  let h=(neuf&&!e.nt&&j&&p.g!=3?'<p class="ppn">Nouvel exemple</p>':'')+(e.z?'<p class="ppn">Dans ta partie</p>':'')+(e.t=='dit'?`<p class="say">${e.x}</p>`:fini?`<p class="say">${e.t=='quiz'?`<strong>${pris==e.i?'Oui.':'Pas tout à fait.'}</strong> `:''}${e.b}</p>`:(msg?`<p class="say">${msg}</p>`:'')+`<p class="ask">${e.q}${aide>1&&err<2&&guide(e)>1?' Suis la flèche.':''}</p>`);
  if(e.n)h+=ppCoup(e.n);if(e.v)h+=ppVal();if(e.l)h+=ppLet(e.l>1);
  if(e.t=='quiz')h+=`<div class="ppq" role="group" aria-label="Choisis une réponse">${e.o.map((o,i)=>`<button data-i="${i}"${fini?' disabled':''} class="${fini?i==e.i?'ok':i==pris?'non':'':''}">${o}${fini&&i==e.i?'<i> : la bonne réponse</i>':''}</button>`).join('')}</div>`;
  $('#panel').innerHTML=ppEsp(h);$('#panel').scrollTop=0;if(e.t=='quiz'&&!fini)$('#panel .ppq').onclick=v=>{const b=v.target.closest('[data-i]');if(b)choix(+b.dataset.i)};
  const fait=e.t=='dit'||fini,av=['Retour',()=>{j--;etape()},'',!j];
  ctl([av,...(e.t=='dit'?e.m||e.va||e.es||e.ch?[['Revoir',()=>{const n=neuf;etape();neuf=n;panneau()}]]:[]:fini||e.t=='quiz'?[]:[['Aide-moi',()=>{aide=2;draw()},'',aide>1]]),[der?'Terminer':'Suivant',()=>{if(der)return bout();if(e.t=='dit'&&e.m){g=new Chess(e.f);for(const m of e.m)last=g.move(m)}j++;etape()},fait?'pri':'',!fait]]);if(fait&&j)$('#ctl .pri').focus({preventScroll:true})}
 function faux(){rate++;err++;if(e_t()=='joue'||err>1)aide=Math.max(aide,Math.min(2,err));B.shake()}
 const e_t=()=>p.e[j].t;
 function note(){fini=1;msg='';buzz(15)}
 function touche(s){const e=p.e[j];if(e.c.includes(s)){pris=s;note();snd('ok',.05);return draw()}faux();const q=g.get(s);msg=q?q.color=='b'&&!e.c.some(c=>(g.get(c)||{}).color=='b')?'Celle-là est aux noirs. Les tiennes sont en bas.':g.get(e.c[0])?`Là, c'est ${PPNM[q.type]}.`:`Là, c'est ${s}.`:`Là, c'est ${s}.`;draw()}
 function choix(i){const e=p.e[j];pris=i;note();if(i!=e.i){rate++;snd('non',.05)}else snd('ok',.05);draw();if(e.m)film(e.m);else if(e.ap)anime(e.ap)}
 function joue(m){const e=p.e[j];if(!bon(e,m)){faux();msg=(e.wm||{})[m.from+m.to]||e.w||'Pas celui-là.';B.shake();return draw()}
  last=g.move(m);note();if(p.k=='mats'){const n=Math.min(3,Math.max(P.pp.mats||0,p.e.slice(0,j+1).filter(x=>x.ok=='#').length));if(!(P.pp.mats>0))journal('premier_mat',{visite:Math.max(1,jLire().filter(x=>x.n=='ouverture').length)});P.pp.mats=n;save()}draw();if(e.ap)anime(e.ap)}
 function bout(){T++;B.tp=null;B.miss=null;const neuf1=!re||p.k=='mats'&&!P.pp.mx;if(p.k=='mats')P.pp.mx=1;else P.pp[p.k]=1;save();journal('pas_fini',{piece:p.k,essais:rate+M});if(neuf1)gain(p.k=='mats'?20:10,'l');
  $('#moves').innerHTML=`<div class="s10p" aria-hidden="true">${p.e.map(()=>'<i class="fa"></i>').join('')}</div>`;$('#panel').innerHTML=`<h2 class="good">${p.fin}</h2><p>${p.fx}</p>`;$('#panel').scrollTop=0;
  const s=ppSuite(p.k,re),n=PAS.find(x=>'pas-'+x.k==s);ctl([['Refaire',()=>playPas(p)],...(p.k=='mats'&&n&&!prFait()?[['Jouer',()=>go('premiere')]]:[]),[n?'Continuer':p.s?'Terminer':'Continuer',()=>go(n||!p.s?s:ppCarte().go),'pri']]);$('#ctl .pri').focus({preventScroll:true})}
 etape()}
