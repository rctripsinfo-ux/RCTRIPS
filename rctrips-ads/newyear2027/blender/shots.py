# python shots.py <shot> <out_dir> <f0> <f1> [step] [scale%] [spp]   one jpg per frame. Shots A..G = the scenes of the film, 1 unit = 1 m
from lib import *
from plane import aircraft
BOD=ROOT+'/fonts/Bodoni600.ttf';JO=ROOT+'/fonts/Jost500.ttf'
def lerpk(K,t):
    if t<=K[0][0]: return K[0][1]
    for (a,x),(b,y) in zip(K,K[1:]):
        if t<b:
            u=(t-a)/(b-a);u=u*u*(3-2*u);return tuple(p+(q-p)*u for p,q in zip(x,y)) if isinstance(x,tuple) else x+(y-x)*u
    return K[-1][1]
def catmull(K,t): # smooth camera path through the points (no stop at the keys)
    T=[k[0] for k in K];P=[Vector(k[1]) for k in K];t=max(T[0],min(T[-1],t));i=0
    while i<len(T)-2 and t>T[i+1]: i+=1
    h=T[i+1]-T[i];u=(t-T[i])/h;m=lambda j:(P[min(j+1,len(P)-1)]-P[max(j-1,0)])/(T[min(j+1,len(P)-1)]-T[max(j-1,0)])*h
    return P[i]*(2*u**3-3*u*u+1)+m(i)*(u**3-2*u*u+u)+P[i+1]*(-2*u**3+3*u*u)+m(i+1)*(u**3-u*u)
def fly(c,loc,look,n,lens=None,roll=None):
    for f in range(-1,n+2):
        aim(c,catmull(loc,f),catmull(look,f),lerpk(roll,f) if roll else 0);c.keyframe_insert('location',frame=f);c.keyframe_insert('rotation_quaternion',frame=f)
        if lens: c.data.lens=lerpk(lens,f);c.data.keyframe_insert('lens',frame=f)
def ribs(ys,rx,rz,m,r=.35,lean=2.5,p=.8):
    for y in ys:
        c=bpy.data.curves.new('r','CURVE');c.dimensions='3D';sp=c.splines.new('POLY');sp.points.add(48)
        for k in range(49): a=math.pi*k/48;sp.points[k].co=(rx*math.cos(a),y+lean*math.sin(a)**2,rz*max(0,math.sin(a))**p,1)
        c.bevel_depth=r;c.bevel_resolution=5;link(bpy.data.objects.new('r',c),m)
def plate(img,dist,w,h,z,strength=1,y0=0):
    """photographic background far away, only seen by the camera and reflections"""
    m=bpy.data.materials.new('plate');m.use_nodes=True;n=m.node_tree.nodes;n.clear();t=n.new('ShaderNodeTexImage');t.image=bpy.data.images.load(img);e=n.new('ShaderNodeEmission');e.inputs[1].default_value=strength;o=n.new('ShaderNodeOutputMaterial');m.node_tree.links.new(t.outputs[0],e.inputs[0]);m.node_tree.links.new(e.outputs[0],o.inputs[0])
    o=mesh('plate',[(-w/2,dist,z-h/2),(w/2,dist,z-h/2),(w/2,dist,z+h/2),(-w/2,dist,z+h/2)],[(0,1,2,3)],m);uv=o.data.uv_layers.new();[setattr(uv.data[i],'uv',q) for i,q in enumerate([(0,0),(1,0),(1,1),(0,1)])];o.visible_shadow=False;return o
def sun(el,az,e,col=(1,.95,.88),ang=1.5):
    l=bpy.data.lights.new('S','SUN');l.energy=e;l.color=col;l.angle=math.radians(ang);o=link(bpy.data.objects.new('S',l));o.rotation_euler=(math.radians(90-el),0,math.radians(az));return o
