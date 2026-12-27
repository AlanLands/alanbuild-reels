# AlanBuild reel kit: one config (reel.py, a dict R) -> index.html (the reel), demo.html (repo demo), out/cues.json, out/vo_place.json, audio/sounddesign.json.
# 4 looks x 6 colour sets (styles.py; user 2026-12-27: "Rotate 4 looks", "More motion, more cuts", "New colours each reel"); the first look is post 26.
# Run from the reel's project folder:  python3 ../_kit/kit.py script | draft | build        (how to write R: ../_kit/README.md)
import html as H, json, math, os, re, runpy, shutil, subprocess, sys, urllib.parse, wave
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import styles
TH = None   # the look of the reel being built (styles.pick)

KIT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.getcwd()
PY = os.environ.get("AUDIO_PYTHON", "python3")   # a Python with librosa, for the music analysis
ANALYZE = os.path.join(KIT, "../../../../tools/earshot/skills/real-sound/scripts/analyze.py")
FPS, VO_AT, TAIL = 30, 0.1, 0.75
MARK = re.compile(r"\{(/?[a-z0-9]+)\}")
NEED = ["fix", "p", "s", "v1", "/v1", "ok", "hl", "save"]
RESERVED = {"dx", "ok", "o", "cl", "k"}

def die(msg):
    sys.exit("kit: " + msg)

def load():
    R = runpy.run_path(os.path.join(ROOT, "reel.py"))["R"]
    for k in ("n", "slug", "title", "labels", "problem", "fix", "result", "wall_title", "w", "h", "css", "html", "wall", "code", "script", "caption", "check"):
        k in R or die(f"reel.py: R['{k}'] is missing")
    ("vars" in R) != ("swap" in R) or die("give R['vars'] (1-2 numbers) or R['swap'] (one keyword change), not both")
    len(R["script"]) == 7 or die("the script needs exactly 7 lines: hook, problem, fix, result, works everywhere, the line, ask")
    for v in R.get("vars", []):
        v["id"] not in RESERVED or die(f"var id '{v['id']}' is used by the kit, pick another")
    len(R.get("vars", [0])) in (1, 2) or die("1 or 2 vars")
    len(R["wall"]) >= 4 or die("R['wall'] needs at least 4 variants of the component")
    return R

def tokens(R):
    """per script line: the words the voice says, and {marker: index of the word it stands before}"""
    out = []
    for line in R["script"]:
        words, marks = [], {}
        for part in re.split(r"(\s+)", line.strip()):
            if not part.strip():
                continue
            for m in MARK.findall(part):
                marks[m] = len(words)
            w = MARK.sub("", part)
            w and words.append(w)
        out.append((words, marks))
    have = {m for _, marks in out for m in marks}
    need = NEED + (["v2", "/v2", "pull"] if len(R.get("vars", [])) == 2 else [])
    miss = [m for m in need if m not in have]
    not miss or die("the script is missing the markers " + " ".join("{" + m + "}" for m in miss))
    return out

def mk(s):
    """'!x!' = red (the wrong value), '+x+' = green (the right one)"""
    s = H.escape(s, quote=False)
    s = re.sub(r"!([^!]+)!", r'<b class="bad">\1</b>', s)
    return re.sub(r"\+([^+]+)\+", r'<b class="ok">\1</b>', s)
def plain(s):
    return re.sub(r"[!+]", "", s)
def fit(lines, base, per, maxw=800):
    """font size so the longest line fits maxw (per = average glyph width in em)"""
    return min(base, int(maxw / (per * max(len(plain(l)) for l in lines))))
def tt(i, text, cls="tt"):
    lines = text.split("|")
    fs = fit(lines, TH["base"], TH["per"], TH["maxw"])
    return f'<div class="{cls}" id="{i}" style="font-size:{fs}px;line-height:{round(fs * 1.15)}px">' + "".join(f"<div>{mk(l)}</div>" for l in lines) + "</div>"

