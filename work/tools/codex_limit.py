#!/usr/bin/env python3
"""Codex (ChatGPT) usage: 5-hour and weekly percent, read from the newest session log. usage: python3 tools/codex_limit.py"""
import glob, json, os, time
def usage():
    best = None
    for f in sorted(glob.glob(os.path.expanduser("~/.codex/sessions/**/*.jsonl"), recursive=True), key=os.path.getmtime)[-40:]:
        for l in open(f, errors="ignore"):
            if '"used_percent"' not in l: continue
            d = json.loads(l); st = [d]
            while st:
                o = st.pop()
                if isinstance(o, dict):
                    r = o.get("rate_limits")
                    if r and r.get("primary") and (best is None or d["timestamp"] > best[0]): best = (d["timestamp"], r)
                    st += list(o.values())
    if not best: return 0, 0, 0
    p, s = best[1]["primary"], best[1].get("secondary") or {}
    now = time.time()
    return (0 if p["resets_at"] < now else p["used_percent"], 0 if s.get("resets_at", 0) < now else s.get("used_percent", 0), p["resets_at"])
if __name__ == "__main__":
    a, b, t = usage(); print(f"5 h: {a:.0f}% used | week: {b:.0f}% used | 5 h window resets {time.strftime('%H:%M UTC', time.gmtime(t))}")
