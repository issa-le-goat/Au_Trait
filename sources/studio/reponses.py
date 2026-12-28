"""Lecon d'ouverture : la raison du coup adverse s'affiche juste apres lui, avec celle de mon coup. Le texte se raccourcit pour tenir au-dessus des boutons."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("h=C&&!tout&&a+1<ply?txRel(l,g,turn?new Chess(g.fen()).move(L[ply][0]):null)||a<0?say(a+1):say(a):say(a)+(a+1<ply?say(a+1):'')}","h=a+1<ply?deux(C&&!tout?0:9,a):say(a)}")
r("function draw(){if(rv)return relu();if(!nc){if(ply>0","""/* mon coup et la reponse, de plus en plus court : complet, une phrase chacun, puis mon coup seul en rappel */
 const court=(i,n)=>i<0?'':`<p class="say ${mine(i)?'':'o'}"><b>${(i>>1)+1}.${i%2?'..':''} ${fr(L[i][0])}</b> ${n?txS(L[i][1],n):''}</p>`,
 deux=(k,a)=>k==9?say(a)+say(a+1):k==0?court(a,20)+court(a+1,20):k==1?court(a,12)+court(a+1,14):k==2?court(a,0).replace('</p>','')+court(a+1,12).replace(/<p class="say[^>]*>/,' ').replace('</p>','')+'</p>':'';
 function draw(){if(rv)return relu();if(!nc){if(ply>0""")
r("  $('#panel').innerHTML=h;\n  ctl([['Reculer',()=>{T++;ply=Math.max(0,ply-(mine(ply)?2:1))","""  $('#panel').innerHTML=h;const da=mine(ply-1)?ply-1:ply-2;
  if(turn&&!msg&&da+1<ply&&ply){const z=$('#panel'),suite=h.slice(deux(txC()&&!tout?0:9,da).length);for(let k=txC()&&!tout?1:0;k<3&&z.scrollHeight>z.clientHeight+2;k++)z.innerHTML=deux(k,da)+suite}
  $('#panel').scrollTop=0;
  ctl([['Reculer',()=>{T++;ply=Math.max(0,ply-(mine(ply)?2:1))""")
open('studio/app.html','w').write(h)
