K="Crisp ink comic illustration, confident slightly rough black ink lines, matte cel shading (NOT glossy, no oily shine, natural amount of veins). No text, no letters except the H on H's forehead, no watermark, no border."
B=" BACKGROUND: perfectly flat pure black #000000, nothing else."
G=" PLACE: a plain dim home garage at night, dark charcoal brick wall, one warm bare bulb, a sturdy black steel pull-up bar fixed to the ceiling beam, realistic and simple."
H=" H is the man in the reference: bald, white letter H on the forehead, tan skin, muscular, black shorts, olive belt with pouches, dark boots, bare wrists."
C=" KABIR is the lean young man in the reference: short black hair, slim, thin arms, NOT muscular, grey tank top, black shorts."
W1=[
("w1","ref_k.png","EXTREME CLOSE-UP of KABIR'S raised slim left forearm and open hand, vertical, seen from the side, elbow at the bottom edge, hand cropped a little at the top, arm placed slightly right of centre and tilted. A big steel wristwatch sits on his very thin wrist, clearly much too loose, a big gap between strap and skin."+C+B),
("face","ref_k.png","CLOSE-UP of KABIR'S face, placed low and to the left, partly cropped by the frame edge, looking up at his own wrist at the right edge with a flat, unimpressed look, one eyebrow up, a big loose steel watch hanging on the thin wrist."+C+B),
("two","ref_h.png,ref_k.png","Two forearms standing upright side by side with elbows on a worn wooden table, seen from slightly below: LEFT a very thin slim forearm (Kabir), RIGHT a huge muscular tan forearm (H). Both wear the identical steel wristwatch: loose and slipped on the thin arm, tight on the thick arm. Only arms and table visible, no faces."+B),
("bones","","A worn sheet of cream paper filling the whole vertical picture, with an old hand-made pencil and ink anatomy study of a human forearm and hand standing upright: in the hand and WRIST area only bones and thin tendons are drawn, and below the wrist the forearm is covered with thick drawn red-chalk MUSCLES down to the elbow. Accurate anatomy, coffee stain, folds, small tape pieces at the corners, no writing at all."),
("pinch","ref_h.png,ref_k.png","CLOSE-UP: H's big thick thumb and finger pinch the skin on Kabir's very thin wrist and lift only a tiny fold of skin, funny, nothing there. Arms enter from opposite corners, diagonal composition. No faces."+B),
("fore","ref_h.png","LOW ANGLE CLOSE-UP from below of H's thick forearm and closed fist pushed towards the lens, strong perspective, fist cropped by the top edge, H's face small, dark and out of focus behind."+H+B),
("towels","ref_h.png","MEDIUM SHOT of H from slightly below, two old white gym towels over one shoulder, just about to throw one of them straight at the camera, playful half smile, body turned, placed right of centre."+H+G),
("cloth","","One old white cotton gym towel flying straight at the camera, spread open and filling almost the whole picture, folds and rough woven texture, motion."+B),
("bar","","WIDE SHOT from very low near the floor looking up: an empty garage with a sturdy black steel pull-up bar, nobody there, some chalk dust on the floor."+G),
("throw","ref_h.png","H seen from BEHIND and below, throwing two white towels up towards the pull-up bar, towels in the air, arm fully stretched, dynamic pose."+H+G),
("land","","LOW ANGLE CLOSE-UP looking up at a sturdy black steel pull-up bar with two old white towels hanging over it, spaced shoulder width apart, both ends hanging down, one still swinging."+G),
("fist","ref_h.png","EXTREME CLOSE-UP of one big tan muscular fist gripping BOTH hanging ends of a twisted white towel, knuckles tense, forearm coming up diagonally from the lower left, towel going up out of the frame."+G),
("back","ref_h.png","H seen from BEHIND, hanging still from two white towels that loop over the pull-up bar, one towel in each fist, arms straight, feet off the floor, low camera angle, figure left of centre."+H+G),
("duo","ref_h.png,ref_k.png","WIDE SHOT from the front: H and Kabir hang side by side, each from two white towels looped over the same long pull-up bar, one towel in each fist, arms straight, feet off the floor. H on the LEFT calm and bored. Kabir on the RIGHT shaking, eyes wide. Large empty dark brick wall above and between them."+H+C+G),
("smirk","ref_k.png","CLOSE-UP of KABIR hanging from two white towels, both fists beside his head, cocky smirk at the camera, head tilted, partly cropped at the right."+C+G),
("grit","ref_k.png","EXTREME CLOSE-UP of KABIR'S face, teeth clenched, one eye shut, sweat, cheeks puffed, tilted frame, comic and funny."+C+G),
("slip","ref_k.png","EXTREME CLOSE-UP of KABIR'S slim hand losing its grip: a white towel sliding out between the opening fingers, only the fingertips still hold the end."+G),
("wall","","A dark charcoal brick garage wall seen straight on, empty, a little chalk dust, soft warm light from one side."),
("dig","ref_h.png","TOP VIEW looking straight down into a white plastic bucket full of dry white rice, H's big tan fist and forearm plunged deep into it, rice grains jumping out, bucket cropped at the left, dark garage floor."+H),
("point","ref_h.png","H crouching behind a white bucket full of rice, one arm still in the rice up to the forearm, the other hand pointing DOWN to the lower left corner of the picture, knowing half smile, looking at the camera, slightly tilted camera."+H+G),
]
W2=[
("w2","w1.png","Edit this exact image: same arm, same hand, same framing, same black background. ONLY change: the watch has slid far down the thin arm and now hangs near the elbow, tilted."),
("w3","w1.png","Edit this exact image: same arm position, same hand, same thin wrist bones, same framing, same black background. ONLY change: the FOREARM below the wrist is now clearly thicker and more muscular in a believable natural way (a few months of training, not huge), and the same watch now sits snugly just below the wrist, stopped by the thicker forearm."),
("proud","face.png","The same young man and same style, black background. He is a little more muscular in the forearms now. He pushes his wrist with the same steel watch, now sitting snugly, much too close to the camera at the right, and grins proudly behind it, face partly covered."),
("gone","duo.png","Edit this exact image: same place, same camera, same man with the H on the LEFT still hanging from his two towels in the same pose, but he now looks DOWN to the right with a dry, bored look. The other young man on the RIGHT is GONE: only his two white towels are left, swinging. At the bottom right edge only the soles of his two shoes stick up into the frame."),
]
for n,W in(("j1",W1),("j2",W2)):
    open(f"art/{n}.tsv","w").write("\n".join("\t".join([a,b,K+" "+d+(" Vertical composition." )]) for a,b,d in W)+"\n")