def music(R):
    """bed.wav + its measurements (cached): tempo, key, where the body starts, the chime's pitch"""
    d = os.path.join(ROOT, "audio/assets/music"); os.makedirs(d, exist_ok=True)
    wav, meta = os.path.join(d, "bed.wav"), os.path.join(d, "bed.json")
    src = os.path.join(KIT, "../../../..", R["music"])
    os.path.exists(src) or die(f"music file {R['music']} not found")
    if not os.path.exists(meta) or json.load(open(meta)).get("src") != R["music"]:
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-ar", "48000", "-ac", "2", wav], check=True)
        a = json.loads(subprocess.run([PY, "-I", ANALYZE, "--music", "--json", wav], capture_output=True, text=True, check=True).stdout)[0]
        bars, rms = a["bar_starts_if_beat0_is_downbeat"], a["rms_db_per_bar"]
        med = sorted(rms)[len(rms) // 2]
        start = next((b for b, r in zip(bars, rms) if r >= med - 3), 0.0)   # skip a quiet intro
        root = a["key"][0]["key"].split()[0]
        st = (["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"].index(root.replace("Db", "C#").replace("Eb", "D#").replace("Gb", "F#").replace("Ab", "G#").replace("Bb", "A#")) - 7) % 12
        json.dump({"src": R["music"], "len": a["duration"], "bpm": a["tempo_from_ibi"], "key": a["key"][0]["key"], "from": round(max(0.0, start - 0.02), 3),
                   "chime": round((st - 12 if st > 6 else st) - 0.06, 2)}, open(meta, "w"))   # chime f0 = G5 +6 c -> the root of the bed's key
    return json.load(open(meta))

def draft(R):
    """no voice yet: word times estimated at about 170 wpm, so the visual can be built and looked at. The real take replaces them (make_voice.py)."""
    d = os.path.join(ROOT, "audio/vo"); os.makedirs(d, exist_ok=True)
    not os.path.exists(os.path.join(d, "take.mp3")) or die("this reel has a real voice take: run make_voice.py, not draft")
    t, W, Ls = 0.0, [], []
    for ws, _ in tokens(R):
        s = t
        for w in ws:
            e = t + 0.11 + 0.052 * len(re.sub(r"[^A-Za-z0-9]", "", w))
            W.append([w, round(t, 3), round(e, 3)]); t = e + (0.2 if w[-1] in ".?!" else 0.08 if w[-1] == "," else 0.0)
        Ls.append({"text": " ".join(ws), "start": round(s, 3), "end": W[-1][2]}); t = W[-1][2] + 0.38
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono", "-t", str(round(W[-1][2] + 0.2, 3)), os.path.join(d, "take.wav")], check=True)
    json.dump(W, open(os.path.join(d, "words.json"), "w")); json.dump(Ls, open(os.path.join(d, "lines.json"), "w"), indent=1)
    json.dump({"draft": True, "note": "estimated word times, silent take: visual only"}, open(os.path.join(d, "draft.json"), "w"))
    open(os.path.join(d, "script.txt"), "w").write("\n".join(" ".join(ws) for ws, _ in tokens(R)) + "\n")
    print(f"draft voice: {len(W)} words, {W[-1][2]:.1f} s estimated (no sound). Now: python3 ../_kit/qa.py pre")

def build(R):
    global TH
    e = os.environ
    TH = styles.pick(R["n"], R.get("style") or e.get("KIT_STYLE"), R.get("palette", int(e["KIT_PAL"]) if e.get("KIT_PAL") else None))
    PAIR, CY = TH["lay"] == "pair", TH["cy"]
    DRAFT = os.path.exists(os.path.join(ROOT, "audio/vo/draft.json"))
    TK = tokens(R)
    VO = json.load(open(os.path.join(ROOT, "audio/vo/lines.json")))
    WD = json.load(open(os.path.join(ROOT, "audio/vo/words.json")))
    [w for w, _, _ in WD] == [w for ws, _ in TK for w in ws] or die("audio/vo/words.json does not match the script: run ../_kit/make_voice.py again")
    with wave.open(os.path.join(ROOT, "audio/vo/take.wav")) as w:
        TAKE = w.getnframes() / w.getframerate()
    END = round(math.ceil((VO_AT + TAKE + TAIL) * FPS) / FPS, 4)
    S = [0.0] + [round(VO_AT + (VO[i - 1]["end"] + VO[i]["start"]) / 2, 3) for i in range(1, 7)] + [END]
    M = music(R)
    if M["from"] + END + 0.2 > M["len"]:
        M["from"] = 0.0
    M["from"] + END <= M["len"] or die(f"the reel ({END} s) is longer than the music bed ({M['len']} s)")
    off = [sum(len(ws) for ws, _ in TK[:i]) for i in range(8)]
    def T(m, default=None):
        """second in the reel where the word after marker {m} starts"""
        for i, (_, marks) in enumerate(TK):
            if m in marks:
                return round(VO_AT + WD[min(off[i] + marks[m], len(WD) - 1)][1], 3)
        return default
    VARS, SW = R.get("vars", []), R.get("swap")
    two = len(VARS) == 2

    js, events = [], []
    def ft(sel, a, b, at, d=0.3, ease="power3.out"):
        js.append(f'tl.fromTo("{sel}", {json.dumps(a)}, {json.dumps({**b, "duration": round(max(d, 0.05), 3), "ease": ease, "immediateRender": False})}, {round(at, 3)});')
    def to(sel, b, at, d=0.3, ease="power3.out"):
        js.append(f'tl.to("{sel}", {json.dumps({**b, "duration": d, "ease": ease})}, {round(at, 3)});')
    def st(sel, b, at):
        js.append(f'tl.set("{sel}", {json.dumps(b)}, {round(at, 3)});')
    def ev(at, kind, name):
        events.append((round(max(at, 0), 3), kind, name))
    def show(sel, at, kind=None, y=24):
        ft(sel, {"opacity": 0, "y": y}, {"opacity": 1, "y": 0}, at)
        kind and ev(at, kind, f"{kind}:{sel}")
    def pop(sel, at, kind="pop"):
        ft(sel, {"opacity": 0, "scale": 0.5}, {"opacity": 1, "scale": 1}, at, 0.35, "back.out(2.2)")
        kind and ev(at, kind, f"{kind}:{sel}")
    def hide(sel, at, d=0.15):
        to(sel, {"opacity": 0}, at, d, "none")
    def punch(sel, at, k=1.045):
        ft(sel, {"scale": 1}, {"scale": k}, at, 0.12, "power2.out"); ft(sel, {"scale": k}, {"scale": 1}, at + 0.12, 0.28, "power2.inOut")
    def rise(sel, at):
        """the lines of a title come up one after the other"""
        js.append(f'tl.fromTo("{sel} > div", {{y: 34}}, {{y: 0, duration: 0.36, ease: "back.out(1.8)", stagger: 0.08, immediateRender: false}}, {round(at, 3)});')
    FLAT = {"scale": 1, "x": 0, "y": 0}
    def around(k):
        """the camera scaled by k around the middle of the component"""
        return {"scale": k, "x": round((1 - k) * 540, 1), "y": round((1 - k) * CY, 1)}
    # motion that never stops: two colour spots drift behind everything
    ft("#bl1", {"x": 0, "y": 0}, {"x": 250, "y": 170}, 0, END, "none"); ft("#bl2", {"x": 0, "y": 0}, {"x": -230, "y": -190}, 0, END, "none")

    # ---------- where the component sits: centred on (540, CY), as big as the space between the title and the labels allows ----------
    Z0 = R.get("zoom") or min(3.0, math.floor(min(780 / R["w"], 600 / R["h"]) * 20) / 20)   # the size reel.py is written for (first look)
    Zc = Z0 if TH["style"] == "studio" else min(Z0, math.floor(min(TH["capw"] / R["w"], TH["caph"] / R["h"]) * 20) / 20)   # other looks have less room
    SWd, SHt = R["w"] * Zc, R["h"] * Zc
    L, Tp = round(540 - SWd / 2, 1), round(CY - SHt / 2, 1)
    SWd <= 790 and SHt <= 610 or die(f"the component is too big at zoom {Zc}: {SWd} x {SHt} (max 790 x 610)")
    xL, xR = max(150, round(L - 20)), min(930, round(L + SWd + 20))
    BOARD = None   # dark looks: a light board under the component (px left/right, top, bottom of room around it)
    if TH["stage"]:
        px, pt, pb = (40, 30, 76) if TH["sel"] else (36, 36, 36)
        BOARD = (round(L - px, 1), round(Tp - pt, 1), round(SWd + 2 * px, 1), round(SHt + pt + pb, 1))
    if PAIR:   # side-by-side looks: two tiles, each 393 wide, a label row of 64 on top
        Zp = min(3.0, math.floor(min(361 / R["w"], 500 / R["h"]) * 20) / 20)
        PW, PH = R["w"] * Zp, R["h"] * Zp
        PTH = round(PH + 92, 1); PTT = round(max(652, 950 - PTH / 2), 1); cyp = round(PTT + 64 + PH / 2, 1)
        cL, cR = 331.5, 748.5
    def drag(a, b, at, d, ease="power2.inOut"):
        """the cursor drags the divider from x=a to x=b; the label of the side that grows gets bigger"""
        ft("#cam", {"--dx": a}, {"--dx": b}, at, d, ease); ft("#cur", {"x": a - 6}, {"x": b - 6}, at, d, ease)
        k = lambda x: round(0.82 + 0.36 * (x - xL) / (xR - xL), 3)
        ft("#nB", {"scale": k(a)}, {"scale": k(b)}, at, d, ease); ft("#nA", {"scale": k(xL + xR - a)}, {"scale": k(xL + xR - b)}, at, d, ease)

    # --- scene 1: hook. Divider looks: left of the divider = before, right = after; on {fix} the cursor wipes the wrong state away.
    #     Side-by-side looks: the wrong copy and the fixed copy next to each other; on {fix} the cursor goes to the fixed one.
    st("#cc", {"transformOrigin": f"540px {CY}px"}, 0)
    f0 = max(T("fix") - 0.15, 1.2)
    fd = min(0.9, max(0.45, S[1] - 0.2 - f0))
    if PAIR:
        HOME, ONL, ONR = {"x": cL + 70, "y": cyp + 130}, {"x": cL + 24, "y": cyp + 16}, {"x": cR + 24, "y": cyp + 16}
        DIM, DIMN = {"scale": 0.94, "opacity": 0.4}, {"scale": 0.82, "opacity": 0.45}
        st("#cam", {"transformOrigin": "0 0", "--dx": 1100}, 0); st("#cur", HOME, 0)
        ft("#pL", {"x": -30}, {"x": 0}, 0, 0.6); ft("#pR", {"x": 30}, {"x": 0}, 0, 0.6)
        ft("#cur", HOME, ONL, 0.2, 0.55, "power2.inOut"); ev(0.3, "tap", "tap:grab")
        ft("#pL", {"scale": 1}, {"scale": 1.045}, 0.78, 0.3, "back.out(2)"); ft("#nB", {"scale": 1}, {"scale": 1.14}, 0.78, 0.3, "back.out(2)")
        ft("#cur", ONL, ONR, f0, 0.45, "power3.inOut"); ev(f0, "whoosh", "pay:fix"); ev(f0 + 0.35, "bell", "bell:fixed")
        ft("#pL", {"scale": 1.045, "opacity": 1}, DIM, f0 + 0.2, 0.3); ft("#nB", {"scale": 1.14, "opacity": 1}, DIMN, f0 + 0.2, 0.3)
        ft("#pR", {"scale": 1}, {"scale": 1.06}, f0 + 0.3, 0.35, "back.out(2.2)"); ft("#nA", {"scale": 1}, {"scale": 1.18}, f0 + 0.3, 0.35, "back.out(2.2)")
    else:
        RF = bool(R.get("reflow"))   # reflow = before and after break their lines differently: never rest the divider across the text
        x0 = xR if RF else 540
        kk = lambda x: round(0.82 + 0.36 * (x - xL) / (xR - xL), 3)
        st("#cam", {"transformOrigin": "0 0", "--dx": x0}, 0); st("#cur", {"x": x0 - 6, "y": CY - 2}, 0); st("#nB", {"scale": kk(x0)}, 0); st("#nA", {"scale": kk(xL + xR - x0)}, 0)
        ft("#cam", around(1.06), FLAT, 0, 0.7, "power2.out")   # the camera settles in
        if RF:
            d1 = xR; drag(xR, xR - 70, 0.3, 0.4); drag(xR - 70, xR, 0.7, 0.4)
        else:
            d1 = round(540 + 0.35 * SWd); drag(540, d1, 0.3, 0.7)
            if f0 - 1.1 >= 0.5:   # time left before the fix: scrub back across the component
                dm = round(540 - 0.2 * SWd); drag(d1, dm, 1.08, min(0.7, f0 - 1.14)); d1 = dm
        ev(0.3, "tap", "tap:grab")
        drag(d1, xL, f0, fd, "power3.inOut"); ev(f0, "whoosh", "pay:fix"); ev(f0 + fd - 0.15, "bell", "bell:fixed")
        punch("#cc", f0 + fd - 0.12)
    # --- scene 2: the problem. Punch in on the detail; everything below y 876 is masked so the labels stand on the page.
    #     Second shot on the sub label: a snap closer, then a slow creep.
    F = R.get("focus", {})
    Z = round(F.get("scale", 2.6) * Z0 / Zc, 4); fx, fy = F.get("at", (R["w"] / 2, R["h"])); lx, ly = F.get("land", (540, 780))   # same close-up in every look
    zoom = lambda k=1.0: {"scale": round(Z * k, 4), "x": round(lx - Z * k * (L + Zc * fx), 1), "y": round(ly - Z * k * (Tp + Zc * fy), 1)}
    ZOOM = zoom()
    hide("#t1, #nb, #cur" + ("" if PAIR else ", #dv") + (", #tag" if TH["tag"] else "") + (", #sel" if TH["sel"] else ""), S[1], 0.1); st("#cam", {"--dx": 1100}, S[1])
    if PAIR:
        st("#pv", {"opacity": 0}, S[1]); st("#cc", {"opacity": 1}, S[1])
    ft("#cam", FLAT, ZOOM, S[1], 0.5, "power3.inOut"); ev(S[1], "whoosh", "pay:zoom")
    ft("#cc", {"--cl": 2400}, {"--cl": 876}, S[1], 0.5, "power3.inOut")
    a0 = max(T("v1") - 0.1, S[2] + 0.2)
    tp = max(T("p") - 0.05, S[1] + 0.45); ts = max(T("s") - 0.1, tp + 0.3); hold = max(S[2] + 0.1, a0 - 0.25)
    show("#t2a", tp, "pop"); show("#t2b", ts, "pop")
    # --- scene 3: the fix. Step 1 in the close-up, the camera pulls back, step 2 (if there is one) in the wide shot.
    hide("#t2", hold - 0.12, 0.12); show("#ch", S[2] + 0.05); show("#t3", hold + 0.03)
    p0 = min(max((T("pull") or 0) - 0.25, a0 + 0.8) if T("pull") else max(T("/v1") + 0.65, a0 + 0.9), S[3] - 0.85)
    a1 = max(min(T("/v1") + 0.5, p0 + 0.3), a0 + 0.4)
    if S[2] - ts > 0.6:
        ft("#cam", ZOOM, zoom(1.14), ts, 0.18, "power2.out"); ft("#cam", zoom(1.14), zoom(1.2), ts + 0.18, S[2] - ts - 0.18, "none")
        rd = min(0.22, p0 - S[2] - 0.02)
        ft("#cam", zoom(1.2), ZOOM, S[2], rd, "power2.inOut") if rd > 0.05 else st("#cam", ZOOM, S[2])
    if SW:
        ft("#Ain", {"--k": 0}, {"--k": 1}, a0, a1 - a0, "power2.inOut")
        mid = (a0 + a1) / 2 - 0.12
        ft("#lvB", {"opacity": 1}, {"opacity": 0}, mid, 0.24, "none"); ft("#lvA", {"opacity": 0}, {"opacity": 1}, mid, 0.24, "none")
    else:
        ft("#Ain", {"--" + VARS[0]["id"]: VARS[0]["from"]}, {"--" + VARS[0]["id"]: VARS[0]["to"]}, a0, a1 - a0, "power2.inOut")
    ev(a0, "pop", "pop:step1")
    hide("#t3", p0, 0.12)
    ft("#cam", ZOOM, FLAT, p0, 0.8, "power3.inOut"); ev(p0, "whoosh", "pay:back")
    ft("#cc", {"--cl": 876}, {"--cl": 2400}, p0, 0.8, "power3.inOut")
    show("#t4", p0 + 0.8, y=0); rise("#t4", p0 + 0.8)   # after the camera is back: during the move the component passes under the title
    TH["tag"] and ft("#tag", {"opacity": 0}, {"opacity": 1}, p0 + 0.8, 0.2, "none")
    TH["sel"] and ft("#sel", {"opacity": 0}, {"opacity": 1}, p0 + 0.8, 0.2, "none")
    if two:
        b0 = max(T("v2") - 0.1, p0 + 0.3); b1 = max(min(T("/v2") + 0.6, S[3] + 0.1), b0 + 0.4)
        ft("#Ain", {"--" + VARS[1]["id"]: VARS[1]["from"]}, {"--" + VARS[1]["id"]: VARS[1]["to"]}, b0, b1 - b0, "power2.inOut"); ev(b0, "pop", "pop:step2")
    # --- scene 4: the fixed component. Slow push-in, the value chips turn to the "right" colour with a small punch,
    #     then (if there is time) a blink back to the wrong state and forward again: the difference, seen once more.
    now = max(T("now", S[3] + 0.08), p0 + 1.0)
    hide("#t4", now - 0.12, 0.1); show("#t5", now, y=0); rise("#t5", now)
    lift = max(T("ok") - 0.1, now + 0.2)
    ft("#Ain", {"--ok": 0}, {"--ok": 1}, lift, 0.3, "none"); ev(lift, "bell", "bell:lift")
    punch("#cc", lift)
    ft("#cam", FLAT, around(1.07), max(S[3], p0 + 0.82), S[4] - max(S[3], p0 + 0.82), "none")
    bk = round(lift + 0.5, 3) if S[4] - lift >= 1.15 and (not two or lift + 0.5 > b1 + 0.1) else None
    if bk:
        for t0, (va, vb) in ((bk, (1, 0)), (bk + 0.36, (0, 1))):   # (to the wrong state, back to the fix)
            if SW:
                ft("#Ain", {"--k": va}, {"--k": vb}, t0, 0.12, "power2.inOut"); ft("#lvA", {"opacity": va}, {"opacity": vb}, t0, 0.1, "none"); ft("#lvB", {"opacity": vb}, {"opacity": va}, t0, 0.1, "none")
            else:
                for v in VARS:
                    x = (v["from"], v["to"])
                    ft("#Ain", {"--" + v["id"]: x[va]}, {"--" + v["id"]: x[vb]}, t0, 0.14, "power2.inOut")
            ft("#Ain", {"--ok": va}, {"--ok": vb}, t0, 0.12, "none")
        ev(bk, "tap", "tap:before"); ev(bk + 0.36, "pop", "pop:after")
    # --- scene 5: a wall of the component. Every tile starts wrong and gets the fix in a wave.
    wpad = 20 if TH["stage"] else 0   # dark looks: every tile stands on its own light board
    wz = (412.5 - 2 * wpad) / R["w"]
    rows = max(4, math.ceil(2400 / (R["h"] * wz + 2 * wpad + 44)))
    NW = 4 * rows
    st("#Ain", {"opacity": 0}, S[4]); ev(S[4] - 0.02, "whoosh", "pay:wall")
    st("#wall", {"transformPerspective": 2400, "rotationX": 44, "rotationZ": -14, "scale": 0.9}, 0)
    ft("#wall", {"y": 90}, {"y": -30}, S[4], S[5] - S[4], "none")
    show("#tw", S[4] + 0.03, y=0); rise("#tw", S[4] + 0.03)
    w0, sg = S[4] + 0.3, round(0.46 / (NW - 1), 4)
    if SW:
        js.append(f'tl.fromTo(".wb", {{opacity: 1}}, {{opacity: 0, duration: 0.3, ease: "none", stagger: {sg}, immediateRender: false}}, {round(w0, 3)});')
        js.append(f'tl.fromTo(".wa", {{opacity: 0}}, {{opacity: 1, duration: 0.3, ease: "none", stagger: {sg}, immediateRender: false}}, {round(w0, 3)});')
    else:
        a = ", ".join(f'"--{v["id"]}": {v["from"]}' for v in VARS); b = ", ".join(f'"--{v["id"]}": {v["to"]}' for v in VARS)
        js.append(f'tl.fromTo(".wz", {{{a}}}, {{{b}, duration: 0.4, ease: "power2.inOut", stagger: {sg}, immediateRender: false}}, {round(w0, 3)});')
    ev(w0, "pop", "pop:wave"); ev(w0 + 0.75, "bell", "bell:wave")
    wc = round(w0 + 0.95, 3) if S[5] - (w0 + 0.95) >= 0.5 else None   # second shot: the same wall from the other side, closer
    if wc:
        st("#wall", {"rotationZ": 14, "scale": 1.12}, wc); ev(wc, "whoosh", "pay:angle")
    # --- scene 6: the line of CSS
    code = R["code"]; nh = sum(l.count("[[") for l in code["lines"]); chips = code.get("chips", [])
    ev(S[5] - 0.02, "whoosh", "pay:code"); show("#tk", S[5] + 0.03, y=0); rise("#tk", S[5] + 0.03)
    ft("#kc", {"opacity": 0, "y": 40, "scale": 0.96}, {"opacity": 1, "y": 0, "scale": 1}, S[5], 0.35, "back.out(1.6)")
    h0 = max(T("hl") - 0.1, S[5] + 0.3)
    for i in range(max(nh, len(chips))):
        i < nh and ft(f"#h{i + 1}", {"backgroundColor": styles.rgba(TH["hi"], 0), "color": TH["card_ink"]}, {"backgroundColor": TH["hi"], "color": TH["hi_ink"]}, h0 + i * 0.2, 0.2)
        i < len(chips) and pop(f"#g{i + 1}", h0 + i * 0.2)
    sv = min(max(T("save") + 0.25, h0 + 0.2 * max(nh, len(chips)) + 0.1), S[6] - 0.6)
    pop("#sv", sv, "bell")
    kp = max(h0, S[5] + 0.4)
    if sv - kp > 0.5:   # the card leans in while the line lights up
        ft("#kc", {"scale": 1}, {"scale": 1.05}, kp, 0.16, "power2.out"); ft("#kc", {"scale": 1.05}, {"scale": 1}, sv - 0.2, 0.2, "power2.inOut")
    # --- scene 7: the ask, on the first scene's layout (the last frame = the first frame, so the reel loops)
    ev(S[6] - 0.02, "whoosh", "pay:out")
    reset = {"opacity": 1, "--ok": 0, **({"--k": 0} if SW else {"--" + v["id"]: v["from"] for v in VARS})}
    st("#Ain", reset, S[6])
    SW and st("#lvB", {"opacity": 1}, S[6]); SW and st("#lvA", {"opacity": 0}, S[6])
    st("#nb, #cur" + ("" if PAIR else ", #dv"), {"opacity": 1}, S[6]); st("#ch, #t5", {"opacity": 0}, S[6])
    show("#t7", S[6] + 0.03, y=0); rise("#t7", S[6] + 0.03)
    g1 = S[6] + 0.3
    q = min(1.0, (END - 0.12 - g1) / 2.45)   # the moves must end before the reel does
    q >= 0.5 or die("the last voice line is too short for the ask scene")
    ev(g1, "tap", "tap:grab2")
    if PAIR:
        st("#cam", {**FLAT, "--dx": 1100}, S[6]); st("#cc", {"opacity": 0}, S[6]); st("#pv", {"opacity": 1}, S[6])
        st("#pL", {"scale": 1, "opacity": 1}, S[6]); st("#pR", {"scale": 1}, S[6]); st("#nB", {"scale": 1, "opacity": 1}, S[6]); st("#nA", {"scale": 1}, S[6]); st("#cur", ONL, S[6])
        ft("#cur", ONL, ONR, g1, 0.45 * q, "power3.inOut")
        ft("#pL", {"scale": 1, "opacity": 1}, DIM, g1 + 0.2 * q, 0.3 * q); ft("#nB", {"scale": 1, "opacity": 1}, DIMN, g1 + 0.2 * q, 0.3 * q)
        ft("#pR", {"scale": 1}, {"scale": 1.06}, g1 + 0.3 * q, 0.35 * q, "back.out(2.2)"); ft("#nA", {"scale": 1}, {"scale": 1.18}, g1 + 0.3 * q, 0.35 * q, "back.out(2.2)")
        t2 = g1 + 1.4 * q   # and back: both copies as in the first frame
        ft("#cur", ONR, HOME, t2, 0.6 * q, "power2.inOut")
        ft("#pL", DIM, {"scale": 1, "opacity": 1}, t2 + 0.1 * q, 0.4 * q); ft("#nB", DIMN, {"scale": 1, "opacity": 1}, t2 + 0.1 * q, 0.4 * q)
        ft("#pR", {"scale": 1.06}, {"scale": 1}, t2 + 0.1 * q, 0.4 * q); ft("#nA", {"scale": 1.18}, {"scale": 1}, t2 + 0.1 * q, 0.4 * q)
    else:
        st("#cam", {**FLAT, "--dx": x0}, S[6]); st("#cur", {"x": x0 - 6}, S[6]); st("#nB", {"scale": kk(x0)}, S[6]); st("#nA", {"scale": kk(xL + xR - x0)}, S[6])
        ft("#cam", FLAT, around(1.06), S[6], END - S[6], "none")   # ends where the first frame starts
        d2, d3 = round(540 - 0.36 * SWd), round(540 + 0.3 * SWd)
        if RF:
            drag(xR, xL, g1, 0.85 * q); drag(xL, xR, g1 + 1.45 * q, 0.95 * q)
        else:
            drag(540, d2, g1, 0.85 * q); drag(d2, d3, g1 + 0.9 * q, 0.95 * q); drag(d3, 540, g1 + 1.9 * q, 0.55 * q)

    # ---------- captions: one pill, the words light up as they are said ----------
    def chunks(ws, lim=30):
        """split a sentence into pill-sized pieces: at a comma if there is one near the middle, else at the most even word break"""
        if len(" ".join(ws)) <= lim or len(ws) < 2:
            return [ws]
        cuts = range(1, len(ws))
        cost = lambda c: max(len(" ".join(ws[:c])), len(" ".join(ws[c:]))) - (6 if ws[c - 1].endswith(",") else 0)
        c = min(cuts, key=cost)
        return chunks(ws[:c], lim) + chunks(ws[c:], lim)
    flat = []
    for i, (ws, _) in enumerate(TK):
        sent, j0 = [], 0
        for j, w in enumerate(ws):
            if w[-1] in ".?!" or j == len(ws) - 1:
                sent.append((j0, ws[j0:j + 1])); j0 = j + 1
        for j0, sw in sent:
            for ch in chunks(sw):
                flat.append([("REPO" + w[4:] if w.lower().startswith("repo") else w, round(VO_AT + WD[off[i] + j0 + n][1], 3)) for n, w in enumerate(ch)]); j0 += len(ch)
    caps = []
    for k, item in enumerate(flat):
        t1 = flat[k + 1][0][1] - 0.06 if k + 1 < len(flat) else None
        k and st(f"#cp{k}", {"opacity": 1}, item[0][1] - 0.06)
        t1 and st(f"#cp{k}", {"opacity": 0}, t1)
        for n, (dw, t) in enumerate(item):
            st(f"#cw{k}_{n}", {"color": TH["hi_ink"], "backgroundColor": TH["hi"]}, t)
            n + 1 < len(item) and st(f"#cw{k}_{n}", {"backgroundColor": styles.rgba(TH["hi"], 0), "color": TH["spoken"]}, item[n + 1][1])
        caps.append(f'<div class="cap" id="cp{k}"{"" if k else " style=\"opacity:1\""}><div class="cpi">' + "".join(f'<span id="cw{k}_{n}">{H.escape(dw)}</span>' for n, (dw, _) in enumerate(item)) + '</div></div>')

    # ---------- markup ----------
    for f in set(re.findall(r"assets/img/[\w.-]+", R["css"] + R["html"] + "".join(R["wall"]))):
        os.path.exists(os.path.join(ROOT, f)) or die(f"{f} is missing (copy it from assets/broll/pexels/)")
    ign = lambda h: re.sub(r"<([a-zA-Z][\w-]*)", r"<\1 data-layout-ignore", h)   # the checker must not judge the demo component's own text
    COMP = ign(R["html"])
    def odo(entries, expr):
        return f'<span class="odo" data-layout-ignore style="--o: ({expr})"><span data-layout-ignore>' + "".join(f"<b data-layout-ignore>{H.escape(str(e))}</b>" for e in entries) + "</span></span>"
    def entries(v):
        step = abs(v.get("step", 1)) * (1 if v["to"] > v["from"] else -1)
        n = round((v["to"] - v["from"]) / step)
        0 < n <= 60 and abs(v["from"] + n * step - v["to"]) < 1e-9 or die(f"var {v['id']}: from/to/step give {n} steps (need 1-60 whole steps); set 'step'")
        dec = max(len(str(x).split(".")[1]) if "." in str(x) else 0 for x in (v["from"], v["to"], step))
        return [f'{v["from"] + i * step:.{dec}f}{v.get("unit", "")}' for i in range(n + 1)], f'(var(--{v["id"]}) - {v["from"]}) / {step}'
    chipd = [(SW["name"], [SW["from"], SW["to"]], "var(--k)")] if SW else [(v["name"], *entries(v)) for v in VARS]
    cfs = min(46, int(380 / (0.56 * max(len(n) + max(len(str(e)) for e in es) + 4 for n, es, _ in chipd)))) if two else min(46, int(760 / (0.56 * (len(chipd[0][0]) + max(len(str(e)) for e in chipd[0][1]) + 4))))
    CHIPS = "".join(f'<div class="chip" id="c{i + 1}"><span>{H.escape(n)}</span><span class="v">{odo(es, ex)}</span></div>' for i, (n, es, ex) in enumerate(chipd))
    def nl(i, text):
        m = re.search(r"[!+]([^!+]+)[!+]", text)
        est = 84 * 0.56 * len(m.group(1) if m else "") + 42 * 0.5 * (len(plain(text)) - len(m.group(1) if m else "")) + 12
        k = min(1.0, 330 / est)
        return f'<div class="nl" id="{i}" style="font-size:{round(42 * k)}px"><span style="font-size:{round(84 * k)}px;font-weight:850;letter-spacing:-0.05em">{mk(m.group(0)) if m else ""}</span>{H.escape(text[m.end():].strip() if m else text)}</div>'
    AB = '<svg viewBox="0 0 256 256"><g transform="translate(128 128) scale(0.68) translate(-128 -128)"><g transform="translate(128 126) scale(0.86) translate(-147.5 -128)"><path fill="#1f4d12" fill-rule="evenodd" d="M38 216 L140 40 H172 V216 H140 V182 H93.7 L74 216 Z M140 102.1 V160 H106.5 Z"/><path fill="#7cc552" fill-rule="evenodd" d="M172 40 H190 A42 42 0 0 1 190 124 H172 Z M172 70 V94 H190 A12 12 0 0 0 190 70 Z"/><path fill="#7cc552" fill-rule="evenodd" d="M172 94 H196 A61 61 0 0 1 196 216 H172 Z M172 124 V186 H196 A31 31 0 0 0 196 124 Z"/></g></g></svg>'
    CHEV = '<svg viewBox="0 0 24 24"><path d="M9 6l-5 6 5 6M15 6l5 6-5 6" fill="none" stroke="#14140f" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    CUR = '<svg id="cur" viewBox="0 0 28 28"><path d="M5 3v19l5-4.6 3.4 7.6 3.2-1.4-3.4-7.5 6.8-.3z" fill="#14140f" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/></svg>'
    UP = f'<svg class="ar" viewBox="0 0 40 64"><path d="M20 62V8M6 22L20 6l14 16" fill="none" stroke="{TH["bad"]}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    BMK = f'<svg viewBox="0 0 24 24"><path d="M6 3h12v18l-6-4.5L6 21z" fill="{TH["bmk"]}"/></svg>'
    ATTR = 'data-track-index="1" data-track-kind="graphics" data-layout-allow-overlap data-layout-allow-overflow'
    def clip(i, a, b, inner, attr=ATTR):
        return f'<div id="{i}" class="scene clip" data-start="{a}" data-duration="{round(b - a, 4)}" {attr}>{inner}</div>'
    live = (f'<div class="slot stk"><div class="cw zc b4" id="lvB">{COMP}</div><div class="cw zc fx" id="lvA">{COMP}</div></div>' if SW
            else f'<div class="slot"><div class="cw zc b4">{COMP}</div></div>')
    WALL = [ign(R["wall"][(i * 5 + 3) % len(R["wall"])]) for i in range(NW)]
    tile = (lambda h: f'<div class="wt"><div class="cw wz stk"><div class="b4 wb">{h}</div><div class="fx wa">{h}</div></div></div>') if SW else (lambda h: f'<div class="wt"><div class="cw wz b4">{h}</div></div>')
    prop = re.match(r"\s*([a-z-]+)\s*:", code["lines"][0])
    tagtx = H.escape(R.get("tag") or ("CSS · " + prop.group(1) if prop else "1 line of CSS"))   # the small line above the title (side-by-side looks)
    TAG = (f'<div id="tag"><span>{tagtx}</span></div>' if TH["vs"] else f'<div id="tag"><i></i>{tagtx}</div>') if TH["tag"] else ""
    PV = ""
    if PAIR:
        pc = lambda c: f'<div class="pslot"><div class="cw zp {c}">{COMP}</div></div>'
        PV = (f'<div id="pv"><div class="pt" id="pL"><div class="pk" data-layout-ignore>Before</div>{pc("b4")}</div><div class="pt" id="pR"><div class="pk" data-layout-ignore>After</div>{pc("fx")}</div>'
              + ('<div id="vs" data-layout-ignore>VS</div>' if TH["vs"] else "") + "</div>")
    ABD = f'<div id="ab" style="left:{BOARD[0]}px;top:{BOARD[1]}px;width:{BOARD[2]}px;height:{BOARD[3]}px"></div>' if BOARD else ""
    SEL = (f'<div id="sel" style="left:{L - 10}px;top:{Tp - 10}px;width:{SWd + 20}px;height:{SHt + 20}px"><i></i><i></i><i></i><i></i><span data-layout-ignore>{R["w"]} × {R["h"]}</span></div>' if TH["sel"] else "")
    ccs = ' style="opacity:0"' if PAIR else ""
    pb = R["problem"]; fxl = R["fix"]
    bfs, sfs = fit([pb[0]], 110, 0.5), fit([pb[1]], 64, 0.46)
    t3fs = fit([fxl[0]], 110, 0.5)
    hk = [0]
    def codeline(l):
        def rep(m):
            hk[0] += 1
            return f'<span class="hl" id="h{hk[0]}">{m.group(1)}</span>'
        return "<code>" + re.sub(r"\]\]</span>;|</span>;", '</span><span class="sc">;</span>', re.sub(r"\[\[(.+?)\]\]", rep, H.escape(l, quote=False))) + "</code>"
    clines = [code["sel"] + " {"] + ["  " + l for l in code["lines"]] + ["}"]
    len(clines) <= 6 or die("the code card holds at most 4 lines between the braces")
    kfs = min(42, int(730 / (0.6 * max(len(re.sub(r"\[\[|\]\]", "", l)) for l in clines))))
    kfs >= 28 or die("a code line is too long (max about 43 characters)")
    klh = round(kfs * 1.62); kh = 76 + len(clines) * klh
    gfs = min(38, int((810 - 18 * (len(chips) - 1)) / max(len(chips), 1) / (0.56 * max([len(c) for c in chips] + [1]) + 1.2))) if chips else 38
    scenes = [
        clip("A", 0, END, '<div id="Ain">' + PV
            + f'<div id="cc"{ccs}><div id="cam">{ABD}<div class="ly" id="la"><div class="slot"><div class="cw zc fx">{COMP}</div></div></div>'
            f'<div class="ly" id="lb">{live}</div>{SEL}'
            + ("" if PAIR else f'<div id="dv"><i></i><b>{CHEV}</b></div>') + '</div></div>'
            + TAG + tt("t1", R["title"])
            + f'<div class="lz" id="t2"><div id="t2a">{UP}<div class="big" style="font-size:{bfs}px;line-height:{round(bfs * 1.08)}px">{mk(pb[0])}</div></div><div class="sub" id="t2b" style="font-size:{sfs}px;line-height:{round(sfs * 1.3)}px">{mk(pb[1])}</div></div>'
            + f'<div class="lz" id="t3"><div class="big" style="font-size:{t3fs}px;line-height:{round(t3fs * 1.08)}px">{mk(fxl[0])}</div></div>'
            + tt("t4", (plain(fxl[0]) + "|" + fxl[1]) if two else fxl[0]) + tt("t5", R["result"])
            + f'<div class="tt" id="t7"><div>Comment <b class="repo">REPO</b></div><div class="s7"><span id="lg">{AB}</span>I\'ll send you the demo. Free.</div></div>'
            + f'<div id="nb">{nl("nB", R["labels"][0])}{nl("nA", R["labels"][1])}</div>'
            + f'<div id="ch" style="font-size:{cfs}px">{CHIPS}</div>' + CUR + '</div>'),
        clip("W", S[4], S[5], '<div id="wm"><div id="wall">' + "".join(tile(h) for h in WALL) + '</div></div>' + tt("tw", R["wall_title"])),
        clip("K", S[5], S[6], tt("tk", code.get("title", "+1 line+ of CSS."), "tt one")
            + f'<div class="code" id="kc" style="font-size:{kfs}px;line-height:{klh}px">' + "".join(codeline(l) for l in clines) + '</div>'
            + f'<div id="lg3" style="top:{640 + kh + 52}px;font-size:{gfs}px">' + "".join(f'<span class="lc" id="g{i + 1}">{H.escape(c)}</span>' for i, c in enumerate(chips)) + '</div>'
            + f'<div id="sv" style="top:{640 + kh + (178 if chips else 60)}px">{BMK}Save it</div>'),
        clip("CP", 0, END, "".join(caps), 'data-track-index="3" data-track-kind="captions" data-layout-allow-overlap data-layout-allow-overflow'),
    ]
    640 + kh + (178 if chips else 60) + 100 <= 1372 or die("the code card is too tall: fewer lines or no chips")
    v0 = "".join(f"--{v['id']}: {v['from']}; " for v in VARS); v1 = "".join(f"--{v['id']}: {v['to']}; " for v in VARS)
    CSS = open(os.path.join(KIT, "reel.css")).read()
    pv = (PTT, PTH, round((393 - PW) / 2, 1), PW, PH, Zp, round(PTT + PTH / 2 - 38, 1)) if PAIR else (0,) * 7
    for k, v in (("__V0__", v0), ("__V1__", v1), ("__L__", L), ("__T__", Tp), ("__SW__", SWd), ("__SH__", SHt), ("__ZC__", Zc), ("__W__", R["w"]),
                 ("__DVT__", Tp - 22), ("__DVH__", SHt + 44), ("__DVB__", round((SHt + 44) / 2 - 42, 1)), ("__WZ__", round(wz, 4)),
                 ("__PG__", TH["pg"]), ("__BG__", TH["bg"]), ("__TV__", TH["vars"]), ("__CV__", TH["comp"]), ("__LOOK__", TH["css"]), ("__WP__", wpad), ("__WBG__", "var(--c-stage)" if wpad else "none"),
                 ("__PTT__", pv[0]), ("__PTH__", pv[1]), ("__PSL__", pv[2]), ("__PSW__", pv[3]), ("__PSH__", pv[4]), ("__ZP__", pv[5]), ("__VST__", pv[6])):
        CSS = CSS.replace(k, str(v))
    reel = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>{CSS}
/* ---- the component: real CSS at 1x ---- */
{R["css"]}</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920" data-layout-allow-overlap>
<audio id="music" src="assets/soundtrack.wav" data-start="0" data-duration="{END}"></audio>
<div class="bg" id="bg"></div><div class="bl" id="bl1"></div><div class="bl" id="bl2"></div>
{chr(10).join(scenes)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
window.__timelines = window.__timelines || {{}};
window.__timelines["main"] = tl;
</script>
</body>
</html>
"""
    open(os.path.join(ROOT, "index.html"), "w").write(reel)
    demo(R, clines)

    # ---------- cues + sound design ----------
    cues = {"_doc": f"AlanBuild post {R['n']} cues ({FPS} fps), generated by _kit/kit.py", "fps": FPS, "bpm": M["bpm"], "total": round(END * FPS),
            "acts": {"stage": {"from": 0, "dur": round(S[6] * FPS)}, "outro": {"from": round(S[6] * FPS), "dur": round(END * FPS) - round(S[6] * FPS)}},
            "cue": {"drop": 0.0, "logo": round(S[6] * FPS)},
            "events": [{"f": round(t * FPS), "kind": k, "weight": 0.6, "id": i} for t, k, i in sorted(events)]}
    os.makedirs(os.path.join(ROOT, "out/qa"), exist_ok=True)
    json.dump(cues, open(os.path.join(ROOT, "out/cues.json"), "w"), indent=1)
    d = json.load(open(os.path.join(KIT, "sounddesign.tpl.json")))
    d["_doc"] = f"AlanBuild post {R['n']} ({R['slug']}), look {TH['style']}/{TH['palette']}. Clone voice (eleven_v4 through the ElevenLabs connector), one uncut take. Bed {R['music']} ({M['bpm']} BPM, {M['key']}), played once from {M['from']} s."
    d["duration"] = END
    d["samples"]["lg.chime"].update(pitch=M["chime"], _about=f"chime tuned to the root of the bed's key ({M['key']})")
    d["music"] = {"file": "audio/assets/music/bed.wav", "src_bpm": M["bpm"], "target_bpm": M["bpm"], "stretch": "none", "gain_db": 0.0,
                  "segments": [{"label": "body", "src_from": M["from"], "src_to": round(M["from"] + END, 3), "at": 0.0, "fade_in": 0.01, "fade_out": 0.3}]}
    d["buses"]["music"]["auto"] = [[0, -10], [END - 0.8, -10], [END, -18]]   # under the voice, short fade at the end
    d["buses"]["sfx"]["gain_db"] = -6.0
    json.dump([("audio/vo/take.wav", VO_AT)], open(os.path.join(ROOT, "out/vo_place.json"), "w"))   # the voice: one piece, never cut
    json.dump(d, open(os.path.join(ROOT, "audio/sounddesign.json"), "w"), indent=1)
    snap = sorted({0.1, round(f0 + fd + 0.1, 2), round(ts + 0.5, 2), round(a1 + 0.05, 2), round(p0 + 0.95, 2), round(lift + 0.5, 2),
                   round(w0 - 0.2, 2), round(S[5] - 0.25, 2), round(sv + 0.5, 2), round(g1 + 1.0, 2)} | ({round(S[3] + 0.15, 2)} if two else set()) | ({round(wc + 0.3, 2)} if wc else set()))[:12]
    json.dump({"end": END, "scenes": S, "snap": snap, "look": {"style": TH["style"], "palette": TH["palette"]}, "draft": DRAFT, "shots": {"blink": bk, "wall_angle": wc}, "music": M, "zoom": Zc, "slot": [L, Tp, SWd, SHt], "captions": [" ".join(w for w, _ in c) for c in flat],
               "times": {"fix": f0, "problem": tp, "sub": ts, "step1": [round(a0, 2), round(a1, 2)], "pull_back": round(p0, 2), "result": round(now, 2), "green": round(lift, 2), "wave": round(w0, 2), "code_hl": round(h0, 2), "save": round(sv, 2)}},
              open(os.path.join(ROOT, "out/build.json"), "w"), indent=1)
    print(f"look: {TH['style']} / {TH['palette']}" + ("  (DRAFT: estimated word times, no voice)" if DRAFT else ""))
    print(f"ok: {END}s, scene starts {S}, {len(events)} cues, {len(flat)} caption groups, zoom {Zc}, music from {M['from']} s ({M['bpm']} BPM, {M['key']})")
    print("frames to look at:", ",".join(str(x) for x in snap))

def demo(R, clines):
    """repo demo: the same component with Before / After buttons and one slider per number. ?selftest checks that the CSS really changes."""
    VARS, SW, ck = R.get("vars", []), R.get("swap"), R["check"]
    grad = "linear-gradient(135deg, #ffd9b8, #ff9d9d 55%, #8fd3b4)"
    def ph(m):
        """a real <img> keeps its real pixel size in the demo, as a drawn placeholder (the stock photos are not ours to publish)"""
        try:
            w, h = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", os.path.join(ROOT, m.group(1))], capture_output=True, text=True).stdout.strip().split(",")[:2])
        except Exception:
            w, h = 600, 400
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffd9b8"/><stop offset=".55" stop-color="#ff9d9d"/><stop offset="1" stop-color="#8fd3b4"/></linearGradient></defs>'
               f'<rect width="{w}" height="{h}" fill="url(#g)"/><circle cx="{w / 2}" cy="{h / 2}" r="{min(w, h) * 0.3}" fill="#fff" fill-opacity=".85"/><rect x="{w * 0.06}" y="{h * 0.06}" width="{min(w, h) * 0.16}" height="{min(w, h) * 0.16}" fill="#1f4d12"/></svg>')
        return 'src="data:image/svg+xml,' + urllib.parse.quote(svg) + '"'
    noimg = lambda s: re.sub(r"""src=["'](assets/img/[\w.-]+)["']""", ph, re.sub(r"url\(['\"]?assets/img/[\w.-]+['\"]?\)", grad, s))
    code = H.escape("\n".join(re.sub(r"\[\[|\]\]", "", l) for l in clines))
    sl = "".join(f'<label>{H.escape(v["name"])} <input type="range" id="s_{v["id"]}" min="{min(v["from"], v["to"]) - (0 if min(v["from"], v["to"]) <= 0 else 0)}" max="{max(v["from"], v["to"]) * 1.5:g}" step="{abs(v.get("step", 1))}" value="{v["from"]}"><output id="o_{v["id"]}"></output></label>' for v in VARS)
    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{H.escape(plain(R["title"]).replace("|", " "))} | AlanBuild</title>
<style>
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{ min-height: 100vh; background: #f4f4ef; color: #14140f; font: 16px/1.5 -apple-system, "SF Pro Text", "Segoe UI", system-ui, sans-serif; display: grid; place-items: center; padding: 32px 16px; }}
main {{ width: min(100%, 560px); display: grid; gap: 22px; justify-items: center; }}
h1 {{ font-size: 28px; line-height: 1.15; letter-spacing: -0.03em; text-align: center; }}
.stage {{ width: 100%; min-height: {round(R["h"] * 1.4) + 80}px; display: grid; place-items: center; }}
.cw {{ width: {R["w"]}px; zoom: 1.4; {TH["comp"]}--pg: #f4f4ef; {"".join(f"--{v['id']}: {v['from']}; " for v in VARS)}}}
.row {{ display: flex; gap: 10px; }}
.row button {{ font: inherit; font-weight: 650; padding: 10px 22px; border-radius: 999px; border: 2px solid #14140f; background: #fff; color: #14140f; cursor: pointer; }}
.row button[aria-pressed="true"] {{ background: #1f4d12; border-color: #1f4d12; color: #fff; }}
.sl {{ width: 100%; display: grid; gap: 10px; }}
.sl label {{ display: grid; grid-template-columns: 110px 1fr 70px; align-items: center; gap: 12px; font-weight: 650; }}
.sl input {{ width: 100%; accent-color: #1f4d12; }}
.sl output {{ text-align: right; font-variant-numeric: tabular-nums; }}
pre {{ width: 100%; overflow-x: auto; background: #10120e; color: #e9f5df; border-radius: 16px; padding: 18px 20px; font: 14px/1.6 ui-monospace, "SF Mono", Menlo, monospace; }}
p {{ color: #5b5f56; text-align: center; font-size: 14px; }}
/* ---- the component ---- */
{noimg(R["css"])}
</style>
</head>
<body>
<main>
<h1>{H.escape(plain(R["title"]).replace("|", " "))}</h1>
<div class="stage"><div class="cw b4" id="live">{noimg(R["html"])}</div></div>
<div class="row"><button id="bB" aria-pressed="true">Before</button><button id="bA" aria-pressed="false">After</button></div>
<div class="sl">{sl}</div>
<pre id="code">{code}</pre>
<p>{H.escape(R.get("note", "Plain HTML and CSS. Open it in any browser."))}</p>
<pre id="selftest" hidden></pre>
</main>
<script>
const V = {json.dumps([{k: v[k] for k in ("id", "from", "to")} | {"unit": v.get("unit", "")} for v in VARS])};
const live = document.getElementById("live"), bB = document.getElementById("bB"), bA = document.getElementById("bA");
function put(id, x) {{ live.style.setProperty("--" + id, x); const s = document.getElementById("s_" + id); s.value = x; document.getElementById("o_" + id).textContent = x + V.find(v => v.id === id).unit; }}
function state(after) {{
  live.classList.toggle("fx", after); live.classList.toggle("b4", !after);
  bA.setAttribute("aria-pressed", after); bB.setAttribute("aria-pressed", !after);
  V.forEach(v => put(v.id, after ? v.to : v.from));
}}
bB.onclick = () => state(false); bA.onclick = () => state(true);
V.forEach(v => document.getElementById("s_" + v.id).oninput = e => put(v.id, e.target.value));
state(false);
if (location.search.includes("selftest")) {{
  const el = document.querySelector({json.dumps("#live " + ck["sel"] if ck["sel"] != "&" else "#live")});
  const read = () => {json.dumps(ck["prop"])}.split(",").map(p => getComputedStyle(el, {json.dumps(ck.get("pseudo"))}).getPropertyValue(p.trim())).join(" | ") + (({json.dumps(bool(ck.get("box")))}) ? " | box " + Math.round(el.getBoundingClientRect().width) + "x" + Math.round(el.getBoundingClientRect().height) : "");
  bA.click(); const a = read(); bB.click(); const b = read();
  const t = document.getElementById("selftest"); t.hidden = false;
  t.textContent = (a !== b && a.replace(/[| ]/g, "") !== "" ? "SELFTEST OK" : "SELFTEST FAIL") + "\\nbefore: " + b + "\\nafter:  " + a;
}}
</script>
</body>
</html>
"""
    open(os.path.join(ROOT, "demo.html"), "w").write(page)

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "build"
    R = load()
    if cmd == "script":
        text = "\n".join(" ".join(ws) for ws, _ in tokens(R))
        os.makedirs(os.path.join(ROOT, "audio/vo"), exist_ok=True)
        open(os.path.join(ROOT, "audio/vo/script.txt"), "w").write(text + "\n")
        n = len(text.split())
        print(text); print(f"--- {n} words (aim for 50-66), written to audio/vo/script.txt")
    elif cmd == "draft":
        draft(R)
    elif cmd == "build":
        build(R)
    else:
        die("usage: kit.py script | draft | build")
