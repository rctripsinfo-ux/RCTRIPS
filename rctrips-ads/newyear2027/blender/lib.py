# shared kit for the brand film: materials, carpet, architecture, aircraft, photo frames, render settings (Blender Cycles as python module)
import bpy,math,os,random,sys
from mathutils import Vector,Matrix,Euler
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=24;c.use_adaptive_sampling=True;c.adaptive_threshold=.06;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE'
    try:c.denoising_input_passes='RGB_ALBEDO_NORMAL';c.denoising_prefilter='FAST'
    except Exception:pass
    c.max_bounces=5;c.diffuse_bounces=3;c.glossy_bounces=3;c.transmission_bounces=2;c.caustics_reflective=c.caustics_refractive=False;c.sample_clamp_indirect=4
    s.render.resolution_x,s.render.resolution_y=720,1280;s.render.fps=30;s.render.use_persistent_data=True;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=95;s.render.use_motion_blur=True;s.render.motion_blur_shutter=.32
    w=bpy.data.worlds.new('W');s.world=w;w.use_nodes=True;return s
def mat(n,col,rough=.5,metal=0,sheen=0,sheen_col=None,coat=0,emit=None,es=0,spec=.5):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];i=b.inputs;i['Base Color'].default_value=(*col,1);i['Roughness'].default_value=rough;i['Metallic'].default_value=metal;i['Specular IOR Level'].default_value=spec
    if sheen: i['Sheen Weight'].default_value=sheen;i['Sheen Roughness'].default_value=.35;i['Sheen Tint'].default_value=(*(sheen_col or col),1)
    if coat: i['Coat Weight'].default_value=coat;i['Coat Roughness'].default_value=.08
    if emit: i['Emission Color'].default_value=(*emit,1);i['Emission Strength'].default_value=es
    return m
RED=(.26,.0025,.008);WHITE=(.86,.85,.83);GOLD=(.83,.60,.30);BURG=(.12,.004,.014)
def link(o,m=None): bpy.context.scene.collection.objects.link(o);m and o.data.materials.append(m);return o
def mesh(n,v,f,m=None,smooth=False):
    me=bpy.data.meshes.new(n);me.from_pydata(v,[],f);me.update()
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return link(bpy.data.objects.new(n,me),m)
def box(n,c,s,m,bev=0):
    x,y,z=[q/2 for q in s];v=[(a*x,b*y,d*z) for a in(-1,1) for b in(-1,1) for d in(-1,1)];o=mesh(n,v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m);o.location=c
    if bev: b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3
    return o
def text(s,m,size=1,ext=.1,bev=.01,font='/font.ttf',loc=(0,0,0),rot=(math.pi/2,0,0),align='CENTER',space=1):
    c=bpy.data.curves.new(s,'FONT');c.body=s;c.size=size;c.extrude=ext;c.bevel_depth=bev;c.bevel_resolution=2;c.align_x=align;c.space_character=space;c.font=bpy.data.fonts.load(font,check_existing=True);o=link(bpy.data.objects.new(s,c),m);o.location=loc;o.rotation_euler=rot;return o
def velvet(): # deep red pile: sheen, fine weave bump, slight wear variation
    m=mat('velvet',RED,.92,0,.45,(.85,.06,.06),spec=.2);t=m.node_tree;n=t.nodes;b=n['Principled BSDF'];tc=n.new('ShaderNodeTexCoord');no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=140;no.inputs['Detail'].default_value=3;bu=n.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.35;bu.inputs['Distance'].default_value=.01;t.links.new(tc.outputs['Object'],no.inputs['Vector']);t.links.new(no.outputs['Fac'],bu.inputs['Height']);t.links.new(bu.outputs['Normal'],b.inputs['Normal'])
    n2=n.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=1.6;mx=n.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(*[q*.75 for q in RED],1);mx.inputs[7].default_value=(*[min(1,q*1.35) for q in RED],1);t.links.new(tc.outputs['Object'],n2.inputs['Vector']);t.links.new(n2.outputs['Fac'],mx.inputs[0]);t.links.new(mx.outputs[2],b.inputs['Base Color']);return m
def carpet(path,width,m,gold=None,thick=.05,edge=.07,up=None):
    """ribbon along a list of points; gold piping on both edges"""
    P=[Vector(p) for p in path];v=[];N=len(P);W=8
    for i,p in enumerate(P):
        d=(P[min(N-1,i+1)]-P[max(0,i-1)]).normalized();u=(up(i) if up else Vector((0,0,1)));r=d.cross(u).normalized();n=r.cross(d).normalized()
        for k in range(W+1): v.append(p+r*(k/W-.5)*width+n*thick)
    f=[(i*(W+1)+k,i*(W+1)+k+1,(i+1)*(W+1)+k+1,(i+1)*(W+1)+k) for i in range(N-1) for k in range(W)];o=mesh('carpet',v,f,m,True);s=o.modifiers.new('s','SOLIDIFY');s.thickness=thick
    if gold:
        for k in(0,W):
            c=bpy.data.curves.new('pipe','CURVE');c.dimensions='3D';sp=c.splines.new('POLY');sp.points.add(N-1)
            for i in range(N): sp.points[i].co=(*v[i*(W+1)+k],1)
            c.bevel_depth=edge/2;link(bpy.data.objects.new('pipe',c),gold)
    return o
