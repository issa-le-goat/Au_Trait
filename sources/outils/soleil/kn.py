import numpy as np
from skimage import measure,draw
from scipy import ndimage as nd
import pc
def tete():
    P2=[(98,46),(104,34),(100,14),(120,20),(134,40),(170,60),(196,98),(204,140),(202,185),(206,228),(70,228),(76,190),(100,158),(126,144),(134,122),(130,108),(120,126),(100,138),(78.5,145),(54,160),(37,158),(23,148),(23,131),(34,117),(56,96),(72,74),(84,56)];s=.0044;res=.005;pts=np.array([((x-128)*s,(228-y)*s+.36) for x,y in pc.cr(P2+[P2[0]],10)[:-1]])
    x0,z0,x1,z1=-.62,.28,.46,1.42;nx,nz=int((x1-x0)/res),int((z1-z0)/res)
    M=draw.polygon2mask((nx,nz),(pts-[x0,z0])/res);sub=nd.gaussian_filter(M.astype(float),1.2);M=sub>.5
    d=nd.distance_transform_edt(M)*res-nd.distance_transform_edt(~M)*res
    X,Z=np.meshgrid(x0+np.arange(nx)*res,z0+np.arange(nz)*res,indexing='ij');px=X/s+128;py=228-(Z-.36)/s
    G=lambda a,b,r,q=1:np.exp(-(((px-a)/r)**2+((py-b)/(r*q))**2)/2)
    t=np.clip((px-20)/110,0,1);hb=.082+.075*t**1.1;hb=hb*(1-.5*np.clip((45-py)/40,0,1))+.075*np.clip((py-140)/85,0,1)
    D=.15;u=np.clip(d/D,0,1);h=hb*np.sqrt(np.clip(1-(1-u)**2,0,1))
    h+=.03*G(128,104,24,1.1)-.022*G(92,92,13)+.016*G(38,136,11)-.012*G(118,142,14,.5)
    # orbite et oeil
    h+=.03*G(96,61,12,.4)-.034*G(90,75,9,.6)+.036*G(90,75,4.6,.72)
    h-=.03*G(33,138,3.6,.8)
    # criniere : une gorge suit la nuque, puis des meches
    nq=(px>126)&(py>20);k=np.clip((px-(122+.42*np.clip(py-50,0,200)))/9,0,1)*np.clip((212-py)/10,0,1)
    h-=k*.045*np.exp(-((d-.125)/.011)**2)*(py<215)
    a=np.arctan2(py-150,px-95);h-=k*.026*(np.abs(np.cos(a*17))**14)*np.clip((.12-d)/.03,0,1)*(py<215)
    # bouche
    lm=np.abs(py-(139-(px-26)*.13));h-=.026*np.exp(-(lm/2)**2)*np.clip((66-px)/10,0,1)*(px>22)
    h=nd.gaussian_filter(h,.8);Y=np.arange(-.3,.301,res);F=h[:,None,:]-np.abs(Y)[None,:,None];F=np.where(d[:,None,:]<=-.0,np.minimum(F,d[:,None,:]),F);F=nd.gaussian_filter(F,.9)
    v,f,_,_=measure.marching_cubes(F,0);v=v*res+[x0,Y[0],z0]
    import bpy
    m=bpy.data.meshes.new('t');m.from_pydata(v.tolist(),[],f[:,::-1].tolist());m.update();o=bpy.data.objects.new('t',m);bpy.context.collection.objects.link(o)
    for p in m.polygons:p.use_smooth=True
    mo=o.modifiers.new('s','SMOOTH');mo.factor=.5;mo.iterations=2;bpy.context.view_layer.objects.active=o;bpy.ops.object.modifier_apply(modifier='s');return o
def cavalier():
    R=.355;return pc.join([pc.lathe(pc.base(R,1)+[(R*.56,.375),(R*.56,.40),(0,.40)]),tete()])
_p=pc.piece
pc.piece=lambda k:cavalier() if k=='N' else _p(k)
