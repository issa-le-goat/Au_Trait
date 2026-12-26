# ---- avec les blancs
@logo('italienne','w')
def _(l):  # le fou tire en diagonale : le pion f7 saute
    l.til(60,0,60).til(0,60,60)
    l.ray(38,82,91,29,9,24)
    l.pc('B',22,112,72,'w',40)
    l.pc('P',84,58,56,'b',28)
@logo('espagnole','w')
def _(l):  # le fou torero : le cavalier fonce dans la cape
    l.p('M0 100H120V120H0z','S')
    l.pc('N',90,107,84,'b',-12)
    l.p('M24 34H60C64 50 52 62 58 80C60 90 54 96 47 90C40 98 32 96 27 88C36 72 20 56 24 34Z','A').li('M36 37C38 54 32 66 39 88M48 37C52 54 43 68 48 86','G',2.2)
    l.li('M14 34H64','I',4.5,stroke_linecap='round')
    l.pc('B',18,112,70,'w',0)
@logo('ecossaise','w')
def _(l):  # le pion casse le centre en quatre
    l.add('<g transform="rotate(-14 32 40)">').til(6,16,38,'I').add('</g><g transform="rotate(13 90 36)">').til(72,14,38,'A').add('</g><g transform="rotate(12 26 88)">').til(4,70,34,'A').add('</g><g transform="rotate(-11 96 90)">').til(80,72,34,'I').add('</g>')
    l.pc('P',60,112,98,'w')
@logo('gambit-dame','w')
def _(l):  # la dame offre un pion sur un plateau
    l.p('M0 120L120 0V120z','S')
    l.pc('Q',43,114,94,'w',-7)
    l.p('M64 92H118V98H112A21 13 0 0 1 70 98H64z','A')
    l.pc('P',91,91,48,'w')
@logo('londres','w')
def _(l):  # le fou sort de la grille de pions avant qu'elle se ferme
    l.til(60,0,60,'A')
    l.pc('P',16,57,43,'w').pc('P',40,57,43,'w').pc('P',16,111,43,'w').pc('P',40,111,43,'w')
    l.pc('B',88,112,92,'w',7)
@logo('alien','o')
def _(l):  # la soucoupe-cavalier enleve le roi
    l.p('M36 54L4 120H116L84 54z','A')
    l.pc('K',62,116,50,'b',20)
    l.pc('N',58,58,60,'w')
    l.p('M10 48C10 40 34 38 60 38S110 40 110 48S86 62 60 62S10 56 10 48Z','I').p('M20 47C30 43 44 42 60 42S90 43 100 47C90 50 76 51 60 51S30 50 20 47Z','S')
    for x in(30,60,90):l.p(f'M{x-4} 55a4 4 0 1 0 8 0a4 4 0 1 0-8 0z','A')
# ---- avec les noirs
@logo('sicilienne','b')
def _(l):  # le pion de l'aile fauche le pion du centre
    l.til(60,0,60).til(0,60,60)
    l.p('M8 52A52 52 0 0 1 100 62L112 58L98 88L76 70L87 66A38 38 0 0 0 20 58Z','A')
    l.pc('P',74,34,50,'w',72)
    l.pc('P',42,114,72,'b',10)
@logo('francaise','b')
def _(l):  # front contre front : le pion noir tient, un autre le soutient
    l.p('M0 104H120V120H0z','S')
    l.p('M53 0L62 36L98 22L70 48H36L8 22L44 36Z','A')
    l.pc('P',118,110,66,'b',-22)
    l.pc('P',16,110,84,'w',22).pc('P',90,110,84,'b',-22)
@logo('caro-kann','b')
def _(l):  # le mur est ferme, mais le fou est deja dehors
    for j,y in enumerate((6,30,54,78,102)):
        for i in range(-1,4):
            x=i*28+(14 if j%2 else 0)
            if x+26<=70:l.p(f'M{x} {y}h26v21h-26z','S')
    l.p('M58 12L120 20V120H58z','A')
    l.pc('B',84,112,88,'b',9)