def setmats(): return dict(W=mat('w',WHITE,.38,coat=.25),F=mat('floor',(.80,.79,.77),.10,coat=.7),V=velvet(),G=mat('g',GOLD,.2,1),L=mat('lamp',(1,1,1),.5,emit=(1,.86,.62),es=26),B=mat('burg',BURG,.25,coat=1))

def shot_A(s): # take-off from the red carpet runway, through the 0 of 2026
    N=169;m=setmats();sky(13,180-24,.24);F=box('floor',(0,9000,-.1),(24000,20000,.2),m['F']);carpet([(0,y,0) for y in range(-40,700,6)],15,m['V'],m['G'],.06,.22)
    ribs(range(-10,230,17),27,34,m['W'],.75,7);[box('d',(0,y,.075),(.32,7,.03),m['G']) for y in range(-30,420,16)]
    for y in range(-30,420,9):
        for x in(-8.4,8.4): bpy.ops.mesh.primitive_uv_sphere_add(radius=.17,segments=12,ring_count=8,location=(x,y,.2));bpy.context.object.data.materials.append(m['L'])
    t=text('2026',m['W'],46,3.2,.25,BOD,(0,430,0),space=.94);t.data.materials[0]=mat('num',(.9,.89,.87),.25,coat=.6);outline('2026',m['G'],46,.34,BOD,(0,426.5,0),.94)
    a=aircraft();a.rotation_mode='XYZ'
    for f in range(-1,N+2):
        u=f/30;y=33+44*u+9*u*u;z=3.75+max(0,u-1.0)**1.75*7.6;pit=min(1,max(0,(u-.72)/.9));pit=pit*pit*(3-2*pit);a.location=(0+max(0,u-2.8)**2*2.2,y,z);a.rotation_euler=(math.radians(12.5)*pit,math.radians(7)*min(1,max(0,(u-2.6)/1.6)),0);a.keyframe_insert('location',frame=f);a.keyframe_insert('rotation_euler',frame=f)
    c=cam((0,0,2),(0,50,5),22);fly(c,[(0,(3.2,1,1.5)),(35,(2.2,44,1.7)),(75,(-1.5,146,4)),(110,(-6,246,12)),(140,(-10.6,340,14)),(169,(-12.2,433,13))],[(0,(0,60,6.5)),(35,(0,115,8)),(75,(0,255,22)),(110,(-4,380,28)),(140,(-11,480,20)),(169,(-12.4,540,15))],N,[(0,20),(60,24),(169,20)]);return N

def roll_rug(front,R0,m,G,w,z=0): # the rolled-up end of the carpet lying at y=front
    v=[];n=150;T=4.2
    for i in range(n+1):
        a=2*math.pi*T*i/n;r=max(.12,R0*(1-i/n*.86))
        for x in(-w/2,w/2): v.append((x,front+r*math.sin(a),z+R0-r*math.cos(a)))
    o=mesh('roll',v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)],m,True);k=o.modifiers.new('s','SOLIDIFY');k.thickness=.07;return o
