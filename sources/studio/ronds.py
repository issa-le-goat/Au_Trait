"""Les coins en squircle deforment les vrais ronds (un cercle devient presque un carre) : tout ce qui est rond a 50 % le reste."""
import re
h=open('studio/app.html').read();i=h.rindex('</style>\n<svg width')
c,n=re.subn(r'border-radius:50%(?!;corner-shape| )','border-radius:50%;corner-shape:round',h[:i]);print('ronds :',n);assert n>10
open('studio/app.html','w').write(c+h[i:])
