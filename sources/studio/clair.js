/* ==== mode clair : les memes couleurs, posees sur un fond de jour ==== */
const nuit=d=>({...d,zx:'#ffffff',zxr:'255 255 255',zq:d.zg}),
jour=(d,a,c)=>{const W='#ffffff',K='#000000',q=d.zg,g=mx(mx(c,a,.25),W,.9),s=mx(mx(c,a,.5),W,.8),k=till(c,K,x=>con(x,g)>=3&&con(x,s)>=2.6),l=till(k,K,x=>con(x,s)>=4.5),b=W;
 return{...d,zg:g,z1:s,z2:mx(g,s,.6),z3:mx(s,q,.05),z5:mx(s,q,.14),zk:b,zk2:mx(b,q,.16),zk3:mx(b,q,.07),zk4:mx(b,q,.18),za:k,zh:mx(k,K,.12),zi:con(k,W)>=4.4?W:mx(k,'#08080a',.92),zl:l,zd:till(k,K,x=>con(x,mx(b,q,.07))>=4.5),zb1:mx(k,W,.42),zb2:mx(k,g,.62),zb3:mx(k,g,.86),zs:till(mx(q,g,.32),q,x=>con(x,s)>=4.6),zt:till(mx(q,W,.3),q,x=>con(x,mx(b,q,.07))>=5),zx:q,zxr:hx(q).join(' '),zq:q}},
teinte=t=>{const o=thOf(t),d=derive(...o);return P.cl?jour(d,o[0],o[2]):nuit(d)};