def shot_G(s): # the carpet unrolls through white architecture, the hall opens above the clouds, 2027 stands in the sunrise
    N=413;m=setmats();sky(9,180+4,.16);sun(17,180-14,3.2,(1,.80,.58),2.5);F=box('floor',(0,92,-.1),(90,240,.2),m['F']);W=m['W'];w=9
    ribs([10+i*11 for i in range(13)],15,24,W,.55,5);[box('st',(sx*17,75,1.0),(6,190,2.0),W,.15) for sx in(-1,1)]
    P=plate(ROOT+'/gen/sunrise.png',1500,2300,4090,330,1.2);N0=212
    nm=mat('num27',(.92,.90,.87),.22,coat=.8);t=text('2027',nm,30,3.0,.35,BOD,(0,198,.0),space=.93);outline('2027',m['G'],30,.24,BOD,(0,194.6,0),.93)
    # carpet that grows with the roll
    cp=carpet([(0,y,0) for y in range(-20,302,1)],w,m['V'],None,.06);me=cp.data;base=[v.co.copy() for v in me.vertices];g1=[box('pip',(sx*w/2,0,.07),(.16,1,.10),m['G'],.03) for sx in(-1,1)];R=2.5
    rr=roll_rug(0,R,m['V'],m['G'],w)
    fr=lambda f: lerpk([(0,16.),(150,120.),(230,176.),(300,186.)],f)
    def upd(sc,dg=None):
        f=sc.frame_current;y1=fr(f)
        for v,b in zip(me.vertices,base): v.co.y=min(b.y,y1)
        me.update()
    bpy.app.handlers.frame_change_pre.append(upd)
    for f in range(-1,N+2,1):
        y1=fr(f);r=max(.02,1-(y1-16)/185);rr.location=(0,y1,.02);rr.rotation_mode='XYZ';rr.rotation_euler=(-(y1-16)/R,0,0);rr.scale=(1,r,r);rr.location.z=.02+R*r-R*r;rr.keyframe_insert('location',frame=f);rr.keyframe_insert('scale',frame=f)
        for q in g1: q.location.y=(y1-20)/2;q.scale.y=y1+20;q.keyframe_insert('location',frame=f);q.keyframe_insert('scale',frame=f)
    a=aircraft();a.rotation_mode='XYZ'
    for f in(-1,185,N+2): 
        u=max(0,(f-185)/228);a.location=(15-17*u,88+330*u,21+52*u);a.rotation_euler=(math.radians(7),math.radians(-6),math.radians(4));a.keyframe_insert('location',frame=f);a.keyframe_insert('rotation_euler',frame=f)
    c=cam((0,0,2),(0,50,5),24);fly(c,[(0,(3.8,1,1.3)),(70,(3.2,44,1.6)),(150,(-2.5,92,3.0)),(230,(-1.2,104,5.5)),(320,(0,122,7)),(413,(0,134,7.0))],[(0,(-.5,24,2.2)),(70,(-.6,90,3.6)),(150,(0,190,10)),(230,(0,198,16)),(320,(0,198,17)),(413,(0,198,20))],N,[(0,20),(150,22),(413,25)]);return N
