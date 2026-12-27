/* Allege le code du site sans rien changer a ce qu'il fait. Lit {js,css:[...]} sur l'entree, rend la meme forme. */
const es = require('esbuild');
let t = ''; process.stdin.on('data', d => t += d).on('end', () => {
  const o = JSON.parse(t), b = { charset: 'utf8', legalComments: 'none' };
  const js = es.transformSync(o.js, { ...b, minify: true, target: 'es2020' }).code;
  const css = o.css.map(c => es.transformSync(c, { ...b, loader: 'css', minifyWhitespace: true }).code.trim());
  process.stdout.write(JSON.stringify({ js, css }));
});
