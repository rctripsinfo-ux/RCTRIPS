# screen positions (0..1) of the cities of shot B for every frame -> src/cities.json
from shots import *;from bpy_extras.object_utils import world_to_camera_view as w2c;import json
s=reset();random.seed(3);shot_B(s);R=10;C=dict(DELHI=(28.6,77.2),SHANGHAI=(31.2,121.5),GUANGZHOU=(23.1,113.3),SINGAPORE=(1.35,103.8),OSAKA=(34.7,135.5),FRANKFURT=(50.1,8.7),TASHKENT=(41.3,69.2),GOA=(15.4,73.9));o={k:[] for k in C}
for f in range(245):
    s.frame_set(f);cp=s.camera.matrix_world.translation
    for k,(la,lo) in C.items():
        a,b=math.radians(la),math.radians(lo);p=Vector((math.cos(a)*math.cos(b),math.cos(a)*math.sin(b),math.sin(a)));q=w2c(s,s.camera,p*(R+.2));o[k].append([round(q.x,4),round(1-q.y,4),round(p.dot((cp-p*R).normalized()),2)])
json.dump(o,open(ROOT+'/src/cities.json','w'))
