h=open('studio/app.html').read()
def r(a,b):
    global h
    assert h.count(a)==1,a;h=h.replace(a,b)
r('<div id="kc">${coachCard()}','''<div class="tst"><label for="tsr">Test : niveau <output id="tso">${lvOf(P.xp)}</output></label><button id="tsb" type="button">Mon vrai niveau</button><input type="range" id="tsr" min="1" max="${SETS.length}" step=".1" value="${lvOf(P.xp)}"></div><div id="kc">${coachCard()}''')
r("const cvHome=()=>","""/* curseur de test : change seulement l'affichage de l'accueil, rien n'est enregistre */
{let k0=null;const put=(x,r)=>{const l=lvOf(x),t=$('.home .lvb');if(!t)return;const s=cvS(x),a=r||k0===null||s.k<=k0?-1:k0;k0=s.k;$('.cvb').innerHTML=cav(x,a);t.firstChild.data='Niveau '+l;t.querySelector('i').style.transform=`scaleX(${l<SETS.length?(x-need(l))/(need(l+1)-need(l)):1})`;$('.home p').textContent=cvT(x);$('#tso').textContent=l};
document.addEventListener('input',e=>{if(e.target.id!='tsr')return;const v=+e.target.value,l=Math.floor(v+1e-6);put(l>=SETS.length?need(SETS.length):need(l)+(v-l)*(need(l+1)-need(l)))});
document.addEventListener('click',e=>{if(e.target.id=='tsb'){$('#tsr').value=lvOf(P.xp);put(P.xp,1)}})}
const cvHome=()=>""")
i=h.index("</style>\n<svg width")
h=h[:i]+"""#list .home h1+p{min-height:5.8em}.tst{display:grid;grid-template-columns:1fr auto;align-items:center;margin-top:16px;padding:8px 16px 4px;border:1.5px dashed rgb(125 176 255/.6);border-radius:18px;touch-action:pan-y}.tst label{font-weight:700}.tst button{min-height:44px;color:#9fc2ff;font-size:14px;text-decoration:underline}.tst input{grid-column:1/-1;width:100%;height:44px;margin:0;accent-color:#1f6bff}
"""+h[i:]
open('studio/app.html','w').write(h)