def key(o,prop,frames,idx=-1,ease='BEZIER'):
    for f,val in frames: setattr(o,prop,val) if idx<0 else getattr(o,prop).__setitem__(idx,val);o.keyframe_insert(prop,index=idx,frame=f)
def cam(loc,look,lens=28):
    c=bpy.data.cameras.new('C');c.lens=lens;c.sensor_fit='VERTICAL';c.sensor_height=36;c.clip_end=60000;c.clip_start=.05;o=link(bpy.data.objects.new('C',c));bpy.context.scene.camera=o;aim(o,loc,look);return o
def aim(o,loc,look,roll=0): o.location=loc;q=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y');o.rotation_mode='QUATERNION';o.rotation_quaternion=q@Euler((0,0,roll)).to_quaternion()
def sky(sun_el=12,sun_rot=0,strength=.25,size=1.2):
    t=bpy.context.scene.world.node_tree;n=t.nodes;n.clear();s=n.new('ShaderNodeTexSky')
    for ty in('MULTIPLE_SCATTERING','NISHITA'):
        try:s.sky_type=ty;break
        except Exception:pass
    s.sun_elevation=math.radians(sun_el);s.sun_rotation=math.radians(sun_rot);s.sun_size=math.radians(size)
    try:s.sun_intensity=.6
    except Exception:pass
    b=n.new('ShaderNodeBackground');b.inputs[1].default_value=strength;o=n.new('ShaderNodeOutputWorld');t.links.new(s.outputs[0],b.inputs[0]);t.links.new(b.outputs[0],o.inputs[0]);return s

def photomat(path,glow=.55,rough=.35):
    m=bpy.data.materials.new('ph');m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(path,check_existing=True);t.links.new(i.outputs[0],b.inputs['Base Color']);t.links.new(i.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=glow;b.inputs['Roughness'].default_value=rough;b.inputs['Specular IOR Level'].default_value=.3;return m
def photo(n,w,loc,rz=0,rx=0,frame=None,gold=None,bd=.10,crop=None,glow=.55):
    """a genuine group photograph as a framed object, uncropped unless crop=(aspect) is given; faces +(-y) before turning"""
    p=f'{ROOT}/photos/full-{n}.jpg';im=bpy.data.images.load(p,check_existing=True);a=im.size[0]/im.size[1];h=w/(crop or a)
    e=link(bpy.data.objects.new('P',None));e.location=loc;e.rotation_euler=(rx,0,rz)
    q=mesh('q',[(-w/2,-.06,-h/2),(w/2,-.06,-h/2),(w/2,-.06,h/2),(-w/2,-.06,h/2)],[(0,1,2,3)],photomat(p,glow));uv=q.data.uv_layers.new();u=(1-(crop/a if crop and crop<a else 1))/2;v=(1-(a/crop if crop and crop>a else 1))/2
    for i,c in enumerate([(u,v),(1-u,v),(1-u,1-v),(u,1-v)]): uv.data[i].uv=c
    q.parent=e
    if frame: f=box('fr',(0,0,0),(w+2*bd,.10,h+2*bd),frame,.02);f.parent=e
    if gold:
        for sx,sz,lx,lz in((0,1,w+2*bd+.04,.05),(0,-1,w+2*bd+.04,.05),(1,0,.05,h+2*bd+.04),(-1,0,.05,h+2*bd+.04)): g=box('ge',(sx*(w/2+bd),-.03,sz*(h/2+bd)),(lx,.12,lz),gold);g.parent=e
    e['h']=h;return e
def area(loc,look,size,e,col=(1,1,1)):
    l=bpy.data.lights.new('A','AREA');l.energy=e;l.size=size;l.color=col;o=link(bpy.data.objects.new('A',l));aim(o,loc,look);return o
def world(col,st,cam=None):
    """soft studio light; cam = brighter value that only the camera sees (clean white background)"""
    t=bpy.context.scene.world.node_tree;n=t.nodes;n.clear();o=n.new('ShaderNodeOutputWorld');b=n.new('ShaderNodeBackground');b.inputs[0].default_value=(*col,1);b.inputs[1].default_value=st
    if cam is None: t.links.new(b.outputs[0],o.inputs[0]);return
    b2=n.new('ShaderNodeBackground');b2.inputs[0].default_value=(*col,1);b2.inputs[1].default_value=cam;lp=n.new('ShaderNodeLightPath');mx=n.new('ShaderNodeMixShader');t.links.new(lp.outputs[0],mx.inputs[0]);t.links.new(b.outputs[0],mx.inputs[1]);t.links.new(b2.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],o.inputs[0])

def outline(s,m,size,r,font,loc,space=1): # gold contour that follows the edge of big sculptural figures
    c=bpy.data.curves.new('ol','FONT');c.body=s;c.size=size;c.align_x='CENTER';c.space_character=space;c.font=bpy.data.fonts.load(font,check_existing=True);o=link(bpy.data.objects.new('ol',c));o.rotation_euler=(math.pi/2,0,0);o.location=loc;bpy.context.view_layer.update()
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;bpy.ops.object.convert(target='CURVE');o=bpy.context.object;o.data.dimensions='3D';o.data.fill_mode='FULL';o.data.bevel_depth=r;o.data.bevel_resolution=3;o.data.extrude=0;o.data.materials.clear();o.data.materials.append(m);return o
