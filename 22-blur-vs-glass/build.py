# Post 22 "Left: CSS blur. Right: real glass.": one source of truth for the card.
# Writes index.html (reel, card at 2x), compare.html (repo demo, 1x), out/cues.json and audio/sounddesign.json.
# Run from the project folder: python3 build/build.py
import base64, io, json, os
import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BPM, FPS = 123.05, 30             # measured: earshot analyze.py --music
BEAT = 60 / BPM
SRC_FROM = 0.07                   # first beat of the music bed
CHIME_PITCH = -5.06               # semitones, chime tuned to the bed's root
import math
VO = json.load(open(os.path.join(ROOT, "audio/vo/lines.json")))   # one spoken line per scene, the last two on the code scene
assert len(VO) == 7
SCENE_BEATS = [max(4, math.ceil((v["dur"] + 0.35) / BEAT)) for v in VO[:5]]
SCENE_BEATS[4] = max(SCENE_BEATS[4], 6)   # room for the wipe
SCENE_BEATS.append(math.ceil((VO[5]["dur"] + VO[6]["dur"] + 1.6) / BEAT))
W1, H1, R1, RIM1, SCALE1 = 350, 220, 55, 42, 70   # the card at 1x

# ---------- lens map: R/G = how far to sample inward near the rim (128 = no shift) ----------
def lens_map(W, H, r, rim):
    y, x = np.mgrid[0:H, 0:W] + 0.5
    vx, vy = x - np.clip(x, r, W - r), y - np.clip(y, r, H - r)
    dist = np.hypot(vx, vy) + 1e-9
    d = r - dist
    t = np.clip(1 - d / rim, 0, 1)
    f = t * t * (3 - 2 * t) * (d >= 0)
    img = np.dstack([128 - 127 * f * vx / dist, 128 - 127 * f * vy / dist, np.full_like(x, 128)]).clip(0, 255).astype(np.uint8)
    assert np.abs(img[H // 2, W // 2].astype(int) - 128).max() <= 6 and img[1, W // 2, 1] > 200, "bad lens map"
    b = io.BytesIO()
    Image.fromarray(img).save(b, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()

def lens(u):
    W, H = round(W1 * u), round(H1 * u)
    return (f'<svg width="0" height="0" style="position:absolute" aria-hidden="true"><filter id="lens" x="0" y="0" width="{W}" height="{H}" filterUnits="userSpaceOnUse" primitiveUnits="userSpaceOnUse" color-interpolation-filters="sRGB">'
            f'<feImage href="{lens_map(W, H, R1 * u, RIM1 * u)}" x="0" y="0" width="{W}" height="{H}" result="map"/>'
            f'<feDisplacementMap in="SourceGraphic" in2="map" scale="{SCALE1 * u}" xChannelSelector="R" yChannelSelector="G"/></filter></svg>')

CARD = '<div class="card"><i class="blur"></i><i class="lens"></i><i class="rim"></i><i class="div"></i></div>'
WORDS = "<p></p>" * 19   # the words are CSS content: decoration, not text to read
BACKDROPS = [("City", ""), ("Stripes", ""), ("Pool", ""), ("Text", WORDS), ("Sunburst", "")]

CSS = r"""
@property --d { syntax: '<number>'; inherits: true; initial-value: 0.5; }
@property --t { syntax: '<number>'; inherits: true; initial-value: 0; }
/* the same card twice: only the backdrop-filter line is different */
.card { position: relative; flex: none; width: calc(350px * var(--u)); height: calc(220px * var(--u)); border-radius: calc(55px * var(--u)); box-shadow: 0 calc(14px * var(--u)) calc(30px * var(--u)) rgba(0,0,0,0.35); }
.card i { display: block; position: absolute; inset: 0; border-radius: inherit; pointer-events: none; }
.card .blur { -webkit-backdrop-filter: blur(calc(9px * var(--u))); backdrop-filter: blur(calc(9px * var(--u))); clip-path: inset(0 calc((1 - var(--d)) * 100%) 0 0); }
.card .lens { -webkit-backdrop-filter: url(#lens); backdrop-filter: url(#lens); clip-path: inset(0 0 0 calc(var(--d) * 100%)); }
.card .rim { background: rgba(255,255,255,0.10); box-shadow: inset 0 calc(1.5px * var(--u)) calc(2px * var(--u)) rgba(255,255,255,0.9), inset 0 calc(-1px * var(--u)) calc(2px * var(--u)) rgba(255,255,255,0.4), inset 0 0 0 calc(1px * var(--u)) rgba(255,255,255,0.22); }
.card .div { inset: calc(-12px * var(--u)) auto calc(-12px * var(--u)) calc(var(--d) * 100% - 1.5px * var(--u)); width: calc(3px * var(--u)); border-radius: 99px; background: #fff; box-shadow: 0 0 calc(8px * var(--u)) rgba(0,0,0,0.5); }

/* backdrops: something sharp and moving behind the card, so you can see what each filter does to it */
.bg { position: absolute; inset: 0; overflow: hidden; }
.pat { position: absolute; left: 0; right: 0; top: var(--bt); height: var(--bh); overflow: hidden; }
.g1 .pat { background: url(bg/city.jpg) center / cover; transform: scale(calc(1.06 + var(--t) * 0.08)); }
.g2 { background: #0d1030; }
.g2 .pat { background: repeating-linear-gradient(105deg, #ff5a0a calc(0px * var(--u)) calc(16px * var(--u)), #7a2cff calc(16px * var(--u)) calc(32px * var(--u)), #2f6bff calc(32px * var(--u)) calc(48px * var(--u)), #ff3d8b calc(48px * var(--u)) calc(64px * var(--u)), #19b36b calc(64px * var(--u)) calc(80px * var(--u)));
  background-size: calc(165.64px * var(--u)) 100%; background-position: calc(var(--t) * -165.64px * var(--u)) 0; }
.g3 .pat { background: url(bg/pool.jpg) center / cover; transform: scale(1.12) translateY(calc((var(--t) - 0.5) * 6%)); }
.g4 { background: #10120e; }
.g4 .pat { -webkit-mask: linear-gradient(180deg, transparent 31%, #000 37.5%, #000 64%, transparent 70%); mask: linear-gradient(180deg, transparent 31%, #000 37.5%, #000 64%, transparent 70%); }
.g4 .pat p::before { content: "Design · Build · Ship · Design · Build · Ship · Design · Build · Ship · Design · Build · Ship · Design · Build · Ship · "; }
.g4 .pat p { margin: 0; height: calc(52px * var(--u)); white-space: nowrap; font-family: var(--f); font-weight: 800; font-size: calc(40px * var(--u)); line-height: calc(52px * var(--u)); letter-spacing: -0.03em; color: #fff; transform: translateX(calc((-420px + var(--t) * 150px) * var(--u))); }
.g4 .pat p:nth-child(even) { color: #a6ef6f; transform: translateX(calc((-260px - var(--t) * 150px) * var(--u))); }
.g5 { background: #1d0a40; }
.g5 .pat::before { content: ""; position: absolute; left: 50%; top: 50%; width: calc(1200px * var(--u)); height: calc(1200px * var(--u)); margin: calc(-600px * var(--u)); border-radius: 50%;
  background: repeating-conic-gradient(#ff4fa3 0 6deg, #2a0f66 6deg 12deg, #3ad7ff 12deg 18deg, #2a0f66 18deg 24deg); transform: rotate(calc(var(--t) * 48deg)); }
"""

AB = '<svg viewBox="0 0 256 256"><g transform="translate(128 128) scale(0.68) translate(-128 -128)"><g transform="translate(128 126) scale(0.86) translate(-147.5 -128)"><path fill="#1f4d12" fill-rule="evenodd" d="M38 216 L140 40 H172 V216 H140 V182 H93.7 L74 216 Z M140 102.1 V160 H106.5 Z"/><path fill="#7cc552" fill-rule="evenodd" d="M172 40 H190 A42 42 0 0 1 190 124 H172 Z M172 70 V94 H190 A12 12 0 0 0 190 70 Z"/><path fill="#7cc552" fill-rule="evenodd" d="M172 94 H196 A61 61 0 0 1 196 216 H172 Z M172 124 V186 H196 A31 31 0 0 0 196 124 Z"/></g></g></svg>'

# ---------- timeline ----------
starts = [0.0]
for b in SCENE_BEATS:
    starts.append(round(starts[-1] + b * BEAT, 4))
END = round(starts[-1], 2)
N = len(BACKDROPS)
assert len(SCENE_BEATS) == N + 1

scenes, js, events = [], [], []
for i, (name, inner) in enumerate(BACKDROPS):
    n, s, dur = i + 1, starts[i], round(starts[i + 1] - starts[i], 4)
    last = n == N
    scenes.append(
        f'<div id="s{n}" class="scene clip" data-start="{s}" data-duration="{dur}" data-track-index="1" data-track-kind="graphics" data-layout-allow-overlap data-layout-allow-overflow>'
        f'<div class="bg g{n}"><div class="pat">{inner}</div></div><div class="scrim"></div>'
        f'<div class="title">Left: CSS blur.<br>Right: <b>real glass.</b></div><div class="sub">Same card. 5 backgrounds.</div>'
        f'<div class="lab l">CSS blur</div><div class="lab r">Real glass</div>'
        f'<div class="wrap" id="w{n}">{CARD}</div>' + ('<div class="touch" id="touch"></div>' if last else "") +
        f'<div class="count">0{n} / 0{N}<span>{name}</span></div>'
        f'<div class="ask">Comment <b>REPO</b> for the code</div></div>')
    js.append(f'tl.fromTo("#s{n}", {{"--t": 0}}, {{"--t": 1, duration: {dur}, ease: "none", immediateRender: {str(i == 0).lower()}}}, {s});')
    if i:
        js.append(f'tl.fromTo("#w{n}", {{scale: 0.9}}, {{scale: 1, duration: 0.35, ease: "back.out(2)", immediateRender: false}}, {s});')
        events.append((s, "pop", f"pop:{n}"))
    if last:  # the divider is dragged left: the whole card becomes real glass
        at, wd = round(s + 2 * BEAT, 4), round(2 * BEAT, 4)
        js.append(f'tl.fromTo("#touch", {{opacity: 0, scale: 1.5}}, {{opacity: 0.95, scale: 1, duration: 0.2, immediateRender: false}}, {round(at - 0.25, 4)});')
        js.append(f'tl.fromTo("#s{n}", {{"--d": 0.5}}, {{"--d": 0, duration: {wd}, ease: "power2.inOut", immediateRender: false}}, {at});')
        js.append(f'tl.fromTo("#touch", {{x: 0}}, {{x: -350, duration: {wd}, ease: "power2.inOut", immediateRender: false}}, {at});')
        js.append(f'tl.fromTo("#s{n} .lab.l", {{opacity: 1}}, {{opacity: 0, duration: 0.3, immediateRender: false}}, {at});')
        js.append(f'tl.to("#touch", {{opacity: 0, scale: 1.6, duration: 0.3}}, {round(at + wd, 4)});')
        events += [(at - 0.25, "tap", "tap:wipe"), (round(at + wd / 2, 4), "whoosh", "pay:wipe")]

o = starts[N]
scenes.append(
    f'<div id="out" class="scene clip" data-start="{o}" data-duration="{round(END - o, 4)}" data-track-index="1" data-track-kind="graphics" data-layout-allow-overlap>'
    f'<div id="h">Same card.<br><b>1 line</b> is different.</div>'
    f'<div class="code" id="k1"><em>CSS blur</em><code>backdrop-filter: <s>blur(18px)</s>;</code></div>'
    f'<div class="code on" id="k2"><em>Real glass</em><code>backdrop-filter: <u>url(#lens)</u>;</code></div>'
    f'<div id="note">+ 1 small SVG lens map. Chrome and Edge.</div>'
    f'<div id="cta">Comment <b>REPO</b> and I\'ll send it</div><div id="hp"><span id="lg">{AB}</span>@alan.build · free</div></div>')
T7 = round(o + 0.15 + VO[5]["dur"] + 0.3, 4)   # line 7 starts here
for sel, at, kind in (("#k1", o + 0.12, "pop"), ("#k2", o + 0.12 + 2 * BEAT, "pop"), ("#note", o + 0.12 + 3.5 * BEAT, None), ("#cta", T7, "bell"), ("#hp", T7 + 0.3, None)):
    at = round(at, 4)
    js.append(f'tl.fromTo("{sel}", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: 0.35, ease: "power3.out"}}, {at});')
    if kind:
        events.append((at, kind, f"{kind}:{sel[1:]}"))
events.append((o - 0.02, "whoosh", "pay:out"))

REEL_CSS = r"""
@font-face { font-family: "SF"; src: url('assets/fonts/SFNS.ttf') format('truetype'); font-weight: 1 1000; }
@font-face { font-family: "SFMono"; src: url('assets/fonts/SFNSMono.ttf') format('truetype'); font-weight: 1 1000; }
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1080px; height: 1920px; overflow: hidden; background: #0d1030; }
#root { position: relative; width: 100%; height: 100%; font-family: "SF"; color: #fff; --u: 2; --f: "SF"; --bt: 0px; --bh: 1920px; }
.scrim { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(8,10,8,0.88) 0, rgba(8,10,8,0.88) 600px, rgba(8,10,8,0) 720px, rgba(8,10,8,0) 1230px, rgba(8,10,8,0.88) 1340px, rgba(8,10,8,0.88) 100%); }
.scene { position: absolute; inset: 0; }
/* all text sits inside the IG text box x 135-945 / y 420-1470 */
.title { position: absolute; left: 135px; width: 810px; top: 428px; text-align: center; font-size: 76px; line-height: 1.1; font-weight: 800; letter-spacing: -0.04em; }
.title b, #h b { color: #a6ef6f; }
.sub { position: absolute; left: 135px; width: 810px; top: 604px; text-align: center; font-size: 36px; line-height: 44px; font-weight: 600; opacity: 0.85; }
.lab { position: absolute; top: 672px; width: 250px; height: 56px; border-radius: 999px; background: #10120e; border: 2px solid rgba(255,255,255,0.3); display: flex; align-items: center; justify-content: center; font-size: 29px; font-weight: 750; letter-spacing: 0.06em; text-transform: uppercase; }
.lab.l { left: 240px; }
.lab.r { left: 590px; background: #a6ef6f; color: #10120e; border-color: #a6ef6f; }
.wrap { position: absolute; left: 135px; width: 810px; top: 750px; height: 440px; display: flex; align-items: center; justify-content: center; }
.touch { position: absolute; left: 497px; top: 927px; width: 86px; height: 86px; border-radius: 50%; border: 6px solid #fff; background: rgba(255,255,255,0.35); box-shadow: 0 0 0 3px rgba(0,0,0,0.35), 0 8px 20px rgba(0,0,0,0.35); opacity: 0; }
.count { position: absolute; left: 330px; width: 420px; top: 1222px; height: 60px; border-radius: 999px; background: #10120e; border: 2px solid rgba(255,255,255,0.3); display: flex; align-items: center; justify-content: center; gap: 18px; font-size: 30px; font-weight: 750; letter-spacing: 0.12em; }
.count span { color: #a6ef6f; letter-spacing: 0.02em; }
.ask { position: absolute; left: 190px; width: 700px; top: 1356px; height: 90px; border-radius: 999px; background: #10120e; border: 2px solid rgba(255,255,255,0.28); display: flex; align-items: center; justify-content: center; gap: 12px; font-size: 40px; font-weight: 650; letter-spacing: -0.02em; }
.ask b, #cta b { color: #10120e; background: #a6ef6f; border-radius: 12px; padding: 2px 14px; font-weight: 800; letter-spacing: 0.01em; }
#out { background: linear-gradient(180deg, #0b1f10 0%, #12351b 50%, #0b1f10 100%); }
#h { position: absolute; left: 135px; width: 810px; top: 440px; text-align: center; font-size: 80px; line-height: 1.1; font-weight: 800; letter-spacing: -0.04em; }
.code { position: absolute; left: 135px; width: 810px; height: 170px; border-radius: 32px; background: rgba(255,255,255,0.07); border: 2px solid rgba(255,255,255,0.22); padding: 22px 34px; opacity: 0; }
.code em { display: block; font-style: normal; font-size: 27px; line-height: 36px; font-weight: 750; letter-spacing: 0.1em; text-transform: uppercase; opacity: 0.7; }
.code code { display: block; margin-top: 14px; font-family: "SFMono"; font-size: 40px; line-height: 56px; font-weight: 600; white-space: nowrap; }
.code s { color: #ff8f7a; }
.code u { text-decoration: none; color: #10120e; background: #a6ef6f; border-radius: 10px; padding: 2px 10px; }
.code.on { border-color: #a6ef6f; background: rgba(166,239,111,0.10); }
.code.on em { color: #a6ef6f; opacity: 1; }
#k1 { top: 660px; } #k2 { top: 856px; }
#note { position: absolute; left: 135px; width: 810px; top: 1052px; text-align: center; font-size: 34px; line-height: 44px; font-weight: 600; opacity: 0; }
#cta { position: absolute; left: 135px; width: 810px; top: 1180px; height: 110px; border-radius: 999px; background: #10120e; border: 2px solid rgba(255,255,255,0.3); display: flex; align-items: center; justify-content: center; gap: 14px; font-size: 42px; font-weight: 650; letter-spacing: -0.02em; opacity: 0; }
#hp { position: absolute; left: 135px; width: 810px; top: 1336px; height: 80px; display: flex; align-items: center; justify-content: center; gap: 18px; font-size: 44px; font-weight: 800; letter-spacing: -0.03em; color: #a6ef6f; opacity: 0; }
#lg { width: 76px; height: 76px; border-radius: 50%; background: #fbfdf8; }
#lg svg { width: 100%; height: 100%; display: block; }
"""

reel = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>{REEL_CSS}{CSS}</style>
</head>
<body>
{lens(2)}
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920" data-layout-allow-overlap>
<audio id="music" src="assets/soundtrack.wav" data-start="0" data-duration="{END}"></audio>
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

# ---------- repo demo: same card, same CSS; drag the slider, switch the background ----------
DEMO_CSS = r"""
* { margin: 0; padding: 0; box-sizing: border-box; }
body { --u: 1; --f: system-ui, sans-serif; --bt: 0px; --bh: 100%; min-height: 100vh; color: #fff; font-family: system-ui, sans-serif; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 22px; padding: 24px 16px; animation: drift 6s linear infinite alternate; }
@keyframes drift { to { --t: 1; } }
.bg { position: fixed; z-index: -1; }
h1, p, nav, label { position: relative; background: #10120e; border-radius: 999px; padding: 8px 18px; }
h1 { font-size: 24px; letter-spacing: -0.02em; }
p { font-size: 14px; }
nav { display: flex; gap: 6px; padding: 6px; flex-wrap: wrap; justify-content: center; border-radius: 22px; }
nav button { font: inherit; font-size: 14px; font-weight: 700; color: #fff; background: #2a2d26; border: 0; border-radius: 999px; padding: 8px 14px; cursor: pointer; }
nav button[aria-pressed="true"] { background: #a6ef6f; color: #10120e; }
label { display: flex; align-items: center; gap: 10px; font-size: 14px; font-weight: 700; }
input { width: 220px; accent-color: #a6ef6f; }
@media (prefers-reduced-motion: reduce) { body { animation: none; } }
"""
tabs = "".join(f'<button type="button" aria-pressed="{str(i == 0).lower()}" data-g="{i + 1}">{n}</button>' for i, (n, _) in enumerate(BACKDROPS))
demo = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>CSS blur vs real glass</title>
<!-- Left half: backdrop-filter: blur(). Right half: backdrop-filter: url(#lens), an SVG displacement map that bends what is behind the card.
     url() in backdrop-filter works in Chrome and Edge; other browsers show the right half as plain see-through.
     The lens map is sized to the card ({W1} x {H1}): change the card size and you need a new map (mkmap = lens_map() in build.py). -->
<style>{CSS}{DEMO_CSS}</style>
</head>
<body>
{lens(1)}
<div class="bg g1" id="bg"><div class="pat" id="pat"></div></div>
<h1>Left: CSS blur. Right: real glass.</h1>
{CARD}
<label>Blur <input type="range" min="0" max="1" step="0.01" value="0.5" aria-label="Divider between blur and glass" oninput="document.body.style.setProperty('--d', this.value)"> Glass</label>
<nav aria-label="Background">{tabs}</nav>
<p>Real refraction in Chrome and Edge.</p>
<script>
const inner = {json.dumps([b[1] for b in BACKDROPS])};
document.querySelectorAll("nav button").forEach(b => b.onclick = () => {{
  document.querySelectorAll("nav button").forEach(x => x.setAttribute("aria-pressed", x === b));
  bg.className = "bg g" + b.dataset.g; pat.innerHTML = inner[b.dataset.g - 1];
}});
</script>
</body>
</html>
"""
open(os.path.join(ROOT, "compare.html"), "w").write(demo)

# ---------- cues + sound design ----------
cues = {"_doc": f"AlanBuild post 22 cues ({FPS} fps), generated by build/build.py", "fps": FPS, "bpm": BPM, "total": round(END * FPS),
        "acts": {"stage": {"from": 0, "dur": round(o * FPS)}, "outro": {"from": round(o * FPS), "dur": round(END * FPS) - round(o * FPS)}},
        "cue": {"drop": 0.0, "logo": round(o * FPS)},
        "events": [{"f": round(t * FPS), "kind": k, "weight": 0.5 if k == "tap" else 0.6, "id": i} for t, k, i in sorted(events)]}
json.dump(cues, open(os.path.join(ROOT, "out/cues.json"), "w"), indent=1)

d = json.load(open(os.path.join(ROOT, "../alanbuild-21-glass-buttons/audio/sounddesign.json")))
d["_doc"] = f"AlanBuild post 22 (CSS blur vs real glass). No voice. New bed techno-22 ({BPM} BPM)."
d["duration"] = END
d["samples"]["lg.chime"].update(pitch=CHIME_PITCH, _about="chime tuned to the root of the bed")
d["music"] = {"file": "audio/assets/music/techno-22.wav", "src_bpm": BPM, "target_bpm": BPM, "stretch": "none", "gain_db": 0.0,
              "segments": [{"label": "whole bed", "src_from": SRC_FROM, "src_to": round(SRC_FROM + END, 3), "at": 0.0, "fade_in": 0.01}]}
d["buses"]["music"]["auto"] = [[0, -9], [END - 1.0, -9], [END, -20]]   # under the voice
d["buses"]["sfx"]["gain_db"] = -6.0
place = [(f"audio/vo/line{i + 1}.wav", round(starts[i] + 0.12, 3)) for i in range(5)] + [("audio/vo/line6.wav", round(o + 0.15, 3)), ("audio/vo/line7.wav", T7)]
json.dump(place, open(os.path.join(ROOT, "out/vo_place.json"), "w"))
json.dump(d, open(os.path.join(ROOT, "audio/sounddesign.json"), "w"), indent=1)
print(f"ok: {END}s, {len(events)} cues, index.html {len(reel) // 1024} KB, compare.html {len(demo) // 1024} KB")
