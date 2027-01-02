"""Original production record of a Short: python3 tools/project_record.py short39 [transcript.jsonl "text a message starts with" ...]
Writes work/<name>/record/: MANIFEST.csv (every source file, size, sha256, first commit), IMAGE_PROMPTS.md (the real prompts), HISTORY.md (git log),
BRIEF_AND_FEEDBACK.md (the owner's own messages, copied word by word from the session), audio sources. Only facts that exist on disk; nothing is invented.
RECORD.md, RIGHTS.md are written by hand for each Short (see short39/record as the example)."""
import csv, glob, hashlib, json, os, subprocess, sys
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); n = sys.argv[1]; D = f"{W}/{n}"; R = f"{D}/record"; os.makedirs(f"{R}/audio", exist_ok=True)
git = lambda *a: subprocess.run(["git", "-C", W, *a], capture_output=True, text=True).stdout.strip()
# raw voice takes are git-ignored: keep them losslessly here
for f in glob.glob(f"{W}/voice/{n}_[hm].wav"):
    o = f"{R}/audio/" + os.path.basename(f).replace(".wav", ".flac")
    if not os.path.exists(o): subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f, o], check=True)
if len(sys.argv) > 3:
    out = ["# Owner's brief and feedback (own words, copied from the working session)\n"]; seen = set()
    for l in open(sys.argv[2]):
        try: d = json.loads(l)
        except ValueError: continue
        if d.get("type") != "user": continue
        c = (d.get("message") or {}).get("content"); ts = [c] if isinstance(c, str) else [x.get("text", "") for x in c or [] if x.get("type") == "text"]
        for t in ts:
            t = t.strip()
            if any(t.startswith(k) for k in sys.argv[3:]) and t not in seen: seen.add(t); out.append(f"## {d.get('timestamp', '')[:16].replace('T', ' ')} UTC\n\n{t}\n")
    open(f"{R}/BRIEF_AND_FEEDBACK.md", "w").write("\n".join(out)); print(len(seen), "messages")
p = ["# Image prompts as they were sent to the image generator (GPT image tool through Codex)\n"]
for f in sorted(glob.glob(f"{D}/art/*.tsv")):
    for l in open(f):
        q = l.rstrip("\n").split("\t")
        if len(q) > 2: p.append(f"## {q[0]}.png {'' if os.path.exists(f'{D}/art/{q[0]}.png') else '(not kept)'}\nJob file `{os.path.basename(f)}`, reference pictures: {q[1] or 'none'}\n\n{q[2]}\n")
open(f"{R}/IMAGE_PROMPTS.md", "w").write("\n".join(p))
open(f"{R}/HISTORY.md", "w").write(f"# Work history from git\n\n```\n{git('log', '--reverse', '--stat=90', '--format=%n%h  %ad  %s', '--date=iso', '--', n, f'final/{n}_*')}\n```\n")
rows = []
for f in sorted(glob.glob(f"{D}/**/*", recursive=True) + glob.glob(f"{W}/final/{n}_*") + glob.glob(f"{W}/voice/{n}_cut*")):
    if os.path.isfile(f) and not f.endswith("MANIFEST.csv"):
        r = os.path.relpath(f, W); rows.append([r, os.path.getsize(f), hashlib.sha256(open(f, "rb").read()).hexdigest(), git("log", "--diff-filter=A", "--format=%h %ad", "--date=short", "--", r).split("\n")[-1]])
csv.writer(open(f"{R}/MANIFEST.csv", "w")).writerows([["file", "bytes", "sha256", "first commit"]] + rows); print(len(rows), "files listed")