@logo('scandinave','b')
def _(l):  # la dame sort tout de suite, en eclair
    l.p('M100 -6L52 56H76L44 126L118 44H92L126 -6Z','A')
    l.pc('Q',44,112,88,'b',-10)
@logo('est-indienne','b')
def _(l):  # la vague de pions deferle sur le roi
    l.p('M0 66C20 40 46 42 60 60C76 80 100 80 120 62V120H0Z','A')
    l.pc('K',78,62,58,'w',24)
    l.pc('P',22,114,62,'b',10).pc('P',56,120,62,'b',10).pc('P',92,126,62,'b',10)
@logo('moderne','b')
def _(l):  # le fou embusque sous son toit, toute la diagonale devant lui
    l.ray(40,82,128,-6,10,34,'A')
    l.pc('B',38,112,74,'b')
    l.p('M2 60L38 24L74 60L67 67L38 38L9 67Z','I')
# ---- contrer
@logo('contre-alien','c')
def _(l):  # la soucoupe est tombee, le roi est debout dessus
    l.p('M0 98H120V120H0z','S')
    l.add('<g transform="rotate(-13 60 90)">').p('M6 88C6 80 32 77 60 77S114 80 114 88S88 104 60 104S6 97 6 88Z','I').p('M18 87C30 83 44 82 60 82S90 83 102 87C90 90 76 91 60 91S30 90 18 87Z','W').add('</g>')
    l.pc('N',70,108,46,'w',62)
    l.pc('K',44,84,76,'b')
@logo('contre-caro','c')
def _(l):  # le pion belier ouvre le mur
    for j,y in enumerate((0,24,48,72,96)):
        for i in range(5):
            x=52+i*28+(14 if j%2 else 0)-14
            if (j,i) not in((1,0),(2,0),(2,1),(3,0)):l.p(f'M{x} {y}h26v22h-26z','S')
    l.add('<g transform="rotate(24 84 26)">').p('M76 18h20v14h-20z','I').add('</g><g transform="rotate(-30 92 84)">').p('M88 76h18v13h-18z','I').add('</g><g transform="rotate(12 104 54)">').p('M98 46h20v15h-20z','I').add('</g>')
    l.ray(-4,62,40,60,46,30,'A')
    l.pc('P',18,64,84,'w',84)
@logo('contre-moderne','c')
def _(l):  # la diagonale vient mourir sur le mur de pions
    l.ray(20,30,72,74,8,22,'I')
    l.pc('B',24,54,50,'b')
    l.p('M0 106H120V120H0z','S')
    l.pc('P',46,114,60,'w').pc('P',74,114,60,'w').pc('P',102,114,60,'w')
@logo('contre-italienne','c')
def _(l):  # le tir du fou se brise sur le pion noir
    l.ray(30,86,74,42,13,13,'A')
    l.p('M58 22h9v9h-9zM44 14h7v7h-7zM66 6h6v6h-6zM42 32h5v5h-5z','A')
    l.pc('B',18,112,60,'w',42)
    l.pc('P',88,113,92,'b')
@logo('contre-espagnole','c')
def _(l):  # le mur de Berlin : le fou rebondit
    for j,y in enumerate((52,68,84,100,116)):
        for i in range(6):
            x=i*24-(12 if j%2 else 0);l.p(f'M{x} {y}h22v14h-22z','I')
    l.p('M0 38h18v12H0zM26 38h18v12H26zM76 38h18v12H76zM102 38h18v12h-18z','I')
    l.li('M2 26C22 2 46 6 58 40','A',5,stroke_dasharray='9 7')
    l.pc('B',72,46,58,'w',38)
@logo('contre-ecossaise','c')
def _(l):  # deux tirs croises sur le cavalier
    l.ray(26,40,62,84,8,20,'I').ray(94,40,58,84,8,20,'I')
    l.pc('N',60,115,64,'w')
    l.pc('B',24,54,48,'b').pc('Q',96,54,48,'b')