def shot_B(s): # white porcelain globe, red routes from Delhi, a ribbon of carpet around it, real groups fly past
    N=245;m=setmats();world((1,.985,.96),.95,3.6);s.view_settings.exposure=.25;area((-22,-26,30),(0,0,0),18,9000,(1,.95,.88));area((30,10,16),(0,0,0),14,4200,(1,.85,.72));R=10
    bpy.ops.mesh.primitive_uv_sphere_add(segments=512,ring_count=256,radius=R);g=bpy.context.object;bpy.ops.object.shade_smooth()
    im=bpy.data.images.load(ROOT+'/tex/land.png');tx=bpy.data.textures.new('l','IMAGE');tx.image=im;d=g.modifiers.new('d','DISPLACE');d.texture=tx;d.texture_coords='UV';d.strength=.16;d.mid_level=0
    gm=mat('globe',(.80,.79,.77),.18,coat=.5);t=gm.node_tree;n=t.nodes;b=n['Principled BSDF'];a=n.new('ShaderNodeTexImage');a.image=im;a.image.colorspace_settings.name='Non-Color';c2=n.new('ShaderNodeTexImage');c2.image=bpy.data.images.load(ROOT+'/tex/coast.png');c2.image.colorspace_settings.name='Non-Color'
    x=n.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[6].default_value=(.60,.61,.63,1);x.inputs[7].default_value=(.93,.92,.90,1);t.links.new(a.outputs[0],x.inputs[0]);y=n.new('ShaderNodeMix');y.data_type='RGBA';y.inputs[7].default_value=(.75,.50,.22,1);t.links.new(x.outputs[2],y.inputs[6]);t.links.new(c2.outputs[0],y.inputs[0]);t.links.new(y.outputs[2],b.inputs['Base Color']);t.links.new(c2.outputs[0],b.inputs['Metallic']);g.data.materials.append(gm)
    def P(la,lo,r=R+.16): a,o=math.radians(la),math.radians(lo);return Vector((r*math.cos(a)*math.cos(o),r*math.cos(a)*math.sin(o),r*math.sin(a)))
    C=dict(SHANGHAI=(31.2,121.5),GUANGZHOU=(23.1,113.3),SINGAPORE=(1.35,103.8),OSAKA=(34.7,135.5),FRANKFURT=(50.1,8.7),DUSSELDORF=(51.2,6.8),TASHKENT=(41.3,69.2),GOA=(15.4,73.9));D=P(28.6,77.2);rt=mat('route',(.55,.004,.012),.3,emit=(.6,.0,.004),es=.25)
    pin=lambda p,r,mm:(bpy.ops.mesh.primitive_uv_sphere_add(radius=r,segments=20,ring_count=12,location=p),bpy.context.object.data.materials.append(mm))
    pin(D,.26,m['V']);bpy.ops.mesh.primitive_torus_add(location=D,major_radius=.5,minor_radius=.05);q=bpy.context.object;q.data.materials.append(m['G']);q.rotation_mode='QUATERNION';q.rotation_quaternion=D.to_track_quat('Z','Y')
    order=['GOA','TASHKENT','SINGAPORE','GUANGZHOU','SHANGHAI','OSAKA','FRANKFURT','DUSSELDORF'];AC=None
    for i,k in enumerate(order):
        E=P(*C[k]);pin(E,.17,m['G']);cu=bpy.data.curves.new('arc','CURVE');cu.dimensions='3D';sp=cu.splines.new('POLY');n_=60;sp.points.add(n_);ang=D.angle(E);pts=[]
        for j in range(n_+1): u=j/n_;v=(D*math.sin((1-u)*ang)+E*math.sin(u*ang))/math.sin(ang);v=v.normalized()*(R+.2+math.sin(math.pi*u)*(.5+ang*2.1));sp.points[j].co=(*v,1);pts.append(v)
        cu.bevel_depth=.062;cu.bevel_resolution=3;cu.use_fill_caps=True;link(bpy.data.objects.new('arc',cu),rt);t0=10+i*13;cu.bevel_factor_end=0;cu.keyframe_insert('bevel_factor_end',frame=t0);cu.bevel_factor_end=1;cu.keyframe_insert('bevel_factor_end',frame=t0+34)
    # carpet orbiting the globe
    pth=[];
    for i in range(150): a=i/149*math.pi*3.1-1.9;r=13.6+i*.012;pth.append((r*math.cos(a),r*math.sin(a),-4.2+3.4*math.sin(a*.5+.6)+i*.030))
    carpet(pth,2.5,m['V'],m['G'],.05,.09,up=lambda i:(Vector((0,0,1))*.55+Vector((pth[i][0],pth[i][1],0)).normalized()*.45).normalized())
    s_lon=lambda f: 40+f*.38
    c=cam((0,0,0),(0,0,0),30)
    def cp(f): a=math.radians(lerpk([(-1,48.),(245,112.)],f)+ (0));r=lerpk([(0,60.),(60,33.),(170,29.),(245,24.)],f);z=lerpk([(0,20.),(80,11.),(245,9.)],f);return Vector((r*math.cos(a),r*math.sin(a),z))
    ph=[(57,70,'JAPAN'),(34,104,'SHANGHAI'),(33,138,'GUANGZHOU'),(44,172,'DUSSELDORF'),(15,205,'TASHKENT')]
    for f in range(-1,N+2): p=cp(f);aim(c,p,(0,0,lerpk([(0,0.),(245,.8)],f)),0);c.keyframe_insert('location',frame=f);c.keyframe_insert('rotation_quaternion',frame=f)
    c.data.lens=27
    for i,(k,f0,_) in enumerate(ph): # each photograph swings through the foreground, facing the camera
        sd=1 if i%2 else -1;e=photo(k,5.4 if k!=57 else 4.0,(0,0,0),0,0,m['W'],m['G'],.12,glow=.7);e.rotation_mode='QUATERNION'
        for f in range(f0-16,f0+36,2):
            u=(f-f0+16)/50;p=cp(f);fw=(-p).normalized();rg=fw.cross(Vector((0,0,1))).normalized();up=rg.cross(fw);ds=lerpk([(0,17.5),(.42,10.6),(.72,9.2),(1,4.5)],u);x=lerpk([(0,sd*1.0),(.45,sd*.75),(.72,sd*.7),(1,sd*6.8)],u);y=lerpk([(0,-7.5),(.42,-3.1),(.72,-2.6),(1,-1.0)],u)
            e.location=p+fw*ds+rg*x+up*y;e.rotation_quaternion=(fw+rg*sd*lerpk([(0,1.2),(.42,.28),(.72,.18),(1,-.6)],u)).to_track_quat('Y','Z');e.keyframe_insert('location',frame=f);e.keyframe_insert('rotation_quaternion',frame=f)
            for ch in [e]+list(e.children): ch.hide_render=f in(f0-16,f0+34);ch.keyframe_insert('hide_render',frame=f)
        for ch in [e]+list(e.children): ch.hide_render=True;ch.keyframe_insert('hide_render',frame=-1)
    s['cities']=1;return N

