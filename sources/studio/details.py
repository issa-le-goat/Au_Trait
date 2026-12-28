"""Pendant une partie, la force du bot se lit toujours ; la liste des adversaires suit leur Elo ; la fiche de Kavi dit vrai."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("function playB(){","""/* l'Elo estime d'un niveau, lu dans LNM */
const lnE=l=>+(/(\\d{3,4})/.exec(LNM[l])||[0,0])[1],lnV=l=>lnE(l)?'vers '+lnE(l):LNM[l];
function playB(){""")
r("shell(esc(b.n),G.sf?'Sans filet':LNM[b.l],'jouer')","shell(esc(b.n),G.sf?`Sans filet, ${lnV(b.l)}`:lnV(b.l)[0].toUpperCase()+lnV(b.l).slice(1),'jouer')")
# l'affichage seulement : les identifiants et les niveaux ne bougent pas
r("bots().filter(b=>ff(b)&&!OD(b)).map(b=>`<button data-bot","bots().filter(b=>ff(b)&&!OD(b)).sort((a,b)=>lnE(a.l)-lnE(b.l)).map(b=>`<button data-bot")
r("Ton coach. Contre lui aussi, chaque coup est expliqué.","Ton coach. Il te signale tes erreurs, avec le meilleur coup.")
open('studio/app.html','w').write(h)
