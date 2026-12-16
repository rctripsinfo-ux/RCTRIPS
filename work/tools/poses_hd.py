# HD poses (owner 16 Dec: "pose images bahut blur, mujhe HD clear chahiye"): ONE pose per Codex image (vertical 9:16, figure ~1700 px tall)
# instead of 8 poses squeezed into one 1920x1080 sheet (~240 px wide each). Cuts each image with the clean matte from sprites.py, keeps the
# native resolution (only downscales), and puts all poses on one common canvas, feet on one baseline, centred on the figure's bounding box.
# usage: python3 tools/poses_hd.py out_dir img0.png img1.png ... [--h 1500]
import sys, os, numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sprites import matte

def cut(path):
    a = np.array(Image.open(path).convert("RGBA")); fg = a[..., :3].min(-1) < 232
    ys, xs = np.nonzero(fg); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    pad = 6; y0, x0 = max(0, y0 - pad), max(0, x0 - pad); y1, x1 = min(a.shape[0], y1 + pad), min(a.shape[1], x1 + pad)
    crop = a[y0:y1, x0:x1].copy(); return matte(crop, np.ones(crop.shape[:2], bool))

if __name__ == "__main__":
    args = sys.argv[1:]; h = None
    if "--h" in args: i = args.index("--h"); h = int(args[i + 1]); del args[i:i + 2]
    od, paths = args[0], args[1:]; os.makedirs(od, exist_ok=True)
    fr = [cut(p) for p in paths]
    if h:  # one common scale for all poses, only ever DOWN (never blur by upscaling)
        s = min(1.0, h / max(f.height for f in fr)); fr = [f.resize((int(f.width * s), int(f.height * s)), Image.LANCZOS) for f in fr]
    W, H = max(f.width for f in fr), max(f.height for f in fr)
    for i, f in enumerate(fr):
        c = Image.new("RGBA", (W, H), (0, 0, 0, 0)); c.alpha_composite(f, ((W - f.width) // 2, H - f.height)); c.save(f"{od}/f{i:02d}.png")
    print(od, len(fr), "poses", (W, H))