@logo('contre-gambit-dame','c')
def _(l):  # cadeau accepte : le pion noir a pris le pion blanc
    l.p('M0 100H120V120H0z','S')
    l.pc('P',104,88,86,'w',-90)
    l.pc('P',42,68,60,'b')
@logo('contre-londres','c')
def _(l):  # la dame prend b2 dans le dos du fou
    l.ray(34,40,34,92,10,26,'I')
    l.pc('Q',34,54,48,'b')
    l.pc('P',34,113,46,'w')
    l.pc('B',88,113,88,'w',8)
@logo('contre-sicilienne','o')
def _(l):  # le cavalier saute par-dessus la defense
    l.p('M2 118A58 58 0 0 1 118 118H102A42 42 0 0 0 18 118Z','S')
    l.pc('P',38,116,34,'b').pc('P',60,116,34,'b').pc('P',82,116,34,'b')
    l.pc('N',64,78,70,'w',-16)
@logo('contre-francaise','c')
def _(l):  # le fou noir reste derriere les barreaux
    l.p('M12 0H108V120H12z','S')
    l.pc('B',60,106,84,'b')
    for x in(24,48,72,96):l.p(f'M{x-3} 0h6v120h-6z','W')
    l.p('M0 10H120V18H0zM0 104H120V112H0z','W')
@logo('contre-scandinave','c')
def _(l):  # le cavalier chasse la dame
    l.p('M0 30H38V36H0zM0 46H24V52H0zM0 62H30V68H0z','S')
    l.pc('Q',90,108,64,'b',18)
    l.pc('N',40,112,82,'w',12,fl=1)
@logo('contre-est-indienne','c')
def _(l):  # la baionnette
    l.pc('P',98,40,38,'b',24).pc('P',106,90,42,'b',24)
    l.p('M48 58L96 16L70 76Z','I').p('M56 58L85 32L68 65Z','W')
    l.pc('P',28,114,80,'w',30)
# ---- les grands
@logo('problemes','o')
def _(l):  # la fourchette : un cavalier, deux cibles
    l.p('M53 84V66H21V44L27 36L33 44V55H87V44L93 36L99 44V66H67V84Z','I')
    l.pc('K',27,37,34,'w').pc('Q',93,37,34,'w')
    l.pc('N',60,116,60,'b')
@logo('bots','o')
def _(l):  # un petit pion debout sur le roi tombe
    l.p('M0 100H120V120H0z','S')
    l.pc('K',112,96,96,'b',-90)
    l.pc('P',56,78,64,'w')
@logo('niveau','o')
def _(l):  # le dernier trait du cavalier
    l.pc('N',52,113,98,'b')
    l.add('<g transform="translate(80 42) rotate(40)">').p('M-8 -34H8V-10L0 4L-8 -10Z','W').p('M-3.200 -2L0 4L3.200 -2Z','I').li('M-8 -34H8V-10L0 4L-8 -10ZM-8 -10H8M-8 -27H8','I',2.4,stroke_linejoin='round').add('</g>')
# ---- les mats
@logo('baiser','m')
def _(l):  # la dame colle le roi, sans qu'il puisse la prendre
    l.p('M60 20C54 4 32 6 32 24C32 40 50 48 60 60C70 48 88 40 88 24C88 6 66 4 60 20Z','A')
    l.pc('Q',34,114,70,'w',12).pc('K',87,114,70,'b',-11)
@logo('couloir','m')
def _(l):  # la tour balaie le couloir, les pions enferment leur roi
    l.p('M0 22H120V54H0z','S').ray(20,38,90,38,8,26,'A')
    l.pc('R',22,62,52,'w').pc('K',90,62,56,'b')
    l.pc('P',34,116,46,'b').pc('P',62,116,46,'b').pc('P',90,116,46,'b')
