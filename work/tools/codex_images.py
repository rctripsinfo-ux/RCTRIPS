"""Guarded image launcher: python3 ../../tools/codex_images.py jobs.tsv [max_images=12] (run inside the art folder that has run.sh)
Stops before the ChatGPT 5-hour limit passes STOP % and never makes more than max_images; one image costs ~1.5 % of the window."""
import os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from codex_limit import usage
STOP = float(os.environ.get("STOP", 60)); MAX = int(sys.argv[2]) if len(sys.argv) > 2 else 12
jobs = [l.rstrip("\n").split("\t") for l in open(sys.argv[1]) if l.strip()]
jobs = [j for j in jobs if not os.path.exists(j[0] + ".png")]
print(f"{len(jobs)} to make, max {MAX}, used now {usage(live=True)[0]:.0f}%")
def go(j):
    r = subprocess.run(["./run.sh", *j], capture_output=True, text=True); print(r.stdout.strip(), flush=True)
todo = jobs[:MAX]
while todo:
    if usage()[0] >= STOP: print(f"STOPPED at {usage()[0]:.0f}% (limit {STOP:.0f}%), not made:", [j[0] for j in todo]); break
    batch, todo = todo[:3], todo[3:]
    with ThreadPoolExecutor(3) as ex: list(ex.map(go, batch))
if jobs[MAX:]: print("over the max, not made:", [j[0] for j in jobs[MAX:]])
print("ALL DONE, used", f"{usage()[0]:.0f}%")
