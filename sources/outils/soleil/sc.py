import sys,math
from pc import *
import pc,kn
W=[('B',2,4),('N',5,5),('P',0,6),('P',5,6),('P',6,6),('P',7,6),('R',3,7),('K',6,7)];Bk=[('K',6,0),('P',0,1),('P',5,1),('P',6,1),('P',7,1),('N',2,3),('R',1,6)]
C={}
def P_(k,m,x,y,rz=0,s=1):
    if k in C:o=C[k].copy();o.data=C[k].data.copy();bpy.context.collection.objects.link(o)
    else:o=pc.piece(k);C[k]=o
    poser(o,m);o.location=(x,y,0);o.rotation_euler=(0,0,rz);o.scale=(s,s,s);return o
def sol(m,s=80,z=0):bpy.ops.mesh.primitive_plane_add(size=s,location=(0,0,z));poser(bpy.context.object,m)
def plateau(mc,mf,el,z=0,ox=0,oy=0,gap=0):
    q=1/math.sin(el)
    for y in range(8):
        for x in range(8):
            bpy.ops.mesh.primitive_plane_add(size=1-gap,location=(x-3.5+ox,(3.5-y)*q+oy,z));o=bpy.context.object;o.scale=(1,q,1);poser(o,mf if (x+y)%2 else mc)
def places(w,b,el,s=1.0,oy=0,rn=0):
    q=1/math.sin(el)
    for L,m,sg in((W,w,1),(Bk,b,-1)):
        for k,x,y in L:P_(k,m,x-3.5,(3.5-y)*q+oy-.2,rn if k=='N' else 0,s)
def camb(el,cy,h):
    d=30;return cam((0,cy-d*math.cos(el),d*math.sin(el)),(0,cy,0),50,ortho=h)
def soleil(az,el,e,a,rgb=(1,1,1)):
    l=bpy.data.lights.new('s','SUN');l.energy=e;l.angle=math.radians(a);l.color=rgb;o=bpy.data.objects.new('s',l);bpy.context.collection.objects.link(o)
    v=V((math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el)));o.rotation_euler=v.to_track_quat('Z','Y').to_euler()
q=sys.argv[1];Q=float(sys.argv[2]) if len(sys.argv)>2 else 1;s=neuf();R=lambda w,h:(int(w*Q),int(h*Q));SP=int(96*Q)+16;el=math.radians(58);expo=lambda e,l='AgX - Medium High Contrast':(setattr(s.view_settings,'exposure',e),setattr(s.view_settings,'look',l))
if q=='studio':
    expo(.75);fond((.88,.82,.80),.6);iv=mat('i',(.90,.87,.82),.36,.3,sss=.2);no=mat('n',(.042,.003,.008),.22,.7);so=mat('s',(.66,.585,.565),.8)
    sol(so);P_('P',iv,-.62,-1.3);P_('K',no,.75,1.2);P_('Q',no,-.45,2.3);P_('N',no,1.9,2.6,.5);P_('B',no,-1.7,3.2);P_('R',no,.7,4)
    lampe((-5,-1.5,4.5),(0,0,.6),620,1.6);lampe((5,3,4),(0,1,.8),160,4)
    cam((-.1,-9.6,1.75),(-.02,0,1.02),78,fst=1.1,foc=8.3);rend('studio.png',*R(780,1140),SP)
if q=='nuit':
    expo(.5);fond((.02,.03,.03),.25);iv=mat('i',(.86,.79,.68),.3,.5,sss=.25);no=mat('n',(.008,.01,.01),.16,.8);so=mat('s',(.012,.04,.032),.12,.6,marbre=((.25,.36,.31),.05,1.1))
    sol(so);P_('Q',iv,.55,-.4);P_('N',no,-.95,.5,-.25);P_('B',no,-2.0,1.6);P_('K',no,2.1,2.0)
    lampe((-4.5,-1,3.2),(.3,-.2,1),420,.9,(1,.93,.84));lampe((3.5,4,3.5),(0,0,1),260,1.2,(.75,.9,1));lampe((0,-6,5),(0,0,.8),25,3)
    cam((.1,-8.4,.95),(.1,0,.98),92,fst=1.6,foc=8.0);rend('nuit.png',*R(780,620),SP)
if q=='nuitb':
    expo(.45);fond((.5,.55,.55),.4);iv=mat('i',(.86,.79,.68),.3,.5,sss=.2);no=mat('n',(.006,.008,.008),.2,.6);mc=mat('c',(.27,.36,.31),.22,.4,marbre=((.42,.51,.45),.05,.5));mf=mat('f',(.012,.05,.038),.18,.5,marbre=((.07,.15,.12),.035,.6))
    plateau(mc,mf,el);z=mat('z',(0,0,0),1);next(x for x in z.node_tree.nodes if x.type=='BSDF_PRINCIPLED').inputs['Specular IOR Level'].default_value=0;sol(z,z=-.01);places(iv,no,el,rn=0);soleil(math.radians(150),math.radians(48),2.2,9,(1,.95,.88));lampe((0,-14,16),(0,0,0),900,10);camb(el,.45/math.sin(el),8*434/390);rend('nuitb.png',*R(780,868),SP)
if q=='soleil':
    expo(.7);fond((.62,.74,.95),.45);iv=mat('i',(.93,.92,.90),.5,.1,sss=.1);no=mat('n',(.016,.03,.085),.32,.35);mc=mat('c',(.40,.51,.68),.8);mf=mat('f',(.075,.15,.34),.8)
    pl=mat('p',(.86,.86,.86),.9);sol(pl,120,z=-.004);H=8*844/390;y0=(422-(64+195))/390*8/math.sin(el)
    plateau(mc,mf,el,oy=y0);places(iv,no,el,oy=y0)
    soleil(math.radians(128),math.radians(27),4.6,.9,(1,.93,.82));camb(el,0,H);rend('soleil.png',*R(780,1688),SP)
