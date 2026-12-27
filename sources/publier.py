"""Transforme la page construite en site installable, a la racine du depot."""
import gzip, hashlib, json, os, re, shutil, subprocess
R = '../'
emp = lambda b: hashlib.sha256(b).hexdigest()[:10]
v = lambda f: f + '?v=' + emp(open(R + f, 'rb').read())
shutil.copy('studio/sons.json', R + 'sons.json')
h = open('studio/maquette/index.html').read()
i = h.index('</style>\n<svg width') + len('</style>')
tete = '''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="Apprends les échecs coup par coup : ouvertures expliquées, problèmes, leçons et adversaires de tous niveaux. Gratuit.">
<meta name="theme-color" content="#111217">
<meta property="og:title" content="Au trait">
<meta property="og:description" content="Apprends les échecs coup par coup. Gratuit.">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:url" content="https://issa-le-goat.github.io/Au_Trait/">
<meta property="og:image" content="https://issa-le-goat.github.io/Au_Trait/logo/partage.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Un cavalier d'échecs blanc à côté du nom Au trait">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="https://issa-le-goat.github.io/Au_Trait/">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="logo/icone.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="logo/icone-180.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Au trait">
<meta name="apple-mobile-web-app-status-bar-style" content="black">
<style>:root{padding-top:var(--sat,0px)}*,*::before,*::after{box-sizing:border-box}body{margin:0;font:14px/1.5 system-ui,sans-serif}img{max-width:100%}[hidden]{display:none!important}
'''
for nom, poids in (('Gabarito', (700, 800)), ('Figtree', (400, 600, 700))):
    for p in poids:
        tete += f"@font-face{{font-family:{nom};font-weight:{p};font-display:swap;src:url(polices/{nom.lower()}-{p}.woff2) format('woff2')}}\n"
tete += '</style>\n'
debut, corps = h[:i], h[i:]
debut, n = re.subn(r'<link href="https://fonts\.googleapis\.com[^>]*>\n?', '', debut)
assert n == 1
# hors de Claude, les images de parties passent par le partage du telephone ou un telechargement
a = 'let DLN=null;'
assert corps.count(a) == 1
corps = corps.replace(a, "let DLN=window.claude?null:{save:async({filename:n,data:b})=>{const f=new File([b],n,{type:b.type});if(b.type!='text/calendar'&&matchMedia('(pointer:coarse)').matches&&navigator.canShare&&navigator.canShare({files:[f]}))return navigator.share({files:[f]});const l=document.createElement('a');l.href=URL.createObjectURL(b);l.download=n;l.click();setTimeout(()=>URL.revokeObjectURL(l.href),5000)}};")
# l'appli reste entre la barre de l'heure et la barre du bas du telephone
debut = re.sub(r'<meta name="claude:viewport-fit-sides"[^>]*>\n?', '', debut)
page = tete + debut + '\n<style>\n' + open('site/installer.css').read() + '</style>\n</head>\n<body>' + corps + '\n<script src="installer.js"></script>\n</body>\n</html>\n'
# certains Android etendent l'appli sous leurs barres sans le dire : voir site/bords.js
for cote, nom in (('top', '--sat'), ('bottom', '--sab')):
    page = page.replace(f'env(safe-area-inset-{cote},0px)', f'var({nom},env(safe-area-inset-{cote},0px))')
assert page.count('var(--sat,') > 5 and page.count('var(--sab,') > 5
page = page.replace('</style>\n', '</style>\n<script>' + open('site/bords.js').read() + '</script>\n', 1)
# version lisible, pour les essais
open('studio/maquette/page.html', 'w').write(page)
# version publiee : une petite page qui s'affiche tout de suite, et le code a part, garde et prepare une fois pour toutes par le navigateur
S = list(re.finditer(r'<script>(.*?)</script>\n?', page, re.S)); assert len(S) == 4
licence = re.match(r'\s*/\*.*?\*/', S[1][1], re.S)[0].strip(); assert 'Jeff Hlywa' in licence
code = '\n;\n'.join(m[1] for m in S[1:]) + "\n;{const a=document.getElementById('amorce');a&&a.remove();document.documentElement.style.removeProperty('--fond')}"
for f in ('problemes.json', 'problemes-2.json', 'sons.json'):
    assert code.count(f"fetch('{f}')") == 1, f; code = code.replace(f"fetch('{f}')", f"fetch('{v(f)}')")
