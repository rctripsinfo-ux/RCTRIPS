ST="STYLE OF THE PERSON: exactly the drawing style of the FIRST image, unchanged: detailed ink comic illustration, confident black ink lines, detailed muscle shading, same skin tone. STYLE OF THE PLACE: furniture and props are simple clean WHITE line art with thin dark outlines on flat colours, no gradients, airy. No text, no letters except the white H on H's forehead, no watermark. "
H="The man is H from the FIRST image. Keep him EXACTLY the same person and the same drawing: same face, bald head with the white letter H on the forehead, same tan skin, same muscular body and detailed shading, black shorts, olive belt with pouches, dark boots, BARE WRISTS. Do not simplify or restyle him. "
def bg(c,f=None): return f"BACKGROUND: flat {c}"+(f", floor flat {f}" if f else "")+". "
W,B,G,M,N="#e8f0f4","#acc4e8","#ccdce8","#5c8cc8","#305480"
A=[
("gym",H+"WIDE SCENE: exact SIDE VIEW of H holding a perfect forearm plank on the floor, head on the LEFT, whole body, serious face. Simple white line-art gym machines, mirror and bench far behind.",W,B),
("couch",H+"He sits on a white couch in a plain grey T-shirt and shorts, one hand on his belly, bored face, TV light. Side/three-quarter view, whole body, placed right of centre.",W,B),
("peek",H+"CLOSE-UP from the front: in a grey T-shirt, he lifts the shirt up with both hands and looks down at his own belly, curious. The belly area is a dark navy hole of shadow, nothing visible inside.",B,None),
("absm","FRONT CLOSE-UP of a tan male torso from the chest to the top of black shorts, no head. See-through anatomy: white simple rib cage at the top, white pelvis bone at the bottom, and between them one long flat RED abdominal muscle with cream lines (six-pack pattern) attached to both.",B,None),
("crd",H+"Exact SIDE VIEW, lying flat on his back on a thin white mat, head on the LEFT, knees bent, feet flat on the floor, holding a white round weight plate on his chest with both hands, shoulders and head DOWN. Whole body, filling most of the width. Simple white line-art gym far behind.",W,B),
("fib","MACRO view inside a muscle: thick parallel RED muscle fibres running horizontally across the whole picture like ropes, dark red gaps, thin cream lines, very simple and flat.",N,None),
("bic",H+"SIDE VIEW from the waist up, curling a white dumbbell, the biceps shown see-through as a RED muscle with cream tendons.",W,None),
("guard","A funny RED six-pack abdominal muscle CHARACTER with small arms, legs and a serious face, wearing a palace guard hat, standing perfectly still at attention beside a big closed white door.",G,M),
("watchabs","A funny RED six-pack abdominal muscle CHARACTER with small arms, legs and an exhausted sweaty face, looking desperately at a wristwatch on its wrist.",B,None),
("puffy",H+"He wears a huge puffy blue winter jacket zipped up to the chin and holds a golden trophy cup, proud face, simple white line-art city skyline behind him. Waist up.",B,None),
("statue","A white marble STATUE of H from the FIRST image (same body and face, all white marble, no colours), hands on hips, on a square pedestal, centred, museum room with white line-art columns.",G,B),
("lab",H+"He wears a white lab coat and round glasses and stands at the left behind a white desk, pointing with one hand to a big empty blue board (#5c8cc8) that fills the right two thirds.",B,None),
("group","WIDE VIEW: six identical ordinary slim men with short dark hair, grey shorts and white T-shirts lie in a row on white mats doing crunches at the same time, seen from the side and slightly above.",W,B),
("bellies","Two almost identical soft round male bellies side by side, front close-up from the chest to the shorts, no heads. A white measuring tape goes around each. A thin black vertical line divides the picture in the middle; left half background #ccdce8, right half #acc4e8.",G,None),
("fatbody",H+"FRONT VIEW whole body, arms slightly out, but a little chubby: soft pale YELLOW fat patches are drawn under see-through skin on the cheeks, upper arms, chest, thighs and a big one on the belly.",W,None),
("queue","A funny QUEUE in front of a white ticket window: cartoon body parts with small legs and faces stand in line from left to right: an arm, a leg, a cheeky round face, and LAST at the far right a big round BELLY character holding a number ticket, looking relaxed.",G,B),
("angry",H+"He stands between a white bathroom scale and a rolled-up exercise mat on the floor, very angry, fists clenched, small steam clouds from the ears.",B,M),
("bad0",H+"Exact SIDE VIEW, lying on his back on a white mat, head on the LEFT, knees bent, both hands behind his head, head and shoulders DOWN on the floor, silly tired face.",W,B),
("trash",H+"He carelessly throws half of a broken white dumbbell over his shoulder into a white trash bin and walks away whistling, holding the other half.",G,B),
("pencil",H+"SIDE VIEW from the waist up, curling a tiny yellow PENCIL like a very heavy dumbbell, extremely serious straining face, one sweat drop.",B,None),
("clip",H+"He stands proudly with a clipboard and a pen, a white stopwatch around his neck, one finger raised. Waist up, right of centre.",G,None),
("fridge",H+"NIGHT: he stands in front of an open white fridge, light falls out of it on him, a slice of pizza in his mouth, eyes wide, caught in the act. Kitchen in dark navy tones.",N,None),
("diary","Top view of a table: an open white notebook with a few tiny food doodles and a tan hand writing with a pencil; around it a small salad and an apple.",M,None),
("table",H+"He sits behind a wide table, front view, and proudly shows a small salad plate on top. The table has a long blue cloth. The whole table top is visible and there is a lot of free space under it.",G,M),
("under","The same kind of wide table with a long blue cloth, seen from the front: the cloth is lifted and UNDER the table there is a big hidden pile of pizza, burgers, cookies, chips and a milkshake.",G,M),
("eat",H+"He sits at a table with knife and fork and a good plate: chicken, rice, broccoli, two eggs. Content face. Front view.",G,M),
("sleep",H+"NIGHT: he sleeps peacefully in a bed under a grey blanket, side view, head on a white pillow at the left, window with a full moon at the right. Room in blue tones.",M,None),
("phone",H+"NIGHT: he lies in the same bed under a grey blanket, side view, head on the pillow at the left, wide awake with tired eyes, his face lit by a phone in his hand, window with a thin moon at the right. Room in dark navy tones.",N,None),
("balance","A big simple white balance scale: on the LEFT pan a small TV with a play triangle that pulls the pan far DOWN, on the RIGHT pan one chocolate cookie that floats high UP.",B,None),
("arena",H+"Seen from BEHIND: he walks out of a dark stone tunnel into a huge bright round stone ARENA; in the middle of the arena lies a small exercise mat with a white weight plate in a beam of light. Epic but simple, blue tones.",M,None),
("items","Three objects in a row with space between them, same size: a white dumbbell, a white round weight plate, and a blue school backpack stuffed with books. Front view.",W,None),
("rev0",H+"Exact SIDE VIEW, lying on his back on a thin white mat, head on the LEFT, arms flat on the floor beside him, knees bent at 90 degrees above the hips, feet in the air, lower back and hips ON the floor. Whole body. Simple white line-art gym far behind.",W,B),
("pain",H+"He sits on the edge of a white bench, holds his lower back with one hand, eyes closed; the lower back glows flat orange. Side view.",W,B),
("hire",H+"Office scene: H sits behind a white desk in a tie, reading one sheet of paper; opposite him on a chair sits the funny RED six-pack abdominal muscle CHARACTER with a palace guard hat on its knees, nervous.",G,B),
("walk",H+"SIDE VIEW, walking to the right in a grey T-shirt in a park, relaxed smile, simple white line-art trees and clouds.",B,G),
("crystal",H+"He sits at a small round table dressed as a fortune teller with a blue cloth turban (the H still visible below it), a crystal ball in front of him, and shrugs with both hands up.",N,None),
("mirror",H+"MORNING bathroom: seen from behind over his shoulder, he looks into a big mirror; in the reflection he sees his own front, with one thin first abs line on the belly, surprised happy face. Sun light from the side.",W,None),
("lunch",H+"He stands with an empty burger box in one hand, looks down at his slightly round belly in panic, sauce on the cheek. Front view, waist up.",B,None),
("point",H+"FRONT VIEW from the waist up, he points at the viewer with one hand, friendly half smile, a white stopwatch in the other hand. Placed right of centre.",W,None),
]
E="Edit the FIRST image: keep EXACTLY the same place, camera, framing, character size, style, line work and flat background colours. ONLY change: "
X=[
("couchx","couch","the T-shirt is see-through in the middle: under it a RED six-pack abdominal muscle with a small sleepy friendly face waves hello."),
("gymx","gym","the side of his belly is see-through and shows the RED abdominal muscle between the ribs and the hips, lying completely still."),
("gymweb","gym","he has been there for ages: cobwebs hang between his arms, the floor and the machines, a small bird sits on his back, his face is bored."),
("gymq","gym","he turns his face towards his own belly with a puzzled look, and three sweat drops fall."),
("cru","crd","he curls up: only the head and shoulder blades are lifted off the mat, chin slightly tucked, ribs closer to the hips, lower back, hips and feet stay exactly in place, plate still on the chest."),
("statueb","statue","a thick grey blanket covers the whole statue from the head to the knees, only the feet and the pedestal are visible, the rough shape shows through."),
("bad1","bad0","he yanks his head and shoulders up with his hands behind the head, elbows forward, neck bent far too much, eyes squeezed shut."),
("rev1","rev0","he rolls his hips up: the hips and lower back are lifted a little off the mat and the knees come towards the chest; shoulders, head and arms stay exactly in place."),
]
X2=[
("crbrain","cru","his head is see-through and shows a pink brain, and a bright light-blue nerve line runs from the brain down the neck to the belly, where the abdominal muscle is RED."),
("crs","cru","he strains hard: teeth clenched, red cheeks, several sweat drops, small shake lines around the body."),
("crh","cru","the weight plate on his chest is now twice as big and thick, and he looks proud."),
("carve","statue","a man in front at the left, seen from behind (bald, tan skin, black shorts, olive belt), works on the statue with hammer and chisel, small white chips fly."),
("unveil","statueb","a bald tan man in black shorts and olive belt with a white H on the forehead stands at the right and pulls the blanket off to the right: the white marble statue with its clear six-pack is now free, a warm pale yellow light shines behind it."),
]
O="horizontal 16:9"
f=lambda n,L:open(f'art/{n}.tsv','w').write('\n'.join('\t'.join(j) for j in L)+'\n')
f('j1',[(n,'ref_h.png',ST+d+bg(c,fl),O) for n,d,c,fl in A])
f('j2',[(n,r+'.png',E+d,O) for n,r,d in X]);f('j3',[(n,r+'.png',E+d,O) for n,r,d in X2])
print(len(A),len(X)+len(X2))