def shot_C(s): # a white fair hall: every stand is a real delegation
    N=189;m=setmats();world((1,.99,.98),.95,2.6);s.view_settings.exposure=.62;box('floor',(0,60,-.1),(60,190,.2),m['F']);carpet([(0,y,0) for y in range(-12,130,2)],4.2,m['V'],m['G'],.05,.08)
    ribs([4+i*8 for i in range(15)],13,12.5,m['W'],.28,3,.62);sk=mat('sky',(1,1,1),.5,emit=(1,.985,.96),es=3.2)
    for i in range(15): box('lt',(0,i*8,12.2),(5.5,3.2,.05),sk)
    [box('wall',(sx*13.2,60,6),(.3,190,12),m['W']) for sx in(-1,1)];plate(ROOT+'/gen/hall.png',122,26,46,13,1.5)
    L=[(34,'CAC 2026','SHANGHAI'),(33,'CANTON FAIR','GUANGZHOU'),(5,'APPP EXPO','SHANGHAI'),(18,'CPHI & PMEC','SHANGHAI'),(44,'INTERPACK','DÜSSELDORF'),(7,'CHINA GLASS','CHINA'),(52,'ALUMINIUM CHINA','SHANGHAI')];pts=[];dk=mat('tx',(.30,.004,.012),.4)
    for i,(k,n,ct) in enumerate(L):
        sd=-1 if i%2==0 else 1;y=9+i*10.5;rz=sd*-math.radians(46);x=sd*4.9;e=photo(k,6.6,(x,y,3.5),rz,0,m['W'],m['G'],.16,crop=1.62,glow=.62);h=e['h'];b=box('st',(x,y+.02,1.0),(7.3,.5,.5),m['W'],.03);b.rotation_euler=(0,0,rz);b.location.z=.35
        for tx,sz,dz,mm in((n,.62,h/2+.62,dk),(ct,.30,h/2+.22,m['G'])): t=text(tx,mm,sz,.03,.004,JO,(0,-.12,dz),space=1.12);t.parent=e
        bk=box('bk',(0,.32,.2),(7.6,.25,h+2.6),m['W'],.05);bk.parent=e;area((x*.35,y-4.2,8.5),(x,y,3.4),3,260,(1,.97,.92))
    c=cam((0,0,2),(0,9,3),24);lo=[(0,(0,-9,2.6))];lk=[(0,(0,20,4.5))];T=[18,45,71,97,123,149,172];s.render.motion_blur_shutter=.16
    for i,f in enumerate(T): sd=-1 if i%2==0 else 1;y=9+i*10.5;lo.append((f,(-sd*1.7,y-8.2,2.8)));lk.append((f,(sd*4.75,y,3.75)))
    lo.append((189,(0,80,3.0)));lk.append((189,(0,122,9)));fly(c,lo,lk,N,[(0,20),(18,24),(172,24),(189,20)],[(0,0)]+[(f,(.028 if i%2 else -.028)) for i,f in enumerate(T)]+[(189,0)]);return N

