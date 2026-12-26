import bpy,math,mathutils
CX=1
from mathutils import Vector as V
def cr(P,n=10):
    o=[]
    for i in range(len(P)-1):
        a,b,c,d=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,len(P)-1)]
        for k in range(n):
            t=k/n;o.append(tuple(.5*((2*b[j])+(-a[j]+c[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(-a[j]+3*b[j]-3*c[j]+d[j])*t**3) for j in(0,1)))
    return o+[P[-1]]
def arc(r,z,rt,n=10):return [(r+rt*math.cos(a),z+rt*math.sin(a)) for a in [(-.5+i/n)*math.pi for i in range(n+1)]]
def base(R,H):
    k=R
    return [(0,0),(k*.93,0)]+arc(k*.93,.055,.055)+[(k*.9,.112)]+cr([(k*.9,.115),(k*.93,.15),(k*.86,.2),(k*.68,.27),(k*.55,.33)])+arc(k*.55,.352,.022)
def lathe(P,n=128,name='p'):
    vs=[];fs=[]
    for r,z in P:
        for i in range(n):
            a=2*math.pi*i/n;vs.append((max(r,1e-4)*math.cos(a),max(r,1e-4)*math.sin(a),z))
    for j in range(len(P)-1):
        for i in range(n):fs.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    m=bpy.data.meshes.new(name);m.from_pydata(vs,[],fs);m.update();o=bpy.data.objects.new(name,m);bpy.context.collection.objects.link(o)
    for f in m.polygons:f.use_smooth=True
    return o
def col(r,z,w):return arc(r-w,z,w)
def join(L):
    bpy.ops.object.select_all(action='DESELECT')
    for o in L:o.select_set(True)
    bpy.context.view_layer.objects.active=L[0];bpy.ops.object.join();return L[0]
def boite(sx,sy,sz,loc,rot=(0,0,0),bev=.02):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot);o=bpy.context.object;o.scale=(sx,sy,sz);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    m=o.modifiers.new('b','BEVEL');m.width=bev;m.segments=4;bpy.ops.object.modifier_apply(modifier='b');bpy.ops.object.shade_smooth();return o
def coupe(o,c):
    m=o.modifiers.new('x','BOOLEAN');m.operation='DIFFERENCE';m.object=c;m.solver='EXACT';bpy.context.view_layer.objects.active=o;bpy.ops.object.modifier_apply(modifier='x');bpy.data.objects.remove(c)
HEAD=[(97.3,48),(103.2,34),(95,3),(118,16),(129.2,41),(163.4,64),(183.5,100),(188,140),(186,180),(196,228),(74.9,228),(80,188),(111.5,152),(137,142),(142.2,112),(142,97),(134,122),(108,137),(78.5,143),(52.5,157),(37.2,154),(25,145),(25,130),(34.8,119),(58,98),(73.7,75),(84,57)]
def piece(k):
    if k=='P':
        R=.31;P=base(R,1)+cr([(R*.52,.375),(.125,.48),(.1,.62),(.1,.68)])+col(.19,.70,.03)+col(.155,.745,.02)+[(.1,.77)]+[(.185*math.cos(a),.9+.185*math.sin(a)) for a in [(-.72+i/24*1.22)*math.pi/1.22*1.22 for i in range(25)] if True]
        P=[p for p in P];P[-25:]=[(.185*math.cos(a),.9+.185*math.sin(a)) for a in [-.95+i/28*(math.pi/2+.95) for i in range(29)]];return lathe(P)
    if k=='R':
        R=.355;P=base(R,1)+cr([(R*.55,.375),(.18,.5),(.165,.68),(.18,.8)])+col(.25,.82,.03)+cr([(.2,.85),(.24,.9),(.265,.95)])+[(.27,.96),(.275,1.16),(.265,1.175),(.195,1.175),(.185,1.165),(.18,1.05),(0,1.05)]
        o=lathe(P)
        for i in range(3):coupe(o,boite(.085,1,.2,(0,0,1.2),(0,0,i*math.pi/3),.004))
        return o
    if k=='B':
        R=.345;P=base(R,1)+cr([(R*.54,.375),(.14,.52),(.105,.72),(.11,.86)])+col(.215,.885,.03)+col(.17,.93,.02)+[(.11,.95)]+cr([(.115,.96),(.185,1.06),(.18,1.17),(.11,1.3),(.045,1.375)])
        P+=[(.055*math.cos(a),1.42+.055*math.sin(a)) for a in [-.9+i/16*(math.pi/2+.9) for i in range(17)]];o=lathe(P)
        coupe(o,boite(.03,.6,.3,(.115,0,1.235),(0,.62,0),.002));return o
    if k in'QK':
        q=k=='Q';R=.38 if q else .4;h=1.18 if q else 1.24
        P=base(R,1)+cr([(R*.54,.375),(.16,.56),(.12,.86),(.125,h-.1)])+col(.24,h-.075,.032)+col(.2,h-.02,.022)+col(.165,h+.02,.018)
        if q:
            P+=cr([(.125,h+.04),(.14,h+.14),(.2,h+.29),(.245,h+.34)])+[(.24,h+.355),(.205,h+.35)]+cr([(.19,h+.34),(.12,h+.395),(.05,h+.42)])
            P+=[(.055*math.cos(a),h+.465+.055*math.sin(a)) for a in [-.9+i/16*(math.pi/2+.9) for i in range(17)]];o=lathe(P)
            for i in range(8):
                a=i*math.pi/4+.2;bpy.ops.mesh.primitive_uv_sphere_add(radius=.052,segments=32,ring_count=16,location=(.262*math.cos(a),.262*math.sin(a),h+.375));coupe(o,bpy.context.object)
            return o
        P+=cr([(.125,h+.04),(.14,h+.14),(.185,h+.3),(.215,h+.36)])+arc(.2,h+.375,.015)+cr([(.2,h+.39),(.13,h+.44),(.05,h+.465)])+[(.04,h+.48),(0,h+.48)]
        o=lathe(P);return join([o,boite(.075*CX,.07*CX,.24*CX,(0,0,h+.46+.12*CX),bev=.014),boite(.21*CX,.088*CX,.075*CX,(0,0,h+.46+.15*CX),bev=.014)])
    R=.355;P=base(R,1)+[(R*.5,.385),(0,.385)];o=lathe(P)
    # cavalier : profil epaissi, plus fin vers le museau, puis lisse
    s=.0044;pts=[((x-128)*s,(228-y)*s+.36) for x,y in cr(HEAD+[HEAD[0]],6)[:-1]]
    cu=bpy.data.curves.new('n','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';sp=cu.splines.new('POLY');sp.points.add(len(pts)-1)
    for i,p in enumerate(pts):sp.points[i].co=(p[0],p[1],0,1)
    sp.use_cyclic_u=True;cu.extrude=.13;c=bpy.data.objects.new('n',cu);bpy.context.collection.objects.link(c);c.rotation_euler=(math.pi/2,0,0)
    bpy.ops.object.select_all(action='DESELECT');c.select_set(True);bpy.context.view_layer.objects.active=c;bpy.ops.object.convert(target='MESH');bpy.ops.object.transform_apply(rotation=True)
    c=bpy.context.object;m=c.modifiers.new('r','REMESH');m.mode='VOXEL';m.voxel_size=.011;bpy.ops.object.modifier_apply(modifier='r')
    for v in c.data.vertices:
        x,y,z=v.co;t=max(0,min(1,(x+.5)/.62));w=.38+.62*t**.8;w*=1-.45*max(0,min(1,(z-1.05)/.35));w*=1+.22*max(0,min(1,(.75-z)/.4))
        v.co.y=y*w
    m=c.modifiers.new('s','SMOOTH');m.factor=.6;m.iterations=22;bpy.ops.object.modifier_apply(modifier='s');bpy.ops.object.shade_smooth()
    for sg in(-1,1):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.03,segments=32,ring_count=16,location=(-.165,sg*.088,1.045));e=bpy.context.object;e.scale=(1.35,.7,.8);bpy.ops.object.transform_apply(scale=True);coupe(c,e)
    c.location.x+=.0;return join([o,c])
def mat(n,rgb,rough=.35,coat=0,metal=0,sss=0,marbre=None,trans=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED');b.inputs['Base Color'].default_value=(*rgb,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal;b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.06
    if sss:b.inputs['Subsurface Weight'].default_value=sss;b.inputs['Subsurface Radius'].default_value=(.12,.08,.06);b.inputs['Subsurface Scale'].default_value=.12
    if marbre:
        N=m.node_tree.nodes;L=m.node_tree.links;t=N.new('ShaderNodeNewGeometry');no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=marbre[2];no.inputs['Detail'].default_value=12;no.inputs['Distortion'].default_value=1.6;mu=N.new('ShaderNodeMath');mu.operation='SUBTRACT';mu.inputs[1].default_value=.5;ab=N.new('ShaderNodeMath');ab.operation='ABSOLUTE';r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=0;r.color_ramp.elements[0].color=(*marbre[0],1);r.color_ramp.elements[1].position=marbre[1];r.color_ramp.elements[1].color=(*rgb,1)
        L.new(t.outputs['Position'],no.inputs['Vector']);L.new(no.outputs['Fac'] if 'Fac' in no.outputs else no.outputs[0],mu.inputs[0]);L.new(mu.outputs[0],ab.inputs[0]);L.new(ab.outputs[0],r.inputs[0]);L.new(r.outputs[0],b.inputs['Base Color'])
    return m
def poser(o,m):o.data.materials.clear();o.data.materials.append(m)
def neuf():
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.use_denoising=True;s.render.threads_mode='AUTO';s.view_settings.view_transform='AgX';w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;return s
def fond(rgb,f):
    n=bpy.context.scene.world.node_tree.nodes.get('Background')
    if not n:
        t=bpy.context.scene.world.node_tree;n=t.nodes.new('ShaderNodeBackground');o=t.nodes.new('ShaderNodeOutputWorld');t.links.new(n.outputs[0],o.inputs[0])
    n.inputs[0].default_value=(*rgb,1);n.inputs[1].default_value=f
def lampe(loc,vers,e,taille,rgb=(1,1,1),ty=None):
    l=bpy.data.lights.new('l','AREA');l.energy=e;l.size=taille;l.color=rgb
    if ty:l.shape='RECTANGLE';l.size_y=ty
    o=bpy.data.objects.new('l',l);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(V(vers)-V(loc)).to_track_quat('-Z','Y').to_euler();return o
def cam(loc,vers,lens,ortho=None,fst=None,foc=None):
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(V(vers)-V(loc)).to_track_quat('-Z','Y').to_euler();c.lens=lens
    if ortho:c.type='ORTHO';c.ortho_scale=ortho
    if fst:c.dof.use_dof=True;c.dof.aperture_fstop=fst;c.dof.focus_distance=foc
    bpy.context.scene.camera=o;return o
def rend(f,w,h,sp=96,alpha=False):
    s=bpy.context.scene;s.render.resolution_x=w;s.render.resolution_y=h;s.cycles.samples=sp;s.render.film_transparent=alpha;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA' if alpha else 'RGB';s.render.filepath=f;bpy.ops.render.render(write_still=True)