@logo('escalier','m')
def _(l):  # deux tours montent marche apres marche
    l.p('M0 120V92H34V70H68V46H120V120Z','A')
    l.pc('R',18,93,50,'w').pc('R',52,71,50,'w').pc('K',94,47,46,'b',14)
@logo('berger','m')
def _(l):  # la houlette du berger, la dame tombe sur f7
    l.li('M20 122V44C20 6 64 12 56 38C52 50 38 46 40 36','A',9,stroke_linecap='round')
    l.pc('K',94,112,62,'b',12)
    l.pc('Q',54,112,72,'w',12)
@logo('pion','m')
def _(l):  # un simple pion fait tomber le roi
    l.p('M44 48L46 6L60 34L88 8L70 46Z','A')
    l.pc('K',76,112,78,'b',20)
    l.pc('P',28,112,66,'w',14)
@logo('promotion','m')
def _(l):  # le pion arrive en haut et porte la couronne
    l.p('M0 0H120V24H0z','S').p('M44 120V52H26L60 14L94 52H76V120Z','A')
    l.pc('P',60,116,58,'w').p('M38 26L48 36L60 20L72 36L82 26L77 52H43Z','G').p('M40 30L49 38L60 24L71 38L80 30L75.500 50H44.500Z','W')
@logo('opera','m')
def _(l):  # le roi sur scene, la tour dans la lumiere
    l.p('M60 -6L14 120H106Z','A')
    l.pc('K',76,106,66,'b').pc('R',42,106,56,'w')
    l.p('M0 0H34C32 44 20 74 0 96ZM120 0H86C88 44 100 74 120 96Z','I').li('M12 0C12 34 8 60 0 78M24 0C23 40 14 70 0 88M108 0C108 34 112 60 120 78M96 0C97 40 106 70 120 88','S',2.4).p('M0 0H120V10H0z','W')
@logo('epaulettes','m')
def _(l):  # le roi coince entre ses deux tours
    l.ray(60,120,60,60,40,12,'A')
    l.pc('R',20,82,64,'b').pc('R',100,82,64,'b').pc('K',60,82,78,'b')
    l.pc('Q',60,132,50,'w')
@logo('decouverte','m')
def _(l):  # le cavalier s'ecarte, la tour etait derriere
    l.ray(20,88,96,88,14,24,'A')
    l.pc('R',18,112,54,'w').pc('K',98,112,60,'b',8)
    l.pc('N',58,60,56,'w',-10)
@logo('boden','m')
def _(l):  # deux fous en croix
    l.ray(14,102,96,8,9,19,'A').ray(106,102,24,8,9,19,'A')
    l.pc('K',60,66,54,'b')
    l.pc('B',20,117,54,'w').pc('B',100,117,54,'w')
@logo('legal','m')
def _(l):  # la dame est sacrifiee, trois petites pieces suffisent
    l.p('M0 100H120V120H0z','S')
    l.pc('K',62,62,54,'b')
    l.pc('N',24,82,50,'w',0,1).pc('N',98,82,50,'w').pc('B',62,112,46,'w',0)
    l.pc('Q',4,110,40,'w',84)
@logo('anastasie','m')
def _(l):  # le roi contre le bord, la tour remonte la bande
    l.p('M108 0H120V120H108z','I').ray(88,110,88,40,8,24,'A')
    l.pc('K',88,56,52,'b').pc('P',56,52,38,'b')
    l.pc('R',88,115,46,'w').pc('N',32,104,64,'w',0,1)
@logo('arabe','m')
def _(l):  # le roi dans le coin, la tour gardee par le cavalier
    l.p('M0 0H120V12H0zM108 0H120V120H108z','I')
    l.li('M36 78V50H60','A',9,stroke_linejoin='round').p('M56 34L76 50L56 66Z','A')
    l.pc('K',88,58,46,'b').pc('R',88,108,46,'w')
    l.pc('N',36,114,60,'w',0,1)
