import os,shutil
h=open('studio/app.html').read();d=open('data.js').read().split("if(typeof module")[0]+open('data2.js').read()+open('lessons.js').read().split('if(typeof module')[0]+'const DEMO='+open('demo.json').read()+';'
os.makedirs('studio/maquette',exist_ok=True)
for f in (os.listdir('out') if os.path.isdir('out') else []):
    if f not in('index.html','w.html'):shutil.copy('out/'+f,'studio/maquette/'+f)
h=h.replace('@@PIECES@@',open('studio/pieces.txt').read()).replace('@@CHESS@@',open('node_modules/chess.js/chess.js').read()).replace('@@DATA@@',d)
open('studio/maquette/index.html','w').write(h)
