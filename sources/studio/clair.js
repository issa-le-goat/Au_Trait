/* ==== trois couleurs, --c60 --c30 --c10, tout le reste en est un melange ====
   nom : [couleur, avec quoi, combien de %]. Cette table fabrique le CSS (clair.py) et sert de calcul de secours.
   sombre : 60 fond sombre, 30 cartes claires. clair : 60 blanc, 30 cartes sombres. La table est la meme. */
const MEL={zg:['c60'],zk:['c30'],za:['c10'],zq:['c60'],
z1:['c60','zx',8.5],z2:['c60','z1',53],z3:['z1','zx',3.4],z5:['z1','zx',12.6],
zk2:['c30','c60',14],zk3:['c30','c60',8],zk4:['c30','c60',20],
zs:['c30','c60',20],zt:['c60','c30',24],
zh:['c10','zx',16],zl:['c10','zx',28],zd:['c10','zq',20],
zb1:['c10','c60',0],zb2:['zb1','c60',55],zb3:['zb1','c60',84]},
MELS={zb1:['c10','#ffffff',14],zm:['c30','#ffffff',45],zn:['zn0','zb1',32],zn0:['c30','c60',40]},
MELC={zb1:['c10','#ffffff',38],zm:['c60','c30',2],zn:['zn0','c10',32],zn0:['c60','c30',44]};
/*FIN*/
const JOUR=@@J;
const CMIX=!!(window.CSS&&CSS.supports&&CSS.supports('color','color-mix(in srgb,red,blue 20%)')),
melange=(v,cl)=>{const T={...MEL,...(cl?MELC:MELS)},g=n=>n[0]=='#'?n:v[n]||(v[n]=T[n][1]?mx(g(T[n][0]),g(T[n][1]),T[n][2]/100):g(T[n][0]));for(const n in T)g(n);return v},
/* corrections : seulement ce qui serait illisible avec le melange normal */
palette=(t,cl)=>{const W='#ffffff',K='#000000',nom=okT(t)?0:JOUR[t]?t:THS[0][0],J=cl&&nom?JOUR[nom]:0,base=nom==THS[0][0],[a0,b0,c0,g0,s0]=thOf(t),a=till(a0,K,x=>con(x,W)>=6.2),b=till(b0,W,x=>con(x,a)>=8||x==W),c=cl?till(c0,K,x=>con(x,W)>=3):till(c0,W,x=>con(x,a)>=3),
 R=J?{c60:J[0],c30:J[1],c10:J[2]}:cl?{c60:W,c30:a,c10:c}:{c60:a,c30:b,c10:c},X=cl?R.c30:W;if(!cl&&s0)R.z1=s0;const lu=J?J[3]:g0;if(lu)R.zb1=mx(lu,W,cl?.38:0);
 const d=melange({zx:X,...R},cl),fx=(n,vers,ok)=>{if(!ok(d[n])){const x=till(d[n],vers,ok);R[n]=d[n]=x}};
 fx('zl',cl?K:W,x=>con(x,d.z1)>=4.5);fx('zd',cl?W:K,x=>con(x,d.zk3)>=4.5&&con(x,d.zk)>=4.5);fx('zs',X,x=>con(x,d.z1)>=4.5);fx('zt',d.zq,x=>con(x,d.zk3)>=4.5);
 d.zi=con(d.za,W)>=4.4?W:mx(d.za,'#08080a',.92);if(d.zi!=W)R.zi=d.zi;d.zw=J&&J[4]||cuW(d.za,cl?K:s0||mx(a,W,.085));if(d.zw!='#ffc933')R.zw=d.zw;d.zwi=con(d.zw,'#13234a')>=4.5?'#13234a':K;if(d.zwi==K)R.zwi=K;return{d,R,base}},
derive=(...o)=>palette(o,0).d,teinte=t=>{const{d,R}=palette(t,P.cl);return CMIX?R:d},
/* la palette de depart est deja dans le CSS : rien a redire, on peut donc l'essayer en direct */
teinteR=t=>{const D=teinte(t);if(CMIX&&palette(t,P.cl).base)delete D.c60,delete D.c30,delete D.c10;return D};
