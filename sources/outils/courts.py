"""Ecrit le champ « court » de problemes.json : l'idee en 14 mots au plus, tiree des faits deja verifies dans l'explication longue.
Lancer depuis sources/ : python3 outils/courts.py [--voir N]. Une phrase courte ne dit rien que la longue ne dise pas."""
import json, re, sys
F = '../problemes.json'; D = json.load(open(F))
G = r"((?:la|le|ta|ton|leur|sa|son) (?:tour|dame|fou|cavalier|roi|pion))"
up = lambda t: t[0].upper() + t[1:]
nb = lambda t: len([w for w in t.split() if re.search(r'\w', w)])
FIXE = {
    'Tu acceptes de donner une pièce': "Tu donnes une pièce pour en reprendre davantage à la fin.",
    'Le sacrifice attire une pièce': "Le sacrifice attire une pièce sur une mauvaise case.",
    "L'échange détourne une pièce": "L'échange détourne une pièce de sa défense.",
    'La première prise supprime un défenseur': "La première prise supprime un défenseur.",
    'Le dernier coup adverse laissait': "Le dernier coup adverse laissait une pièce mal défendue.",
    "Une pièce adverse n'avait plus": "Une pièce adverse n'avait plus de case de fuite.",
    'Le coup juste pare la menace': "Ton coup pare la menace et garde le gain.",
    'Le coup clé ne prend rien': "Ton premier coup crée une menace imparable.",
    'Au lieu de reprendre tout de suite': "Avant de reprendre, tu glisses un coup plus fort.",
}
def court(p):
    w = p['why']; low = lambda m: m[0].lower() + m[1:]
    for k, v in FIXE.items():
        if w.startswith(k): return v
    if p['c'] == 'mats':
        m = re.match(r'(La|Le) (\w+) en (\w\d) donne échec\. Le roi en \w\d (.*?)[.:,]', w)
        nom = re.search(r"Ce schéma s'appelle le (mat [^.]+)\.", w)
        r = m[4]; fin = "son roi est gêné par ses propres pièces" if 'gêné' in r else "le roi est gêné par sa propre pièce" if 'bouchée' in r else "le roi n'a plus de case"
        return f"{up(nom[1]) if nom else 'Mat'} : {'ta' if m[1]=='La' else 'ton'} {m[2]} donne échec, {fin.replace('son roi','le roi')}."
    if p['c'] == 'fourchettes':
        m = re.match(r'(La|Le) (\w+) en \w\d touche (.*?)\.', w)
        return f"Fourchette : {'ta' if m[1]=='La' else 'ton'} {m[2]} touche {re.sub(r' en [a-h][1-8]', '', m[3])}."
    if p['c'] == 'promotion':
        m = re.match(r"Ton pion se transforme en (\w+) en (\w\d)", w); return f"Ton pion devient {m[1]} en {m[2]}, et rien ne l'arrête."
    if p['c'] == 'enfilades':
        m = re.match(r"(.*?) en (\w\d) et (.*?) en (\w\d) sont alignés", w); return f"Enfilade : {low(m[1])} doit s'écarter, et {m[3]} derrière tombe."
    if p['c'] == 'decouvertes':
        m = re.match(r"Quand la pièce part, (.*?) en (\w\d) attaque soudain (.*?) en (\w\d)", w); return f"Découverte : une pièce part, et {m[1].replace('la ','ta ').replace('le ','ton ')} attaque {m[3]}."
    if p['c'] == 'clouages':
        m = re.match(r"(.*?) en (\w\d) est bloqu", w); return f"Clouage : {low(m[1])} ne peut pas quitter la ligne, son roi est derrière."
    return None  # positions celebres : la premiere phrase entiere suffit
n = 0
for p in D:
    if 'why' not in p or p.get('court'): continue  # deja fait
    c = court(p)
    if c: assert nb(c) <= 15, (nb(c), c); p['court'] = c; n += 1
    else: p.pop('court', None)
if '--voir' in sys.argv:
    k = int(sys.argv[-1]); vus = set()
    for p in sorted((p for p in D if p.get('court')), key=lambda p: p['r'])[:k]:
        print(p['r'], p['id'], '|', p['court'])
else: open(F, 'w').write(json.dumps(D, ensure_ascii=False, separators=(',', ':'))); print(n, 'phrases courtes')
