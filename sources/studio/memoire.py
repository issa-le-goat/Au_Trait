"""Ouvertures : suivre les fleches donne peu d'XP. L'essentiel vient quand la ligne est jouee de memoire, puis reussie apres une semaine. P.om {variante: jour ou elle a ete sue (ms), 0 quand la semaine est passee}"""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("P.o[key]=Math.max(was,good?2:1);const x=gain(good?(was<2?50:10):was||lu?5:20,'v',1),","P.o[key]=Math.max(was,good?2:1);const om=P.om=P.om||{},sem=good&&was==2&&om[key]>0&&Date.now()-om[key]>=7*DAY;if(good&&om[key]===undefined)om[key]=Date.now();if(sem)om[key]=0;const x=gain(sem?60:good?(was<2?40:5):was||lu?2:5,'v',1),")
r("t:{sans_faute:'Bien joué !',","t:{sans_faute:sem?'Elle est à toi.':'Bien joué !',")
r("sans_faute:`${N} coup${s} retrouvé${s}, sans indice.`","sans_faute:sem?`toujours sue après une semaine. C'est là que ça compte.`:was<2?`${N} coup${s} retrouvé${s}, sans indice. Rejoue-la dans une semaine : elle rapportera 60 XP.`:`${N} coup${s} retrouvé${s}, sans indice.`")
r("`${N} coup${s} joué${s} avec les flèches.`","`${N} coup${s} joué${s} avec les flèches.${was<2?' De mémoire, elle rapporte 40 XP.':''}`")
r("Une variante par cœur rapporte 50 XP, un problème","Une variante jouée de mémoire rapporte 40 XP, puis 60 si tu la sais encore après une semaine. Avec les flèches, 5. Un problème rapporte")
r("un('epz',x=>","un('om',x=>ob(x)&&Object.keys(x).every(k=>/^[\\w-]{1,40}$/.test(k)&&x[k]>=0&&x[k]<1e14));un('epz',x=>")
open('studio/app.html','w').write(h)
