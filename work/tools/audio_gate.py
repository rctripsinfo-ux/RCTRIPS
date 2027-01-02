"""Stops a video whose sound is not cleared: python3 tools/audio_gate.py shortNN   (run before every mix and export)
Reads the cue list (cues.json) and the music file named in mix.py and checks each against audio_records/AUDIO_ASSETS.csv."""
import csv, json, os, re, sys
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); n = sys.argv[1]
A = {os.path.splitext(os.path.basename(r["file"]))[0]: r for r in csv.DictReader(open(f"{W}/audio_records/AUDIO_ASSETS.csv"))}
use = {c[0] for c in json.load(open(f"{W}/{n}/cues.json"))} | {os.path.splitext(os.path.basename(m))[0] for m in re.findall(r"[\w/]+\.(?:mp3|wav|flac|m4a)", open(f"{W}/{n}/mix.py").read()) if "music" in m}
bad = [f"{u}: {'not in the inventory' if u not in A else 'not cleared, licence ' + A[u]['licence']}" for u in sorted(use) if u not in A or not A[u]["allowed in new videos"].startswith("YES")]
bad += [f"{u}: music is waiting for the owner's approval" for u in sorted(use) if u in A and A[u]["type"] == "music" and A[u]["owner approval"] in ("PENDING", "REJECTED") and A[u]["allowed in new videos"].startswith("YES")]
print("AUDIO CLEARED" if not bad else "AUDIO NOT CLEARED\n  " + "\n  ".join(bad)); sys.exit(bool(bad))
