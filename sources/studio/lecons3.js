/* ==== lecons ajoutees a la fin de LESS : leurs numeros ne bougent plus. fi : 1 finales de pions, 2 finales de tours, 3 finales avancees (lecons4.js) ==== */
const LMEN=LESS.length;
LESS[FIN0+2].fi=2;LESS[FIN0+3].fi=2;
LESS.push(
{t:'Que menace son dernier coup ?',d:'Quatre questions, dans le même ordre, à chaque coup.',s:[
{m:'e4 e5 Nf3 Nf6 Nxe5 Nxe4 Qe2',x:'Tu as les noirs. Première question : quel est son dernier coup ? Sa dame vient d\'arriver en e2.',a:[['d1','e2']],h:['e2']},
{m:'e4 e5 Nf3 Nf6 Nxe5 Nxe4 Qe2',x:'Deuxième question : que menace-t-il ? Imagine qu\'il rejoue tout de suite. Sa dame prendrait ton cavalier e4, que rien ne défend.',a:[['e2','e4','#c22a1c']],h:['e4']},
{m:'e4 e5 Qh5 Nc6 Bc4 Nf6',x:'Troisième question : quels sont mes échecs et mes prises ? Ici, tu as les blancs. Son cavalier attaque ta dame, mais ne la recule pas trop vite. Regarde d\'abord tes échecs.',q:['Qxf7#'],ok:'Mat ! Sa menace n\'avait plus d\'importance.',no:'Il y a bien plus fort. Quel échec peux-tu donner avec ta dame ?'},
{m:'e4 e5 Nf3 Nf6 Nxe5 Nxe4 Qe2 Nf6',x:'Quatrième question, juste avant de lâcher la pièce : que peut-il répondre à mon coup ? Ici, les noirs ont reculé leur cavalier sans vérifier. Tu as les blancs : punis-les.',q:['Nc6+'],a:[['e2','e8']],ok:'Ton cavalier s\'écarte, ta dame donne échec, et le cavalier attaque la dame noire. Elle est perdue.',no:'Ta dame et le roi noir sont sur la même colonne. Seul ton cavalier e5 les sépare : où peut-il aller pour attaquer la dame ?'},
{m:'e4 e5 Nf3 Nf6 Nxe5 Nxe4 Qe2',x:'Même position, à toi avec les noirs. Son dernier coup, sa menace, tes prises, puis vérifie ta réponse.',q:['Qe7','d5'],ok:'La menace est parée, et l\'échec à la découverte ne gagne plus ta dame pour rien.',no:'Vérifie encore. Ton cavalier e4 est attaqué, et son cavalier e5 peut s\'écarter avec échec. Pense à ta dame, ou à un pion qui défend e4.'},
{m:'e4 e5 Nf3 Nc6 Bc4 Bc5 O-O Nf6 d3 O-O Bg5 h6 Bh4 g5',x:'À toi, avec les blancs. Il vient de pousser g5. Que menace ce pion ? Trouve la parade.',q:['Bg3','Nxg5'],ok:'Son pion attaquait ton fou, et la menace est parée.',no:'Son pion g5 attaque ton fou h4. Mets ce fou à l\'abri.'},
{m:'e4 e5 Nf3 Nc6 Bc4 Bc5 O-O Nf6 d3 O-O Bg5 h6 Bh4 g5',x:'À retenir : son dernier coup, sa menace, mes échecs et mes prises, puis je vérifie mon coup. Au début, ça prend dix secondes. Après, ça devient une habitude.'}]},
{fi:2,t:'La tour derrière le pion passé',d:'Derrière ton pion pour le pousser, derrière le sien pour le freiner.',s:[
{f:'8/r4pkp/P5p1/8/4K3/6P1/5P1P/R7 w - - 0 1',x:'L\'idée : mets ta tour derrière ton pion passé. À chaque pas du pion, elle gagne une case. La tour noire, bloquée devant lui, n\'a presque plus de coups.',a:[['a1','a6']],h:['a6']},
{f:'8/5pkp/6p1/P7/8/1r4P1/5PKP/4R3 w - - 0 1',x:'Ton pion a5 est passé. À toi : mets ta tour à la bonne place.',q:['Ra1'],ok:'Derrière le pion. Il est défendu, et prêt à avancer.',no:'Il y a plus simple. Va sur la colonne a, derrière ton pion.'},
{f:'8/4Rpkp/6p1/8/p7/1r4P1/5PKP/8 w - - 0 1',x:'Cette fois, le pion passé est à lui, en a4. La règle est la même : passe derrière.',q:['Ra7'],ok:'Le pion est surveillé par derrière. S\'il avance, ta tour le garde en vue.',no:'Le pion noir va avancer. Mets ta tour derrière lui, sur la colonne a.'},
{f:'8/r4pkp/P5p1/8/4K3/6P1/5P1P/R7 w - - 0 1',x:'La suite du plan : ta tour garde le pion, et ton roi va le rejoindre. C\'est lui qui chassera la tour noire.',a:[['e4','b6']]}],
jeu:{f:'8/r4pkp/P5p1/8/4K3/6P1/5P1P/R7 w - - 0 1',b:'dame',col:'a',c:'Amène ton pion a à dame. Pense à ton roi.'}},
{fi:2,t:'Couper le roi',d:'Une tour sur la bonne colonne, et le roi adverse ne passe plus.',s:[
{f:'1r6/8/8/1P3k2/1K6/8/4R3/8 w - - 0 1',x:'Ta tour tient toute la colonne e. Le roi noir ne peut pas la traverser : il reste loin de ton pion b. On dit qu\'il est coupé.',a:[['e2','e8']],h:['e1','e3','e4','e5','e6','e7','e8']},
{f:'7r/8/8/3k4/6P1/5K2/R7/8 w - - 0 1',x:'Ton pion est maintenant en g4, et le roi noir arrive. Coupe-lui la route.',q:['Re2'],ok:'La colonne e est fermée. Ton roi et ton pion peuvent avancer ensemble.',no:'Le roi noir s\'approche. Mets ta tour sur la colonne qui le sépare de ton pion.'},
{f:'4k3/1R6/8/4PK2/8/8/7r/8 w - - 0 1',x:'On peut aussi couper sur une rangée. Ici, ta tour b7 empêche le roi noir de quitter la dernière rangée.',a:[['b7','h7']],h:['d7','e7','f7']},
{f:'1r6/8/8/1P3k2/1K6/8/4R3/8 w - - 0 1',x:'Le plan : laisse ta tour couper le roi, et fais avancer ton roi et ton pion ensemble. Si la tour noire donne échec, ton roi se rapproche d\'elle ou s\'abrite près du pion.',a:[['b5','b8']]}],
jeu:{f:'1r6/8/8/1P3k2/1K6/8/4R3/8 w - - 0 1',b:'dame',c:'Le roi noir est coupé. Amène ton pion à dame.'}},
{fi:2,t:'Tour active, tour passive',d:'Avec un pion de moins, une tour active sauve souvent la partie.',s:[
{f:'8/R4pk1/6p1/7p/7P/p5P1/r4PK1/8 w - - 0 1',x:'Il a un pion de plus. Mais ta tour est derrière son pion, et la sienne lui bouche la route. Ta tour est active, la sienne est passive.',a:[['a7','a3']],h:['a2']},
{f:'r7/5pk1/6p1/7p/p6P/R5P1/5PK1/8 w - - 0 1',x:'La même finale, avec une tour passive. La tienne est coincée devant le pion : si elle quitte la colonne a, il avance. Le roi noir va venir la chasser, et les noirs ont de grandes chances de gagner.',h:['a3'],a:[['a8','a4','#c22a1c']]},
{f:'8/5pk1/6p1/7p/p6P/r5P1/3R1PK1/8 w - - 0 1',x:'À toi, avec un pion de moins. Donne un vrai travail à ta tour : fais-lui attaquer quelque chose.',q:['Rd4'],ok:'Elle attaque le pion a4. La tour noire doit rester sur la colonne a pour le garder.',no:'Ta tour attend, et son pion va avancer. Attaque-le tout de suite.'},
{f:'8/R4pk1/6p1/7p/7P/p5P1/r4PK1/8 w - - 0 1',x:'La méthode pour tenir : reste derrière le pion, et ne bouge pas tes pions sans raison. Si le roi noir va aider son pion, donne-lui des échecs par derrière.'}],
jeu:{f:'8/R4pk1/6p1/7p/7P/p5P1/r4PK1/8 w - - 0 1',b:'tient',n:15,sf:1,c:'Un pion de moins, mais une tour active. Tiens quinze coups.'}});
