"""Own music library: every note comes from this file (chords, motifs, drum patterns written for Effortless Exercise), played by the
FluidR3 GM / MuseScore General instruments (MIT licence), lightly mixed with ffmpeg. python3 compose.py [name ...]. No samples of other songs, no AI music service.
Motif numbers are steps of the scale above the key note; '.' = rest, '-' = hold, one sign = one eighth note."""
import glob, json, os, random, subprocess, sys, mido
D = os.path.dirname(os.path.abspath(__file__)); SF = next(f for p in ("/usr/share/sounds/sf3/MuseScore_General*", "/usr/share/sounds/sf2/MuseScore_General*", "/usr/share/sounds/sf2/FluidR3_GM.sf2") for f in sorted(glob.glob(p)))
MAJ, MIN = [0, 2, 4, 5, 7, 9, 11], [0, 2, 3, 5, 7, 8, 10]
# name: mood, bpm, key (midi), scale, chords (scale steps), chord/bass/lead/colour instruments (GM numbers), styles, drum kit + 16-step patterns, motifs A and B
T = {
 "01_steady_focus": ("calm teaching, step by step", 84, 57, MIN, [0, 5, 2, 6], (4, 33, 11, 89), ("roll", "walk"), 40, dict(k="x.....x.x.......", s="....x.......x...", h="x.x.x.x.x.x.x.xo"), "4.2.4--. 3.2.0--. 4.2.4.6. 5---4---", "6.4.2--. 5.4.2--. 2.3.4.2. 1---0---"),
 "02_gym_drive": ("energetic, strong training", 126, 52, MIN, [0, 0, 5, 6], (29, 38, 81, 30), ("chug", "eight"), 16, dict(k="x...x...x...x.x.", s="....x.......x...", h="..x...x...x...x."), "0.0.2.0. 4.3.2.0. 0.0.2.4. 6---4---", "7.6.4.6. 7.6.4.2. 4.4.3.2. 0---....") ,
 "03_curious_test": ("playful, viewer tries a test", 104, 60, MAJ, [0, 3, 1, 4], (45, 32, 12, 71), ("pluck", "two"), 0, dict(k="x.......x.......", s="....r.......r...", h="..x...x...x...x."), "0.2.4.2. 5.4.2--. 1.3.5.3. 4.2.1--.", "4.4.5.4. 2---0--. 3.3.4.3. 1---4---"),
 "04_showdown": ("tense comparison, A against B", 92, 50, MIN, [0, 0, 3, 4], (48, 43, 60, 47), ("pulse", "long"), 48, dict(k="x..x..x...x..x..", s="........x.......", h="................"), "0---2--- 4-----3- 0---2--- 1-------", "4---5--- 7-----6- 5---3--- 4-------"),
 "05_myth_mystery": ("quiet mystery, the truth is different", 88, 48, MIN, [0, 5, 3, 4], (11, 32, 73, 92), ("roll", "two"), 40, dict(k="x.........x.....", s="............r...", h="x...x...x...x..."), "....4.5. 4---2---  ....3.4. 2-------", "....7.6. 5---4---  ....3.2. 1---....") ,
 "06_good_result": ("warm, success, pay-off", 112, 62, MAJ, [0, 4, 5, 3], (25, 33, 0, 48), ("strum", "eight"), 0, dict(k="x.....x.x.....x.", s="....x.......x...", h="x.x.x.x.x.x.x.x."), "4---2.4. 5---4--. 4---2.0. 1-------", "7---6.5. 4---2--. 5---4.2. 1---0---"),
 "07_funny_mistake": ("light humour, clumsy mistake", 116, 53, MAJ, [0, 4, 0, 4], (68, 58, 70, 13), ("offbeat", "two"), 0, dict(k="x.......x.......", s="............w...", h="....w.......w..."), "0.1.2.0. 4.4.2--. 1.2.3.1. 4.3.1--.", "5.4.5.4. 2.0.2--. 3.2.1.3. 0.0.0..."),
 "08_night_calm": ("slow, recovery, sleep, honest story", 70, 56, MAJ, [0, 5, 3, 4], (0, 89, 0, 91), ("roll", "long"), 40, dict(k="................", s="................", h="................"), "4-----2- 3------- 5-----4- 2-------", "7-----5- 4------- 3-----2- 1-------"),
 "09_street_beat": ("modern hip-hop, cool facts", 90, 53, MIN, [0, 5, 0, 6], (108, 38, 108, 88), ("sparse", "sub"), 25, dict(k="x.....x...x.....", s="....x.......x...", h="x.xxx.x.x.xxx.xx"), "0...4... 3.2.0--. 0...4... 6.4.2--.", "7...6... 4.2.4--. 3...2... 0---...."),
 "10_challenge_clock": ("countdown, challenge, rising pressure", 120, 59, MIN, [0, 2, 5, 4], (80, 38, 9, 48), ("arp", "eight"), 24, dict(k="x...x...x...x...", s="............x...", h="x.x.x.x.x.x.x.x."), "0-0-0-2- 4---2--- 0-0-0-2- 5---4---", "7-7-6-4- 5---4--- 4-4-3-2- 1---0---"),
 "11_science_lab": ("scientific explanation, how the body works", 98, 57, [0, 2, 3, 5, 7, 9, 10], [0, 3, 0, 6], (98, 38, 11, 89), ("arp", "two"), 24, dict(k="x.......x.......", s="............r...", h="x...x...x...x.x."), "0.4.2--. 3.5.3--. 4.2.0--. 6---4---", "7.4.6.4. 5---3--. 2.4.2.0. 1-------"),
 "12_big_discovery": ("dramatic discovery, the reveal", 76, 50, MIN, [0, 5, 2, 6], (48, 43, 0, 52), ("pulse", "long"), 48, dict(k="x.......x.....x.", s="................", h="................"), "0---4--- 3-----2- 4---6--- 5-------", "7-----6- 5---4--- 6-----4- 7-------"),
}
def track(name):
    mood, bpm, key, sc, ch, (ic, ib, il, ix), (cs, bs), kit, dr, A, B = T[name]; rnd = random.Random(name); TK = 480; E = TK // 2; S = TK // 4; BAR = TK * 4; ev = []
    bars = max(16, int(round(56 / (240 / bpm) / 8)) * 8); deg = lambda d, o=0: key + 12 * (d // 7) + sc[d % 7] + 12 * o
    def n(c, p, t, d, v): v = int(max(1, min(120, v + rnd.uniform(-4, 4)))); t = int(max(0, t + rnd.uniform(-5, 5))); ev.extend([(t, 1, c, p, v), (t + int(d), 0, c, p, 0)])
    for b in range(bars):
        t0 = b * BAR; c = ch[b % len(ch)]; sec = b * 8 // bars; full = sec not in (0, 4); tri = [deg(c), deg(c + 2), deg(c + 4)] + ([deg(c + 6)] if name[:2] in ("01", "05", "08", "11") else []); tri = [p if p < key + 15 else p - 12 for p in tri]
        up = 12 if key < 56 else 0; tri = [p + up for p in tri]; g = .8 if not full else 1
        if cs in ("roll", "strum"):
            for h in ([0, 2.5] if cs == "roll" else [0, 1, 1.5, 2.5, 3, 3.5]): [n(0, p, t0 + h * TK + i * (18 if cs == "roll" else 9), TK * (1.4 if cs == "roll" else .45), (58 if h else 66) * g) for i, p in enumerate(tri)]
        elif cs == "chug": [n(0, p - 12, t0 + i * E, E * .55, (78 if i % 4 == 0 else 58) * g) for i in range(8) for p in (tri[0], tri[0] + 7)]
        elif cs in ("pluck", "offbeat"): [n(0, p, t0 + h * TK, TK * .3, 62 * g) for h in ((.5, 1.5, 2.5, 3.5) if cs == "pluck" else (1, 3)) for p in tri]
        elif cs == "pulse": [n(0, p, t0 + i * E, E * .8, (74 if i % 3 == 0 else 56) * g) for i in range(8) for p in tri]
        elif cs == "sparse": [n(0, tri[i % len(tri)] + 12, t0 + h * TK, TK * .8, 56 * g) for i, h in enumerate((.5, 1.25, 2.5, 3.25))]
        elif cs == "arp": [n(0, (tri + [tri[1]])[i % 4] + (12 if i % 8 > 3 else 0), t0 + i * S, S * .8, (62 if i % 4 == 0 else 46) * g) for i in range(16)]
        r = deg(c); r = r - 12 if r > 48 else r; r = r - 12 if r > 48 else r; f = r + 7
        if True:
            if bs == "walk": [n(1, p, t0 + i * TK, TK * .9, 74) for i, p in enumerate((r, f, r + 12, f))]
            elif bs == "two": n(1, r, t0, TK * 1.2, 76); n(1, f if f < 52 else f - 12, t0 + 2 * TK, TK * 1.2, 70)
            elif bs == "eight": [n(1, r + (12 if i == 7 else 0), t0 + i * E, E * .8, 80 if i % 2 == 0 else 66) for i in range(8)]
            elif bs == "long": n(1, r, t0, BAR * .97, 74)
            elif bs == "sub": n(1, r, t0, TK * 1.3, 92); n(1, r, t0 + 2.5 * TK, TK * .9, 84); n(1, r + 12, t0 + 3.5 * TK, TK * .3, 66)
        if full:
            m = (A if sec in (1, 2, 5, 7) else B).split(); m = m[b % len(m)]; i = 0  # one group of 8 eighths per bar
            while i < 8:
                if m[i].isdigit():
                    L = 1
                    while i + L < 8 and m[i + L] == "-": L += 1
                    q = int(m[i]); q = min((x + 7 * o for x in (c, c + 2, c + 4) for o in (-1, 0, 1)), key=lambda x: (abs(x - q), x)) if i % 4 == 0 else q  # strong beats sit on the chord
                    n(2, deg(q, 1 if key < 56 else 0) + (12 if name[:2] in ("08", "10") else 0), t0 + i * E, E * L * .92, 72 if i % 4 == 0 else 62); i += L
                else: i += 1
        if sec in (2, 3, 6, 7) and name[:2] not in ("02", "04"): [n(3, p, t0, BAR * .98, 40) for p in tri[:3]]
        if name[:2] == "04" and b % 4 == 3: [n(3, deg(0) , t0 + (2 + i * .25) * TK, S, 50 + i * 6) for i in range(8)]
        if name[:2] == "02" and sec in (3, 6, 7): [n(3, p, t0, BAR * .95, 48) for p in (tri[0], tri[0] + 7)]
        if sec or b % 4 == 3:
            M = dict(k=36, s=38, h=42, r=37, w=76); K = [("k", dr["k"]), ("s", dr["s"]), ("h", dr["h"])]
            for w, pt in K:
                for i, x in enumerate(pt):
                    if x != "." and not (sec == 4 and w == "k"): n(9, 46 if x == "o" else M[x] if x in "rw" else M[w], t0 + i * S, S, {"k": 92, "s": 80, "h": 50 if i % 4 else 60}[w])
            if b % 8 == 7 and "x" in dr["s"]: [n(9, p, t0 + (3 + i * .25) * TK, S, 70 + i * 8) for i, p in enumerate((38, 48, 45, 43))]
            if b % 8 == 0 and b and "x" in dr["k"] and name[:2] not in ("01", "05"): n(9, 49, t0, TK, 62)
    mf = mido.MidiFile(ticks_per_beat=TK); tr = mido.MidiTrack(); mf.tracks.append(tr); tr.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(bpm)))
    for c, p in ((0, ic), (1, ib), (2, il), (3, ix), (9, kit)): tr.append(mido.Message("program_change", channel=c, program=p))
    for c, v, pan in ((0, 84, 50), (1, 96, 64), (2, 92, 76), (3, 70, 40), (9, 92, 64)): tr.append(mido.Message("control_change", channel=c, control=7, value=v)); tr.append(mido.Message("control_change", channel=c, control=10, value=pan)); tr.append(mido.Message("control_change", channel=c, control=91, value=36 if c != 1 else 8))
    last = 0
    for t, on, c, p, v in sorted(ev, key=lambda e: (e[0], e[1])): tr.append(mido.Message("note_on" if on else "note_off", channel=c, note=int(max(0, min(127, p))), velocity=v, time=t - last)); last = t
    mid, wav = f"{D}/{name}.mid", f"/tmp/{name}.wav"; mf.save(mid); L = bars * 240 / bpm
    subprocess.run(["fluidsynth", "-ni", "-q", "-g", "0.6", "-r", "48000", "-F", wav, SF, mid], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    # the ring-out after the last bar is laid over the start, so the track loops without a hole; a small dip at 1-4 kHz leaves room for the voice
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", wav, "-filter_complex", f"[0]asplit[a][b];[a]atrim=0:{L},asetpts=PTS-STARTPTS[m];[b]atrim={L}:{L+2.5},asetpts=PTS-STARTPTS,apad=whole_dur={L}[t];[m][t]amix=2:normalize=0,highpass=f=35,equalizer=f=2200:t=q:w=.7:g=-3,acompressor=threshold=-20dB:ratio=2:attack=15:release=200,loudnorm=I=-18:TP=-2:LRA=9,afade=t=in:d=0.012,afade=t=out:st={L-0.012}:d=0.012", "-ar", "48000", "-c:a", "libmp3lame", "-b:a", "192k", f"{D}/{name}.mp3"], check=True)
    return name, mood, bpm, round(L, 1)
if __name__ == "__main__":
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(4) as e: R = list(e.map(track, sys.argv[1:] or list(T)))
    for r in R: print(*r, sep=" | ")
