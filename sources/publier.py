"""Transforme la page construite en site installable, a la racine du depot."""
import hashlib, json, os, re, shutil
R = '../'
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
open(R + 'index.html', 'w').write(page)
open(R + 'installer.js', 'w').write(open('site/installer.js').read())
json.dump({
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
}, open(R + 'manifest.webmanifest', 'w'), ensure_ascii=False, indent=2)
base = ['./', 'installer.js', 'manifest.webmanifest', 'problemes.json', 'problemes-2.json', 'sons.json', 'logo/icone.svg', 'logo/icone-180.png', 'logo/icone-192.png', 'logo/icone-512.png'] + ['polices/' + f for f in sorted(os.listdir(R + 'polices'))]
lourd = sorted(f for f in os.listdir(R) if f.startswith('tb-')) + ['stockfish.asm.js', 'stockfish-licence.txt'] + sorted('soleil/' + f for f in os.listdir(os.path.join(R, 'soleil')))
e = hashlib.sha256()
for f in ['index.html'] + base[1:] + lourd: e.update(open(R + f, 'rb').read())
sw = open('site/sw.js').read()
for x, y in (('@@V@@', 'au-trait-' + e.hexdigest()[:10]), ('@@BASE@@', json.dumps(base)), ('@@LOURD@@', json.dumps(lourd))): sw = sw.replace(x, y)
open(R + 'sw.js', 'w').write(sw)
print('site pret')
