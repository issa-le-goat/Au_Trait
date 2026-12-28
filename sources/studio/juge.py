"""Coach : Stockfish juge chaque coup, et toute imprecision est dite en une phrase, meme en « Courtes ». Le reglage se change pendant la partie."""
h=open('studio/app.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:90],h.count(a));h=h.replace(a,b)
r("async function askSF(o){const e=await sfLoad();return new Promise(","function askSF(o){return sfTour(async()=>{const e=await sfLoad();return new Promise(")
r("e.post('position fen '+o.fen);e.post('go movetime '+o.t)})}","e.post('position fen '+o.fen);e.post('go movetime '+o.t)})})}")
r("async function sfNote(f,t,sauf){const e=await sfLoad(),g=new Chess(f);return new Promise(",open('studio/juge.js').read()+"function sfNote(f,t,sauf){return sfTour(async()=>{const e=await sfLoad(),g=new Chess(f);return new Promise(")
r("filter(m=>m.san!=sauf).map(m=>m.from+m.to+(m.promotion||'')).join(' '):''))})}","filter(m=>m.san!=sauf).map(m=>m.from+m.to+(m.promotion||'')).join(' '):''))})})}")
r("e.post('setoption name Skill Level value 20');e.post('position fen '+f);e.post('go movetime '+t+(sauf","e.post('setoption name Skill Level value 20');e.post('setoption name Contempt value 0');e.post('position fen '+f);e.post('go movetime '+t+(sauf")
i=h.index("function playB(){");j=h.index("/* ---- effet ressort en bout de page",i);b=h[i:j]
def q(a,c,n=1):
    global b
    assert b.count(a)==n,(a[:90],b.count(a));b=b.replace(a,c)
q("his0='',bad=false,g=","his0='',bad=false,warn=false,cn='',g=")
q("ht=null;his='';bad=false;let w0","ht=null;his='';bad=warn=false;cn='';let w0")
q("his='';bad=false;ht=null;save();draw();look()}","his='';bad=warn=false;ht=null;save();draw();look()}")
q("his='';bad=false;ht=null;save();if(g.turn()","his='';bad=warn=false;ht=null;save();if(g.turn()")
q("function look(){const f=g.fen(),t=T;cur=null;","function look(){const f=g.fen(),t=T;cur=null;coPrep(f);")
q("r=cur||await look();","sp=await Promise.race([coPrep(f),new Promise(y=>setTimeout(y,2500))]),r=sp||cur||await look();")
q("let ck=null,c0=cu0;if(!c0){","let ck=null,c0=cu0;const sj=await coJuge(f0,ls);if(t!=T)return;if(sj){c0=sj.c0;ck=sj.ck}else if(!c0){")
q("if(c0){ck=await ask({fen:f,t:220,h:hs()});if(t!=T)return;","if(c0){if(!ck)ck=await ask({fen:f,t:220,h:hs()});if(t!=T)return;")
q("const loss=c0.s+ck.s,","const loss=coPerte(c0.s,-ck.s),")
q("don=!me0&&!bn&&suSac(f0,ls)?","don=!sj&&!me0&&!bn&&suSac(f0,ls)?")
q("QL(Math.abs(c0.s)>2500?(ck.s>-1500?400:0):pr)","QL(me0?0:pr)")
q("bad=q[1]=='q3'||q[1]=='q4';","bad=q[1]=='q3'||q[1]=='q4';warn=bad||q[1]=='q2'&&!bn;")
q("const s2=await ask({fen:f0,t:220,sauf:c0.m});","const s2=sj?await sfNote(f0,350,ls.san).catch(()=>({s:c0.s})):await ask({fen:f0,t:220,sauf:c0.m});")
q("x=` ${bad?'':'Encore mieux : '}<b>","x=` ${bad?'':warn?'Mieux : ':'Encore mieux : '}<b>")
q("${bad?' était plus fort : ':' '}","${bad?' était plus fort : ':'.'}")
q("Maintenant, ${fr(z.san)} fait mal.`","L'autre peut répondre ${fr(z.san)}.`")
q("let br=0;","if(warn){const y=new Chess(f0).move({...c0.m,promotion:c0.m.promotion||'q'});cn=`<p class=\"say\"><b>${fr(ls.san)}</b>${tag(...q)} ${pe?perduTxt(pe):txS(w0,14)} Mieux : <b>${fr(y.san)}</b>.</p>`}let br=0;")
q("txC()?(k=>k&&txNb(k)>20?txCoupe(k)+txPq(k):k)(bad?note:","txC()?warn&&cn?cn+txPq(note):(k=>k&&txNb(k)>20?txCoupe(k)+txPq(k):k)(bad?note:")
q("h=bad?hk+hb:hb+hk;","h=bad||warn?hk+hb:hb+hk;")
q(":'Matériel égal.'}</p>`}",":'Matériel égal.'}</p>${OD(b)?'':`<button class=\"txj\" id=\"txj\" aria-label=\"Explications : ${txC()?'courtes. Passer en complètes':'complètes. Passer en courtes'}\">Explications : <b>${txC()?'courtes':'complètes'}</b></button>`}`}")
q("if($('#ods'))","if($('#txj'))$('#txj').onclick=()=>{P.txt=txC()?'l':'c';save();draw();$('#txj')?.focus({preventScroll:true})};if($('#ods'))")
h=h[:i]+b+h[j:]
r("'Choisis ton adversaire. Kavi t\\'explique chaque coup.'","`Choisis ton adversaire. ${txC()?'Kavi te signale tes erreurs, avec le meilleur coup.':'Kavi t\\'explique chaque coup.'}`")
r("Courtes : une phrase, et le reste derrière « Pourquoi ? ».","Courtes : une phrase quand ton coup est à revoir, et le reste derrière « Pourquoi ? ». Complètes : chaque coup est commenté.")
i=h.rindex('</style>\n<svg width');h=h[:i]+""".txj{display:block;min-height:44px;padding:0;margin:0;background:none;border:0;font-size:14px;color:var(--soft);text-align:left}.txj b{color:var(--ink);text-decoration:underline}
"""+h[i:]
open('studio/app.html','w').write(h)