def shot_D(s): # 677
    N=151;m=setmats();world((1,.985,.96),.9,3.4);s.view_settings.exposure=.3;box('floor',(0,40,-.1),(160,160,.2),m['F']);carpet([(0,y,0) for y in range(-24,70,2)],7,m['V'],m['G'],.05,.1);sun(38,150,2.6,(1,.93,.84),4)
    n1=mat('n1',(.27,.002,.008),.42,coat=.15,spec=.3);t=text('677',n1,15,1.7,.16,BOD,(0,12,0),space=.95);outline('677',m['G'],15,.12,BOD,(0,10.15,0),.95)
    ch=text('CHAMPION',m['G'],4.6,.5,.06,BOD,(0,9.5,13.0),space=1.02)
    for f,z in((74,-4.5),(98,12.6),(104,12.2)): ch.location.z=z;ch.keyframe_insert('location',frame=f)
    K=[34,5,18,22,20,33,52,0,44,6,31,27,8,7,10,19]
    for i,k in enumerate(K): a=math.radians(172-(i%8)*(164/7));rr=i//8;e=photo(k,7.4,(15.5*math.cos(a),17+13*math.sin(a),4.4+rr*5.6+(i%2)*.7),a-math.pi/2,-.10*rr,m['W'],m['G'],.16,glow=.6)
    c=cam((0,0,2),(0,12,5),24);fly(c,[(0,(-8,-9,1.2)),(55,(-1.5,-13.5,2.4)),(100,(1.5,-16,4.5)),(151,(0,-17,6.5))],[(0,(1,12,7.5)),(55,(0,12,8.2)),(100,(0,12,9.6)),(151,(0,12,9.8))],N,[(0,20),(60,24),(151,25)]);return N

def shot_E(s): # golden hour: the memories float over the water
    N=301;m=setmats();world((1,.80,.60),.55);sun(12,172,4.2,(1,.70,.42),3);area((-10,-14,12),(0,20,4),14,2600,(1,.84,.68));plate(ROOT+'/gen/golden.png',420,420,746,120,1.25)
    wt=mat('water',(.32,.24,.20),.06,spec=1,coat=1);t=wt.node_tree;no=t.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=.55;bu=t.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.12;tc=t.nodes.new('ShaderNodeTexCoord');t.links.new(tc.outputs['Object'],no.inputs[0]);t.links.new(no.outputs[0],bu.inputs['Height']);t.links.new(bu.outputs[0],t.nodes['Principled BSDF'].inputs['Normal']);box('w',(0,180,-.6),(600,520,1),wt)
    carpet([(1.6*math.sin(y*.05),y,.25+.18*math.sin(y*.21)) for y in range(-14,150,1)],3.6,m['V'],m['G'],.05,.08)
    L=[(57,3.6),(42,4.7),(19,4.4),(26,5.0),(61,5.0),(60,4.6),(27,4.4),(8,5.6),(15,5.2),(13,5.0),(22,4.9),(45,4.6)];L=[(k,((-1 if i%2==0 else 1)*(1.75+.25*(i%3)),4.5+i*5.4,(5.7 if i%2==0 else 2.7)+.25*(i%3)),w,(.17 if i%2==0 else -.17)) for i,(k,w) in enumerate(L)]
    for i,(k,p,w,r) in enumerate(L):
        e=photo(k,w,p,r,0,m['W'],m['G'],.13,glow=.5)
        for f in range(-1,N+20,24): k0=min(1,max(0,(f+1)/48)) if i==0 else 0;e.location=(p[0]-1.0*k0+.10*math.sin(f*.03+i),p[1],p[2]+.9*k0+.16*math.sin(f*.045+i*1.7));e.rotation_euler=(.02*math.sin(f*.04+i),.018*math.sin(f*.05+i*2),r+.03*math.sin(f*.03+i));e.keyframe_insert('location',frame=f);e.keyframe_insert('rotation_euler',frame=f)
    lm=mat('bk',(1,1,1),.5,emit=(1,.72,.38),es=14)
    for i in range(70): bpy.ops.mesh.primitive_uv_sphere_add(radius=random.uniform(.02,.06),segments=10,ring_count=6,location=(random.uniform(-7,7),random.uniform(2,80),random.uniform(1.0,9.5)));bpy.context.object.data.materials.append(lm)
    c=cam((0,0,2),(0,9,3),27);c.data.dof.use_dof=True;c.data.dof.aperture_fstop=1.6
    ys=[(0,-7.),(301,57.)];lo=[];lk=[]
    for i,f in enumerate(range(0,331,30)): y=-6+52*(f/300);lo.append((f,(.35*math.sin(f/300*6.3*1.6+2.6),y,4.1+.25*math.sin(f/60))));lk.append((f,(-.35*math.sin(f/300*6.3*1.6+2.6),y+14,4.3)))
    fly(c,lo,lk,N)
    for f in range(0,N+1,10): c.data.dof.focus_distance=9.5;c.data.dof.keyframe_insert('focus_distance',frame=f)
    return N

