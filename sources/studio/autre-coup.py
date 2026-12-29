"""« Et s'il joue autre chose ? » dans les ouvertures : je joue un coup pour l'adversaire, Stockfish dit s'il est bon et quoi repondre."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function playO(o,vi,mode,nc=0){",open('studio/autre-coup.js').read()+"function playO(o,vi,mode,nc=0){")
r(" const cp=i=>`${(i>>1)+1}."," /* k : le coup de l'autre qu'on remplace */\n const siAutre=k=>{if(k<0||k>=L.length||mine(k))return;$('#panel').insertAdjacentHTML('beforeend','<button class=\"act sec2 acb\" id=\"aco\">Et s\\'il joue autre chose ?</button>');$('#aco').onclick=()=>autreCoup({o,vi,me,pre:L.slice(0,k).map(x=>x[0]),prevu:L[k][0],mien:L[k+1]&&L[k+1][0],fin:()=>{busy=false;draw()}})};\n const cp=i=>`${(i>>1)+1}.")
# pendant la lecon avec fleches, et quand on revoit une variante. Pas de memoire : la reponse y serait donnee
r("  $('#panel').scrollTop=0;\n  ctl([['Reculer',()=>{T++;ply=Math.max(0,ply-(mine(ply)?2:1))","  if(turn&&mode=='learn')siAutre(ply-1);$('#panel').scrollTop=0;\n  ctl([['Reculer',()=>{T++;ply=Math.max(0,ply-(mine(ply)?2:1))")
r("$('#panel').innerHTML=fin?say(n-1):say(n);$('#panel').scrollTop=0;","$('#panel').innerHTML=fin?say(n-1):say(n);siAutre(n&&mine(n-1)?n-2:n-1);$('#panel').scrollTop=0;")
i=h.rindex('</style>\n<svg width');h=h[:i]+""".acb{min-height:44px;width:100%;margin:10px 0 2px;font-size:16px}@media(max-height:700px){#play.qz #panel .s10t{font-size:18px;margin:4px 0}#play.qz #panel .acb{margin-top:6px}}#panel .acbon b,#panel .acmoyen b,#panel .acmauvais b{font-weight:800}
"""+h[i:]
open('studio/app.html','w').write(h)
