<p align="center"><img src="logo/apercu.png" alt="Logo Au trait : un cheval blanc posé sur un trait bleu" width="640"></p>

# Au trait

Une appli web gratuite pour apprendre les échecs, pensée d'abord pour le téléphone.

Aux échecs, « avoir le trait », c'est quand c'est à toi de jouer.

## Ce qu'il y a dedans

- **Une position à jouer sur l'accueil**, à ton niveau, et la grande carte pour reprendre ce qui est en cours
- **Série de 10** : dix problèmes au doigt, dont une pépite, avec une vraie fin
- **Un choix qui s'adapte** : la moitié pour renforcer, un tiers d'idées aimées, le reste pour découvrir, avec la raison sous chaque problème
- **Garder ta progression** : un fichier, un lien ou un code, dans **Profil → Paramètres → Garder ma progression**
- **Mes positions** : garder, ranger et rejouer jusqu'à 300 positions
- **Créer un défi** : une position de ta partie, vérifiée par le moteur, qu'un ami joue sans compte
- **La position du vendredi** : une vraie partie par semaine, la même pour tout le monde, toujours jouable ensuite. 15 parties, chacune avec sa source
- **Ton mois en images** : jusqu'à cinq cartes tirées de tes données
- **Duel express** : trois minutes au plus contre un bot, à partir de 60 positions équilibrées, avec ou sans pendule
- **Un adversaire à ta taille** : le bot le plus proche de ton niveau de jeu, et trois sorties claires après deux défaites
- **Le film de ta partie** : jusqu'à trois moments vérifiés par le moteur, et un lien qui rejoue la partie
- **En fin de partie** : ton coup fort sur l'échiquier, vérifié par le moteur, et une seule suggestion, jamais deux fois de suite la même
- **Le bilan de partie** : une phrase vraie, la courbe et trois moments à toucher au plus. `node sources/outils/bilan.js` contrôle les phrases sur 20 parties
- **Tes vraies parties** : relie ton compte Chess.com ou Lichess, et l'appli lit tes nouvelles parties seulement quand tu appuies. `node sources/outils/importe.js` teste les règles
- **La course aux problèmes** : trois minutes ou sans chrono, de plus en plus dur, trois erreurs au plus, puis on revoit ses erreurs. Le niveau ne bouge pas
- **Le gros bouton de l'accueil** suit ta dernière action : partie en cours, Non-stop en cours, revanche, puis la suite logique
- **Ta première partie** : dès l'arrivée pour qui débute. Pépin te laisse une tour et un fou, avec trois aides qu'on enlève une par une. `node sources/outils/premiere.js` mesure les chances de gagner
- **Mamie Odette** : une gentille mamie qui joue terriblement bien. Le but est de tenir, et un lien (`#odette`) ouvre directement une partie contre elle
- **La pièce de l'accueil** : pion, puis fou au niveau 10, cavalier à 20, tour à 30, dame à 40 et roi à 50. Chaque nouvelle pièce écrase la précédente
- **Plein soleil** : six plateaux avec de vraies pièces en 3D et leurs ombres, ouverts à tous. Les images sont fabriquées avec Blender par `sources/outils/soleil`
- **Succès** : 49 logos dessinés, du plus facile au plus dur : chaque ouverture jouée et contrée, dix-sept mats, le coup brillant, la prise en passant, 10, 20 et 30 jours de suite, les problèmes, les bots et le dernier niveau. Les neuf plus durs sont dorés. `node sources/outils/succes.js` contrôle les motifs de mat
- **Premiers pas** : quinze leçons pour qui n'a jamais joué, de l'échiquier au mat, puis comment lire un coup (Dxe5, Cf3, O-O)
- **Mode clair** : un curseur où une tour noire (nuit) devient blanche (jour) en sautant sur un pion
- **Trois couleurs suffisent** : `--c60` (fond), `--c30` (cartes), `--c10` (action) : chaque palette a sa version sombre et sa version claire, dans `sources/couleurs.css`. Tout le reste en est un mélange
- **Des couleurs qui ont un sens** : l'accent montre où appuyer, une autre couleur est réservée aux réussites
- **Ma série** : une tour qui monte d'un étage par jour joué, avec des jours de repos qui ne cassent rien
- **Moins de texte** : une phrase, et le reste derrière « Pourquoi ? » ; réglage « Explications » dans les paramètres et pendant la partie
- **Un seul juge** : Stockfish note tes coups pendant la partie, et le bilan lit les mêmes notes. Une perte d'environ un pion ou plus est toujours signalée. `node outils/juge.js` et `node outils/consequence.js`, depuis `sources/`
- **Mes rappels** : deux semaines de rendez-vous dans l'agenda du joueur, un message différent à chaque fois ; rien n'est envoyé
- **Le déclic** : une position, l'idée, une autre position. En trois minutes, on voit ce qu'on vient d'apprendre
- **Le plan du jour** : dix minutes sur l'accueil, avec trois de tes erreurs, cinq problèmes sur ta faiblesse principale et une ouverture. Chaque ligne dit pourquoi
- **En prise ?** : trouve les pièces attaquées ou sans défenseur, puis un coup sûr. Séries de 10, 116 positions, de plus en plus dur. `cd sources && node outils/enprise.js` les contrôle
- **Mon répertoire** : une ouverture avec les Blancs, une contre 1.e4, une contre 1.d4. Tes révisions commencent par elles
- **S'il ne suit pas la ligne** : pour presque chaque variante, les coups adverses les plus joués et ta réponse. Compté sur 30 248 parties Lichess sous 1450 Elo de moyenne, réponses vérifiées avec Stockfish 19. `cd sources && node outils/ecarts.js` les contrôle
- **Menaces adverses** : son dernier coup se joue, tu désignes ce qu'il menace, puis tu trouves une parade. 60 positions de parties entre 800 et 1500, toutes les bonnes parades acceptées. `cd sources && node outils/menaces.js` les contrôle
- **Et s'il joue autre chose ?** : dans une ouverture, tu joues un coup pour l'adversaire. Stockfish dit s'il est bon, quoi répondre, et montre la suite. Rien n'est compté
- **Une question avant de jouer** : contre les bots, Kavi t'arrête parfois, avant un bon ou un mauvais coup. Quatre questions selon la vraie cause : sa menace, une pièce en prise, ton roi, sa réponse. Plus tu réponds bien, moins il demande. `cd sources && node outils/question.js`
- **Mon habitude de la semaine** : une seule, tirée de tes vraies parties, avec un exercice de trois positions par jour. Un progrès n'est annoncé qu'avec assez de parties. `cd sources && node outils/semaine.js`
- **Sans filet** : une partie avec pendule, sans indice, sans reprise et sans commentaire. Le bilan s'ouvre à la fin
- **Finales à jouer** : opposition, carré du pion, Lucena, Philidor, tour derrière le pion, roi coupé, tour active, Vancura, fous de couleurs opposées, forteresses. Chacune finit par une position contre Stockfish, et une position ratée revient dans les révisions. `cd sources && node outils/finales.js`
- **Pour les 1800 et plus** : Calcul (toute la variante, défenses comprises, avant la réponse), Position critique (60 positions calmes, un plan ou trois coups candidats, puis l'analyse), bilan des parties importées par moment et par type d'erreur, affichage sobre. `cd sources && node outils/critiques.js`
- **Niveau en problèmes** : il sert à choisir tes exercices. Ce n'est pas un classement Chess.com, Lichess ou FIDE
- **Ouvertures** : 75 variantes, avec l'idée derrière chaque coup
- **Problèmes** : 2 667 positions, choisies selon ton niveau
- **Bilan de tes vraies parties** : touche une partie, chaque coup est noté et expliqué sur l'appareil, les gaffes sont marquées, et tu peux rejouer le moment
- **Non-stop** : les problèmes s'enchaînent au doigt, sans fenêtre au milieu : coffrets et succès attendent « Terminer ». Toutes les six positions, une carte différente : une de tes gaffes, une ouverture ou la Course. Les dix premiers problèmes, une erreur coûte 10 points au plus. La difficulté monte et descend avec toi, et on y croise tes ouvertures, des pièges, des révisions et des types rares
- **Pour les avancés** : schémas de pensée, coups brillants, zugzwang, sous-promotions, huit coups et plus, sauvetages par le pat
- **Jouer** : 13 adversaires, de Pépin à Stockfish, un Elo estimé pour chacun (mesures dans `sources/outils/elo-bots.txt`), une pendule facultative (5, 10 ou 15 + 10) et un coach qui explique les coups
- **Comme d'habitude** : coups d'avance, flèches et cases rouges (clic droit, appui long ou crayon)
- **Leçons** : 27 leçons courtes (menaces, compter, échanges, plan, attaque du roi, tours, finales), puis comment mater. `cd sources && node outils/lecons.js` vérifie la légalité, les coups avec Stockfish, le matériel annoncé, les pièces nommées, et les gains ou nulles annoncés (avec `SF19=chemin/stockfish-19.js`, plus fiable en finale). Les parcours à l'écran se rejouent avec `python3 outils/ecrans.py`
- **Tes gaffes** : tes erreurs reviennent en exercices
- **À deux** : sur le même téléphone (prénoms, pendule, score, bilan), ou sur deux téléphones du même Wi-Fi, en direct et sans serveur (en essai)
- **Duel entre potes** : un lien, les cinq mêmes problèmes, sans compte
- **Mes progrès** : ta courbe, ce que tu retiens, et quoi travailler
- **Ma semaine** : ton rythme, sans série à tenir, et un rendez-vous dans ton agenda si tu veux
- **Ton cavalier** : il se dessine trait par trait quand tu montes de niveau
- **Des sons enregistrés** : vraies pièces sur un échiquier, hauteur qui varie à chaque coup
- **Un coffret à ouvrir** à chaque niveau, avec un nouveau set d'échiquier dedans
- 50 sets d'échiquier à débloquer, 7 thèmes de couleurs et un mode sur mesure
- Un mode léger pour les vieux téléphones

## L'installer sur ton téléphone

Ouvre l'adresse du site sur ton téléphone, puis touche **Installer** sur l'accueil. L'appli te guide.

- **Android** : Chrome propose l'installation directement.
- **iPhone** : dans Safari, bouton Partager, puis « Sur l'écran d'accueil ».

Une fois ouverte une première fois avec du réseau, elle marche ensuite sans internet.

## La lancer sur ton ordinateur

```bash
python3 -m http.server 8000
```

Puis ouvre http://localhost:8000. Ouvrir `index.html` d'un double-clic ne suffit pas : le navigateur bloquerait le chargement des problèmes.

## La mettre en ligne

Le site est fait de simples fichiers, sans serveur. Avec GitHub Pages : **Settings → Pages → Deploy from a branch → `main` → `/ (root)`**.

## Ce qui ne marche pas encore hors de Claude

La progression est gardée sur l'appareil. La sauvegarde en ligne et le classement entre joueurs utilisent des fonctions de Claude : il faudra un serveur pour les remplacer. En attendant, on peut garder sa progression dans un fichier ou un lien de reprise (dans Profil, Paramètres). Le lien contient toute la progression après le `#`, donc elle ne passe par aucun serveur.

## Ce que l'appli garde

Tout reste dans le navigateur : la progression, les réglages, et un petit journal (500 lignes, 90 jours) qui note quand une leçon, un problème, une partie ou une révision est finie. Il ne contient ni pseudo ni texte saisi, et il s'efface depuis **Profil → Paramètres → Confidentialité**.

Rien n'est envoyé. Un envoi est prévu dans `sources/studio/journal.js`, mais il ne fait rien tant que `MESURE_URL` est vide, et il demanderait d'abord l'accord du joueur.

## Modifier l'appli

Ne modifie pas `index.html` ni `app.js` à la main, ils sont fabriqués et allégés à partir de `sources/`. La version lisible, pour chercher un problème, est `sources/studio/maquette/page.html` après une construction.

`sw.js` donne une empreinte à chaque fichier : à une mise à jour, le téléphone ne télécharge que ce qui a changé. `python3 site/ecrans.py` refait les images montrées à l'installation.

```bash
cd sources
npm install
pip install playwright && playwright install chromium
bash construire.sh
```

Il faut Python 3 et Node. Le dossier `sources/site/` contient ce qui rend l'appli installable. `sources/studio/logo.py`, qui refait les images du logo, demande en plus `fonttools` et la police Gabarito.

Pour ajouter des problèmes faciles depuis la base ouverte de Lichess : `python3 outils/ajouter_faciles.py lichess_db_puzzle.csv 200 400 800` (nombre, niveau min, niveau max), puis `python3 outils/courts.py`, `textes_humains.py` et `raisons.py`, enfin `cd sources && node outils/verifier.js` (il faut `pip install chess`). La deuxième liste, `problemes-2.json`, vient de `outils/types_problemes.py`, `pats.py`, `pats_roi.py`, `celebres2.py`, réunis par `assembler.py` : chaque coup y est contrôlé par Stockfish. Les défis tirent dans `studio/duels.json`, qui ne doit pas changer : sinon les anciens codes donneraient d'autres problèmes.

`cd sources && node outils/express.js verif` contrôle les positions du duel express, `cd sources && node outils/adversaire.js` simule 1 000 parties par profil.

`cd sources && node outils/gouts.js` simule des joueurs pour vérifier le choix des problèmes. Les positions du vendredi sont dans `studio/vendredis.js` ; `cd sources && node outils/vendredis.js` contrôle leurs coups, et une fiche sans `ok:1` ne s'affiche pas.

## Merci à

| Élément | Auteur | Licence |
|---|---|---|
| Règles du jeu, chess.js | Jeff Hlywa | BSD, voir `sources/licences/chessjs.txt` |
| Moteur Stockfish 10, [version JavaScript](https://github.com/nmrugg/stockfish.js) | L'équipe Stockfish, Nathan Rugg | GPL v3, voir `stockfish-licence.txt` |
| Pièces classiques | Colin M.L. Burnett | BSD |
| Sons des pièces, retouchés | [Stefan Haack, chess-console](https://github.com/shaack/chess-console) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr) |
| Autres sons (chocs, loquets, jetons) | [Kenney](https://kenney.nl) | CC0 |
| Problèmes | Base ouverte de Lichess | CC0 |
| Polices Gabarito et Figtree | Google Fonts | OFL |

Le nom, le logo, le cheval et les pièces du set Atelier ont été dessinés pour cette appli.