F5=dict(T=['11111','00100','00100','00100','00100','00100','00100'],H=['10001','10001','10001','11111','10001','10001','10001'],A=['01110','10001','10001','11111','10001','10001','10001'],N=['10001','11001','10101','10101','10011','10001','10001'],K=['10001','10010','10100','11000','10100','10010','10001'],Y=['10001','10001','01010','00100','00100','00100','00100'],O=['01110','10001','10001','10001','10001','10001','01110'],U=['10001','10001','10001','10001','10001','10001','01110'])
def shot_F(s): # the wall of all our groups turns into THANK YOU
    N=226;m=setmats();world((1,.985,.96),.95,3.4);s.view_settings.exposure=.25;area((-16,-26,24),(0,0,2),16,9500,(1,.95,.88));area((20,-20,6),(0,0,0),12,3200,(1,.86,.74))
    import glob;ims=sorted(glob.glob(ROOT+'/tex/t/*.jpg'));mats=[photomat(p,.45,.4) for p in ims];red=mat('back',(.30,.002,.008),.55,spec=.25);C,Rr=35,78;cw,chh=1.0,1.0*2/3*1.30;gap=.05
    on=set()
    for w,r0 in(('THANK',26),('YOU',37)):
        x0=(C-(len(w)*6-1))//2
        for li,ch in enumerate(w):
            for r,row in enumerate(F5[ch]):
                for q,b in enumerate(row):
                    if b=='1': on.add((x0+li*6+q,r0+r))
    base=bpy.data.meshes.new('tile');w,h,d=(cw-gap)/2,(chh-gap)/2,.05
    v=[(-w,-d,-h),(w,-d,-h),(w,-d,h),(-w,-d,h),(-w,d,-h),(w,d,-h),(w,d,h),(-w,d,h)];base.from_pydata(v,[],[(0,1,2,3),(5,4,7,6),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]);uv=base.uv_layers.new();[setattr(uv.data[i],'uv',q) for i,q in enumerate([(.07,0),(.93,0),(.93,1),(.07,1)])]
    ms=[]
    for mm in mats: me=base.copy();me.materials.append(mm);me.materials.append(red);me.materials.append(m['W']);[setattr(p,'material_index',[0,1,2,2,2,2][p.index]) for p in me.polygons];ms.append(me)
    random.seed(11);prev={}
    for r in range(Rr):
        for q in range(C):
            ch=[i for i in range(len(ms)) if i not in(prev.get((q-1,r)),prev.get((q,r-1)),prev.get((q-1,r-1)),prev.get((q+1,r-1)))];i=random.choice(ch);prev[(q,r)]=i;o=link(bpy.data.objects.new('t',ms[i]));x=(q-(C-1)/2)*cw;z=(Rr/2-r)*chh;o.location=(x,.012*x*x,z)
            o.rotation_euler=(0,0,.024*x)
            t0=146+q*.8+(r-26)*.8+random.uniform(0,4)
            if (q,r) in on:
                for f,a in((t0,0),(t0+16,math.pi)): o.rotation_euler=(0,0,.024*x+a);o.keyframe_insert('rotation_euler',frame=f);
                for f,y in((t0,0),(t0+8,-.9),(t0+16,-.22)): o.location=(x,.012*x*x+y,z);o.keyframe_insert('location',frame=f)
    c=cam((0,0,2),(0,9,3),30);fly(c,[(0,(-3.4,-3.6,5.2)),(45,(-1.0,-9,4.5)),(100,(1.6,-26,3.8)),(158,(.8,-48,3.2)),(226,(0,-50.5,3.2))],[(0,(-2.2,0,5.0)),(45,(.6,0,3.8)),(100,(.2,0,3.4)),(158,(0,0,3.2)),(226,(0,0,3.2))],N);return N

