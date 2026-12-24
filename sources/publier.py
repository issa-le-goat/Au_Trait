"""Transforme la page construite en site autonome, a la racine du depot."""
h = open('studio/maquette/index.html').read()
i = h.index('</style>\n<svg width') + len('</style>')
tete = '''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="description" content="Apprends les échecs coup par coup : ouvertures expliquées, problèmes, leçons et adversaires de tous niveaux. Gratuit.">
<meta name="theme-color" content="#111217">
<meta property="og:title" content="Au trait">
<meta property="og:description" content="Apprends les échecs coup par coup. Gratuit.">
<meta property="og:type" content="website">
<link rel="icon" href="logo/icone.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="logo/icone-180.png">
<style>*,*::before,*::after{box-sizing:border-box}body{margin:0;font:14px/1.5 system-ui,sans-serif}img{max-width:100%}[hidden]{display:none!important}</style>
'''
open('../index.html', 'w').write(tete + h[:i] + '\n</head>\n<body>' + h[i:] + '\n</body>\n</html>\n')
print('index.html pret')
