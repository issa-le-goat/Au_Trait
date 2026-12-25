/* ==== des couleurs qui ont un sens : l'accent dit ou appuyer, la reussite a sa propre couleur ==== */
/* distance entre deux couleurs sans tenir compte de l'axe rouge-vert, pour que les daltoniens les distinguent aussi */
const cuL=c=>{const[r,g,b]=hx(c).map(x=>(x/=255)<=.04045?x/12.92:((x+.055)/1.055)**2.4),l=Math.cbrt(.41222*r+.53633*g+.05145*b),m=Math.cbrt(.2119*r+.6807*g+.1074*b),s=Math.cbrt(.0883*r+.28172*g+.62998*b);return[.21045*l+.79362*m-.00407*s,.0259*l+.78277*m-.80868*s]},
 cuW=(c,s)=>{const A=cuL(c),d=x=>{const X=cuL(x);return Math.hypot(A[0]-X[0],A[1]-X[1])};return till(['#ffc933','#7fe3a0','#9cf5bb','#ffe9c0'].find(x=>d(x)>=.13)||'#fff1d6','#ffffff',x=>con(x,s)>=4.5)};