def shot_H(s): # white studio, the carpet leads to the light: background of the brand frame
    N=189;m=setmats();world((1,.99,.975),1.05,3.6);s.view_settings.exposure=.45;box('floor',(0,200,-.1),(900,800,.2),mat('f2',(.93,.925,.915),.28,coat=.4));sun(42,160,1.6,(1,.94,.86),6);carpet([(0,y,0) for y in range(-20,240,3)],5,m['V'],m['G'],.05,.09);ribs([6+i*6 for i in range(9)],9.6,19,m['W'],.34,3,.7)
    gd=m['G'];random.seed(5)
    for i in range(60):
        o=box('cf',(random.uniform(-7,7),random.uniform(6,30),0),(.10,.16,.01),gd if i%3 else m['V']);z=random.uniform(3,17);o.rotation_euler=(random.uniform(0,6),random.uniform(0,6),0);o.location.z=z;o.keyframe_insert('location',frame=-1);o.keyframe_insert('rotation_euler',frame=-1);o.location.z=z-7;o.rotation_euler=(random.uniform(6,16),random.uniform(6,14),2);o.keyframe_insert('location',frame=200);o.keyframe_insert('rotation_euler',frame=200)
    c=cam((0,0,2),(0,30,5),25);fly(c,[(0,(0,-9,2.2)),(189,(0,-4,2.6))],[(0,(0,40,9.5)),(189,(0,45,10.5))],N);return N
SHOTS={k[5:]:v for k,v in list(globals().items()) if k.startswith('shot_')}
if __name__=='__main__':
    sh,out,f0,f1=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);st=int(sys.argv[5]) if len(sys.argv)>5 else 1;sc=int(sys.argv[6]) if len(sys.argv)>6 else 100;spp=int(sys.argv[7]) if len(sys.argv)>7 else 0
    s=reset();random.seed(3);SHOTS[sh](s);s.render.resolution_percentage=sc
    if spp: s.cycles.samples=spp
    if spp and spp<8: s.cycles.adaptive_threshold=.1;s.cycles.max_bounces=3;s.cycles.diffuse_bounces=s.cycles.glossy_bounces=2 if sh!='C' else 3
    if os.environ.get('THREADS'): s.render.threads_mode='FIXED';s.render.threads=int(os.environ['THREADS'])
    for m in bpy.data.materials:
        if m.name.startswith(('lamp','bk','ph','plate')): m.cycles.emission_sampling='NONE' # glow for the eye, not a light source: same look, faster
    os.makedirs(out,exist_ok=True)
    for f in range(f0,f1+1,st):
        p=f'{out}/{sh}_{f:04d}.jpg'
        if os.path.exists(p): continue
        s.frame_set(f);s.render.filepath=p;bpy.ops.render.render(write_still=True)
