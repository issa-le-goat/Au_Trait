"""« Voir la solution » : pas d'XP, pas compte comme reussi, et le probleme revient dans les revisions. Partout pareil.
P.pvu {cle : 1} : solution vue, probleme pas encore retrouve seul. Le retrouver ensuite ne remonte pas le niveau et rapporte comme un probleme deja fait."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
# aucun gain pendant qu'une solution regardee se termine
r("function gain(n,k,q){","function gain(n,k,q){if(A.vs)return q?{n:0,bonus:0}:undefined;")
r("function pbJeu(p,o){const L=p.mv,","/* la solution a ete regardee */\nconst pbVu=k=>{if(k){(P.pvu=P.pvu||{})[k]=1;save()}};\nfunction pbJeu(p,o){let vu=0;const L=p.mv,")
r("B.bits(last.to,14)}snd('ouv',.05,1);buzz(20);o.fin({ok:!miss&&!ind,miss,ind,last})}","if(!vu)B.bits(last.to,14)}if(!vu){snd('ouv',.05,1);buzz(20)}A.vs=vu;try{o.fin({ok:!miss&&!ind,miss,ind,last,vu})}finally{A.vs=0}}")
r("solution=()=>{rf=0;ind=9;","solution=()=>{rf=0;ind=9;vu=1;pbVu(p.k);")
r("function pbCompte(p,r,mode){const ok=r.ok;journal('probleme_fini',{reussi:true,","function pbCompte(p,r,mode){const ok=r.ok;if(r.vu)pbVu(p.k);journal('probleme_fini',{reussi:!r.vu,")
r("const n=P.p[p.k]?2:Math.round((10+10*LV(p)+(p.c=='marathon'?20:0))*(r.ind?.5:1));P.p[p.k]=1;gain(n,'p');","if(!r.vu){const n=P.p[p.k]||(P.pvu||{})[p.k]?2:Math.round((10+10*LV(p)+(p.c=='marathon'?20:0))*(r.ind?.5:1));P.p[p.k]=1;if(P.pvu)delete P.pvu[p.k];gain(n,'p')}")
r("function rate(p,ok,plafond){if(p.c=='pion'||P.p[p.k])return 0;","function rate(p,ok,plafond){if(p.c=='pion'||P.p[p.k]||ok&&(P.pvu||{})[p.k])return 0;")
# les phrases : pas de bravo
r("dire(rev&&r.ok?`Revanche prise !","dire(r.vu?`C'était la solution.<small>${esc(pbCourt(p))}</small>`:rev&&r.ok?`Revanche prise !");r("${esc(pbCourt(p))||'C\\'est ça !'}`,'ok');if(rev&&r.ok)","${esc(pbCourt(p))||'C\\'est ça !'}`,r.vu?'':'ok');if(rev&&r.ok)")
r("const cran=S.m>=70&&m0<70","const cran=r.vu?'Il reviendra dans tes révisions.':S.m>=70&&m0<70")
r("pbCompte(p,r,'serie10');dire(esc(pbCourt(p))||'C\\'est ça !','ok');","pbCompte(p,r,'serie10');dire(r.vu?`C'était la solution.<small>${esc(pbCourt(p))} Il reviendra dans tes révisions.</small>`:esc(pbCourt(p))||'C\\'est ça !',r.vu?'':'ok');")
r("pbCompte(p,r,'derniere');dire(esc(pbCourt(p))||'C\\'est ça !','ok');","pbCompte(p,r,'derniere');dire(r.vu?`C'était la solution.<small>${esc(pbCourt(p))}</small>`:esc(pbCourt(p))||'C\\'est ça !',r.vu?'':'ok');")
# la page d'un probleme
r("hint=0,help=false,last=null,san=[],txt='',warn='',done=false,miss=0,","hint=0,help=false,vuS=0,last=null,san=[],txt='',warn='',done=false,miss=0,")
r("[['Voir la solution',()=>{T++;help=true;hint=0;const T1=T,","[['Voir la solution',()=>{T++;help=true;hint=0;vuS=1;pbVu(p.k);const T1=T,")
r("<h2 class=\"good\">${p.r?'Résolu !':'Résolu : '+p.t}</h2>${dl}</div>","<h2 class=\"${vuS?'':'good'}\">${vuS?'La solution':p.r?'Résolu !':'Résolu : '+p.t}</h2>${dl}${vuS?'<p class=\"foot\">Il reviendra dans tes révisions.</p>':''}</div>")
r("h=`<h2 class=\"good\">${p.r?'Résolu !':'Résolu : '+p.t}</h2>${dl}${p.soft","h=`<h2 class=\"${vuS?'':'good'}\">${vuS?'La solution':p.r?'Résolu !':'Résolu : '+p.t}</h2>${dl}${vuS?'<p class=\"foot\">Il reviendra dans tes révisions.</p>':''}${p.soft")
r("const jp=ok=>journal('probleme_fini',{reussi:ok,","const jp=ok=>journal('probleme_fini',{reussi:ok&&!vuS,")
r("else if(p.c!='pion')srKo(sk);if(Q)chR(1);gain(P.p[p.k]?2:Math.round((10+10*LV(p)+(p.c=='marathon'?20:0))*(help?.5:1)),'p');P.p[p.k]=1;save()}","else if(p.c!='pion')srKo(sk);if(Q)chR(1);if(!vuS){gain(P.p[p.k]||(P.pvu||{})[p.k]?2:Math.round((10+10*LV(p)+(p.c=='marathon'?20:0))*(help?.5:1)),'p');P.p[p.k]=1;if(P.pvu)delete P.pvu[p.k]}save()}")
r("un('qn',x=>","un('pvu',x=>ob(x)&&Object.values(x).every(v=>v===1));un('qn',x=>")
r("'mna','qm','qn','cch','kv',","'mna','qm','qn','pvu','cch','kv',")
open('studio/app.html','w').write(h)
