import sys,os
exec(open('sc.py').read().split("q=sys.argv[1]")[0])
pc.CX=1.45
TH={'ciel':((.016,.03,.085),'#cdd7e4','#7b9ac9'),'argile':((.05,.004,.010),'#ecd5cb','#cf8573'),'olivier':((.012,.035,.018),'#dfe2c9','#8ea36c'),'sable':((.045,.018,.006),'#f0e0bd','#d7a758'),'lilas':((.032,.012,.07),'#e0d8ea','#a08cc6'),'ardoise':((.010,.011,.013),'#d9dcdf','#8b949d')}
lin=lambda h:tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 for i in(1,3,5))
el=math.radians(60);s=neuf();s.view_settings.exposure=.75;s.view_settings.look='AgX - Medium High Contrast';fond((.72,.80,.92),.36)
soleil(math.radians(128),math.radians(42),4.4,1.2,(1,.94,.85));os.makedirs('sp',exist_ok=True);q=1/math.sin(el)
bpy.ops.mesh.primitive_plane_add(size=40);g=bpy.context.object
def vue(cx,cv,o):
    y=cv/math.sin(el);d=30;return cam((cx,y-d*math.cos(el),d*math.sin(el)),(cx,y,0),50,ortho=o)
O={k:pc.piece(k) for k in 'KQRBNP'}
for o in O.values():o.scale=(.92,)*3;o.location=(0,-.17*q,0);o.hide_render=True
iv=mat('i',(.66,.65,.63),.42,.25,sss=.04)
if sys.argv[1]=='ombre':
    g.is_shadow_catcher=True;poser(g,mat('g',(.8,.8,.8),.9));vue(.7,-.7,2.6)
    for k,o in O.items():o.hide_render=False;o.visible_camera=False;poser(o,iv);rend(f'/home/claude/b3/sp/o{k}.png',234,234,96,True);o.hide_render=True
else:
    g.visible_camera=False;vue(0,.4,1.8)
    for t in sys.argv[1:]:
        c=TH[t];a,b=lin(c[1]),lin(c[2]);poser(g,mat('g'+t,tuple((x+y)/2 for x,y in zip(a,b)),.9));no=mat('n'+t,c[0],.3,.4)
        for m,l in((iv,'w'),(no,'b')):
            for k,o in O.items():o.hide_render=False;poser(o,m);rend(f'/home/claude/b3/sp/{t}-{l}{k}.png',192,288,64,True);o.hide_render=True