@logo('base','m')
def _(l):  # la cage se referme
    for a,c in((4,'S'),(18,'A'),(32,'S')):l.p(f'M{a} {a}H{120-a}V{120-a}H{a}z',c)
    l.pc('K',72,82,48,'b').pc('R',36,114,58,'w').pc('K',102,116,52,'w')
@logo('etouffe','o')
def _(l):  # etouffe par ses propres pieces, le cavalier regarde de haut
    l.pc('R',26,86,52,'b').pc('R',94,86,52,'b').pc('K',60,88,64,'b')
    l.pc('P',18,122,48,'b').pc('P',46,122,48,'b').pc('P',74,122,48,'b').pc('P',102,122,48,'b')
    l.pc('N',60,42,46,'w')
@logo('double','o')
def _(l):  # deux echecs d'un coup
    l.ray(22,34,58,84,8,26,'A').ray(98,34,62,84,8,26,'A')
    l.pc('K',60,116,70,'b')
    l.pc('B',22,54,50,'w').pc('R',98,54,46,'w')
@logo('roque','o')
def _(l):  # le roi et la tour se croisent, et c'est mat
    l.li('M88 40C88 8 34 8 32 30','A',8).p('M20 28H46L32 47Z','A')
    l.li('M26 52C26 26 72 18 82 36','I',8).p('M70 38L96 30L90 54Z','I')
    l.pc('K',112,110,62,'b',-90)
    l.pc('R',30,102,48,'w').pc('K',74,82,42,'w')
# ---- les beaux coups
@logo('brillant','b')
def _(l):  # un diamant, et la dame qui s'offre
    l.p('M28 14H92L116 46L60 116L4 46Z','A').p('M28 14L40 46H4ZM92 14L80 46H116Z','S').p('M40 46H80L60 116Z','#6f9dff')
    l.li('M4 46H116M28 14L40 46L60 14L80 46L92 14M40 46L60 116L80 46','G',2.4,stroke_linejoin='round')
    l.pc('Q',60,100,70,'w')
@logo('passant','w')
def _(l):  # le pion noir file de deux cases, le blanc le prend au passage
    l.til(60,0,40).til(20,40,40).til(100,40,40).til(60,80,40)
    l.p('M66 0H94V60H66z','A')
    l.pc('P',80,92,56,'b')
    l.li('M22 74C24 40 40 22 62 22','I',6,stroke_dasharray='9 7').p('M58 10L78 22L58 34Z','I')
    l.pc('P',26,114,60,'w')
# ---- les jours de suite : la tour gagne des etages
def tour(l,n,c):
    b=112;h=20
    for k in range(n):
        y=b-h*(k+1);l.p(f'M30 {y}H90V{y+h-2.5}H30z',c)
        for x in((46,68) if k%2 else (38,58,78)):l.p(f'M{x-1.2} {y}h2.400v{h-2.5}h-2.400z','G')
    y=b-h*n-2.5
    l.p(f'M24 {y-10}H96V{y}H24z',c).p(f'M24 {y-30}H40V{y-20}H52V{y-30}H68V{y-20}H80V{y-30}H96V{y-12.5}H24z',c)
@logo('jours10','b')
def _(l):
    l.p('M0 112H120V120H0z','S').p('M84 26A16 16 0 1 0 116 26A16 16 0 1 0 84 26Z','A');tour(l,1,'W')
@logo('jours20','b')
def _(l):
    l.p('M0 112H120V120H0z','S').p('M72 34A26 26 0 1 0 124 34A26 26 0 1 0 72 34Z','A');tour(l,2,'W')
@logo('jours30','o')
def _(l):
    l.p('M14 60A46 46 0 1 0 106 60A46 46 0 1 0 14 60Z','A').p('M0 112H120V120H0z','I');tour(l,3,'I')
    l.p('M58 0H62V22H58z','I').p('M62 1L84 7L62 14Z','I')
