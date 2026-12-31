from lib import *
def airfoil(ch,th): # closed section, chord along +y (front = 0)
    X=[1,.8,.6,.4,.25,.12,.04,0];y=lambda x:5*th*(.2969*x**.5-.126*x-.3516*x*x+.2843*x**3-.1036*x**4);return [(x*ch,y(x)*ch) for x in X]+[(x*ch,-y(x)*ch*.75) for x in X[-2::-1]]
def wing(n,secs,m,mirror=True,vert=False):
    """secs = [(span,front_y,z,chord,thick)]"""
    for sgn in((1,-1) if mirror else (1,)):
        v=[];f=[]
        for(sp,fy,z,ch,th) in secs:
            for(a,b) in airfoil(ch,th): v.append((b,fy-a,sp) if vert else (sgn*sp,fy-a,z+b))
        k=len(airfoil(1,.1))
        for i in range(len(secs)-1):
            for j in range(k): q=(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j);f.append(q)
        f.append(tuple(range((len(secs)-1)*k,len(secs)*k)));yield mesh(n,v,f,m,True)
def aircraft():
    """nose points to +y, length ~39, origin at the wing"""
    W=mat('ac_white',(.88,.88,.88),.22,coat=.8);R=mat('ac_red',(.50,.006,.018),.25,coat=.8);GR=mat('ac_grey',(.42,.43,.45),.3,.6);DK=mat('ac_glass',(.01,.012,.016),.08,coat=1);GO=mat('ac_gold',GOLD,.25,1);LI=mat('ac_light',(1,1,1),.4,emit=(1,.95,.85),es=30)
    root=link(bpy.data.objects.new('AC',None));P=[]
    prof=[(19.6,.05,-.35),(19.3,.42,-.32),(18.6,.86,-.24),(17.6,1.28,-.14),(16,1.68,-.04),(14,1.9,0),(8,1.95,0),(0,1.95,0),(-7,1.95,0),(-11,1.72,.22),(-15,1.12,.72),(-18,.5,1.18),(-19.4,.16,1.36)];K=96;v=[];f=[];mi=[]
    fine=[]
    for a,b in zip(prof,prof[1:]):
        pass
    import numpy as np
    from scipy.interpolate import PchipInterpolator as PI
    q=np.array(prof[::-1]);yy=np.unique(np.concatenate([np.linspace(-19.4,14,150),np.linspace(14,19.6,60)]))[::-1];fr=PI(q[:,0],q[:,1]**2);fz=PI(q[:,0],q[:,2]);fine=[(y,float(max(.0025,fr(y)))**.5,float(fz(y))) for y in yy]
    for(y,r,z) in fine:
        for k in range(K): an=2*math.pi*k/K;v.append((r*math.sin(an),y,z+r*1.04*math.cos(an)))
    for i in range(len(fine)-1):
        y=fine[i][0]
        for k in range(K):
            f.append((i*K+k,i*K+(k+1)%K,(i+1)*K+(k+1)%K,(i+1)*K+k));c=math.cos(2*math.pi*(k+.5)/K);s=abs(math.sin(2*math.pi*(k+.5)/K));m=0
            if y<-8.5 and c>-.95+(-y-8.5)*-.02+max(0,(y+13)*.35): m=1 # red tail section with a slanted edge
            if c<-.62 and y<16.5 : m=1 if c<-.80 else 0
            if .38<c<.74-.10*(18.2-y) and 17.15<y<18.05+.35*(c-.4) and not .045<abs(s-0)<.075 and not .60<s<.635: m=2
            mi.append(m)
    fu=mesh('fus',v,f,W,True);fu.data.materials.append(R);fu.data.materials.append(DK);fu.data.polygons.foreach_set('material_index',mi);P.append(fu)
    for sgn in(1,-1): # windows and doors
        for i in range(44):
            y=13.6-i*.52
            if i in(20,21): continue
            w=box('w',(sgn*1.915,y,.42),(.06,.23,.34),DK,.02);w.rotation_euler=(0,sgn*-.21,0);P.append(w)
    for z in(0,): P+=list(wing('wing',[(1.2,4.6,-1.0,7.4,.13),(6.2,1.1,-.55,4.3,.12),(16.6,-6.1,.85,1.65,.10),(17.3,-6.75,1.35,1.2,.10),(17.6,-7.6,2.9,.7,.09)],W))
    P+=list(wing('stab',[(.4,-13.9,1.0,3.6,.10),(6.3,-17.6,1.55,1.5,.09)],W));P+=list(wing('fin',[(1.3,-10.6,0,6.4,.10),(3.0,-12.9,0,4.6,.10),(8.6,-17.2,0,2.1,.09)],R,False,True))
    for sgn in(1,-1): # engines
        E=[(3.3,.98),(3.45,1.06),(3.2,1.16),(2.2,1.22),(.6,1.10),(-.9,.80)];v=[];f=[];n=36
        for(y,r) in E+[(3.0,.92),(2.2,.90)][::1][:0]:
            for k in range(n): a=2*math.pi*k/n;v.append((sgn*5.7+r*math.cos(a),y+2.0,-2.15+r*math.sin(a)))
        for i in range(len(E)-1):
            for k in range(n): f.append((i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k))
        e=mesh('eng',v,f,R,True);e.modifiers.new('s','SOLIDIFY').thickness=.09;P.append(e)
        bpy.ops.mesh.primitive_cylinder_add(radius=.95,depth=.1,location=(sgn*5.7,4.55,-2.15),rotation=(math.pi/2,0,0));o=bpy.context.object;o.data.materials.append(DK);P.append(o)
        bpy.ops.mesh.primitive_cone_add(radius1=.32,radius2=.02,depth=.7,location=(sgn*5.7,4.95,-2.15),rotation=(-math.pi/2,0,0));o=bpy.context.object;o.data.materials.append(GR);P.append(o)
        bpy.ops.mesh.primitive_cone_add(radius1=.62,radius2=.12,depth=1.6,location=(sgn*5.7,.5,-2.15),rotation=(math.pi/2,0,0));o=bpy.context.object;o.data.materials.append(GR);P.append(o)
        P.append(box('pyl',(sgn*5.7,2.0,-1.15),(.28,3.4,1.0),W,.08))
        for q in(-.0,): bpy.ops.mesh.primitive_uv_sphere_add(radius=.16,location=(sgn*1.9,5.0,-1.0));o=bpy.context.object;o.data.materials.append(LI);P.append(o)
    for o in P: o.parent=root
    return root
if __name__=='__main__':
    s=reset();sky(16,200,.3);s.cycles.samples=16;s.render.resolution_x,s.render.resolution_y=1100,620;a=aircraft();cam((26,34,4),(0,0,.5),40);s.camera.data.sensor_fit='HORIZONTAL';s.render.filepath='/tmp/pl.jpg';bpy.ops.render.render(write_still=True)