for m in reversed(S[1:]): page = page[:m.start()] + page[m.end():]
page = page.replace(S[0][0], '<script>' + open('site/avant.js').read().strip() + S[0][1] + '</script>\n', 1)
CS = re.compile(r'<style>(.*?)</style>\n?', re.S); feuilles = [m[1] for m in CS.finditer(page)] + [open('site/amorce.css').read()]
o = json.loads(subprocess.run(['node', 'site/minifier.js'], input=json.dumps({'js': code, 'css': feuilles}), capture_output=True, text=True, check=True).stdout)
open(R + 'app.js', 'w').write(licence + '\n' + o['js'])
open(R + 'installer.js', 'w').write(open('site/installer.js').read())
css = re.sub(r'url\((polices/[^)]+)\)', lambda m: f'url({v(m[1])})', '\n'.join(o['css']))
page = CS.sub('', page)
avance = ''.join(f'<link rel="preload" href="{v("polices/" + p)}" as="font" type="font/woff2" crossorigin>\n' for p in ('gabarito-800.woff2', 'figtree-400.woff2'))
page = page.replace('<link rel="canonical"', avance + '<link rel="canonical"', 1)
page = page.replace('</head>', '<style>' + css + '</style>\n' + f'<script src="{v("app.js")}" defer fetchpriority="high" onerror="amoRate()"></script>\n<script src="{v("installer.js")}" defer></script>\n</head>', 1)
page = page.replace('<body>', '<body><div id="amorce" role="status"><b>Au trait</b><i></i><p><noscript>Au trait a besoin de JavaScript pour marcher.</noscript></p></div>', 1)
page = page.replace('<script src="installer.js"></script>\n', '')
page = re.sub(r'\n\s*\n+', '\n', page)
assert page.count('<script') == 3 and page.count('<style') == 1
open(R + 'index.html', 'w').write(page)
manifeste = {
    'id': './', 'name': 'Au trait', 'short_name': 'Au trait', 'lang': 'fr', 'dir': 'ltr',
    'description': 'Apprends les échecs coup par coup.',
    'start_url': './', 'scope': './', 'display': 'standalone', 'orientation': 'any',
    'background_color': '#111217', 'theme_color': '#111217', 'categories': ['games', 'education'],
    'icons': [
        {'src': 'logo/icone-192.png', 'sizes': '192x192', 'type': 'image/png', 'purpose': 'any'},
        {'src': 'logo/icone-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any'},
        {'src': 'logo/icone-android.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}],
    'shortcuts': [
        {'name': 'Problèmes', 'url': './#problemes'},
        {'name': 'Jouer', 'url': './#jouer'}],
    'screenshots': [
        {'src': 'logo/ecran-1.png', 'sizes': '780x1560', 'type': 'image/png', 'form_factor': 'narrow', 'label': "L'accueil"},
        {'src': 'logo/ecran-2.png', 'sizes': '780x1560', 'type': 'image/png', 'form_factor': 'narrow', 'label': 'Une leçon'}],
}
ecrire = lambda f, m: json.dump(m, open(R + f, 'w'), ensure_ascii=False, indent=2)
ecrire('manifest.webmanifest', manifeste)
# une fiche d'installation par icone choisie dans l'appli, sinon identique
for n in ('pion', 'fou', 'cavalier', 'tour', 'dame', 'roi'):
    I = [{**x, 'src': f'logo/icones/{n}-{s}.png'} for x, s in zip(manifeste['icons'], ('192', '512', 'android'))]
    assert all(os.path.exists(R + x['src']) for x in I), 'lancer python3 outils/icones.py'
    ecrire(f'manifest-{n}.webmanifest', {**manifeste, 'icons': I})
base = ['app.js', 'installer.js', 'manifest.webmanifest', 'problemes.json', 'problemes-2.json', 'sons.json', 'logo/icone.svg', 'logo/icone-180.png', 'logo/icone-192.png', 'logo/icone-512.png'] + ['polices/' + f for f in sorted(os.listdir(R + 'polices'))]
lourd = sorted(f for f in os.listdir(R) if f.startswith('tb-')) + ['stockfish.asm.js', 'stockfish-licence.txt'] + sorted('soleil/' + f for f in os.listdir(os.path.join(R, 'soleil')))
h = lambda L: {f: emp(open(R + f, 'rb').read()) for f in L}
sw = open('site/sw.js').read()
for x, y in (('@@BASE@@', json.dumps({'./': emp(open(R + 'index.html', 'rb').read()), **h(base)})), ('@@LOURD@@', json.dumps(h(lourd)))): sw = sw.replace(x, y)
open(R + 'sw.js', 'w').write(sw)
z = lambda f: len(gzip.compress(open(R + f, 'rb').read(), 9)) // 1024
# le LISEZ-MOI reprend les vrais nombres
N = json.load(open('studio/nombres.json')); L = open(R + 'README.md').read()
for a, k in ((r'(?<=\*\*Problèmes\*\* : )[\d ]+(?= positions)', 'problemes'), (r'(?<=\*\*Ouvertures\*\* : )\d+(?= variantes)', 'variantes'), (r'(?<=\*\*Jouer\*\* : )\d+(?= adversaires)', 'adversaires')):
    L, n = re.subn(a, f'{N[k]:,}'.replace(',', ' '), L); assert n == 1, k
open(R + 'README.md', 'w').write(L)
print('site pret : page', z('index.html'), 'Ko, code', z('app.js'), 'Ko')
