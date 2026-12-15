# Post 23 "8 liquid glass components": one source of truth for the 8 components.
# Writes index.html (reel, 2.25x), components.html (repo demo, 1x), out/cues.json, out/vo_place.json, audio/sounddesign.json.
# Run from the project folder: python3 build/build.py
import base64, io, json, math, os
import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BPM, FPS = 123.05, 30             # measured: earshot analyze.py --music
BEAT = 60 / BPM
LOOP_FROM, LOOP_BEATS = 13.862, 32  # the loud 8-bar body of the bed (beat grid 6.06 + k * BEAT), looped
CHIME_PITCH = -0.06              # chime f0 = G5 +6 c (measured in post 21); bed is G minor
VO = json.load(open(os.path.join(ROOT, "audio/vo/lines.json")))
assert len(VO) == 10
U = 2.25

# ---------- lens maps (same as posts 21/22): R/G = how far to sample inward near the rim, 128 = no shift ----------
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

# id: (w, h, corner radius, rim, scale) at 1x
LENSES = {"pill": (320, 80, 40, 36, 55), "dot": (84, 84, 42, 30, 40), "tab": (80, 64, 32, 28, 40), "card": (320, 200, 44, 40, 60), "dock": (340, 96, 36, 34, 50)}

def filters(u):
    out = []
    for name, (w, h, r, rim, sc) in LENSES.items():
        W, H = round(w * u), round(h * u)
        out.append(f'<filter id="l-{name}" x="0" y="0" width="{W}" height="{H}" filterUnits="userSpaceOnUse" primitiveUnits="userSpaceOnUse" color-interpolation-filters="sRGB">'
                   f'<feImage href="{lens_map(W, H, r * u, rim * u)}" x="0" y="0" width="{W}" height="{H}" result="map"/>'
                   f'<feDisplacementMap in="SourceGraphic" in2="map" scale="{sc * u}" xChannelSelector="R" yChannelSelector="G"/></filter>')
    return '<svg width="0" height="0" style="position:absolute" aria-hidden="true">' + "".join(out) + "</svg>"

# ---------- the 8 components (each animated by one number, --p) ----------
RIM = '<i class="rim"></i>'
COMPS = [  # name, background, inner HTML, how far --p goes in the demo (click cycles 0..max)
    ("Button", 1, '<i class="lens"></i><i class="fill"></i><span>Get started</span>' + RIM, 1),
    ("Switch", 3, '<i class="knob"><i class="lens"></i>' + RIM + '</i>', 1),
    ("Slider", 7, '<i class="fillbar"></i><i class="knob"><i class="lens"></i>' + RIM + '</i>', 1),
    ("Tabs", 4, '<i class="pill"><i class="lens"></i>' + RIM + '</i><span>Home</span><span>Search</span><span>Saved</span><span>Me</span>', 3),
    ("Card", 9, '<i class="lens"></i>' + RIM + '<em>Revenue</em><strong>$12.4k</strong><small>+18% this week</small>', 1),
    ("Search bar", 5, '<i class="lens"></i>' + RIM + '<b class="mag"></b><span class="q"><span>liquid glass</span></span><i class="caret"></i>', 1),
    ("Toast", 8, '<i class="lens"></i>' + RIM + '<b class="ok"></b><span>Saved to your library</span>', 1),
    ("Dock", 2, '<i class="lens"></i>' + RIM + '<b></b><b></b><b></b><b></b>', 1),
]

CSS = r"""
@property --p { syntax: '<number>'; inherits: true; initial-value: 0; }
@property --t { syntax: '<number>'; inherits: true; initial-value: 0; }
.c { position: relative; flex: none; font-family: var(--f); color: var(--ct); font-weight: 800; letter-spacing: -0.03em; white-space: nowrap; }
.c i { display: block; position: absolute; inset: 0; border-radius: inherit; font-style: normal; pointer-events: none; }
.c .rim { background: rgba(255,255,255,0.08); box-shadow: inset 0 calc(1.5px * var(--u)) calc(2px * var(--u)) rgba(255,255,255,0.95), inset 0 calc(-1px * var(--u)) calc(2px * var(--u)) rgba(255,255,255,0.4), inset 0 0 0 calc(1px * var(--u)) rgba(255,255,255,0.25); }
.c span, .c em, .c strong, .c small { position: relative; text-shadow: var(--ts); }
/* 1 Button: real glass, press = solid */
.c1 { display: flex; align-items: center; justify-content: center; width: calc(320px * var(--u)); height: calc(80px * var(--u)); border-radius: 999px; font-size: calc(31px * var(--u)); box-shadow: 0 calc(8px * var(--u)) calc(20px * var(--u)) rgba(0,0,0,0.28); transform: scale(calc(1 - 0.05 * var(--p))); }
.c1 .lens { -webkit-backdrop-filter: url(#l-pill); backdrop-filter: url(#l-pill); }
.c1 .fill { background: #4f9a2e; opacity: var(--p); }
/* 2 Switch: glass knob slides over the track */
.c2 { width: calc(200px * var(--u)); height: calc(96px * var(--u)); border-radius: 999px; background: color-mix(in srgb, #2fd06a calc(var(--p) * 100%), rgba(255,255,255,0.22)); box-shadow: inset 0 0 0 calc(1px * var(--u)) rgba(255,255,255,0.35); }
.c2 .knob, .c3 .knob { inset: auto; top: calc(6px * var(--u)); left: calc((6px + 104px * var(--p)) * var(--u)); width: calc(84px * var(--u)); height: calc(84px * var(--u)); border-radius: 50%; box-shadow: 0 calc(6px * var(--u)) calc(14px * var(--u)) rgba(0,0,0,0.3); }
.knob .lens { -webkit-backdrop-filter: url(#l-dot); backdrop-filter: url(#l-dot); }
/* 3 Slider */
.c3 { width: calc(320px * var(--u)); height: calc(16px * var(--u)); border-radius: 999px; background: rgba(255,255,255,0.3); }
.c3 .knob { top: calc(-34px * var(--u)); left: calc(236px * var(--p) * var(--u)); }
.c3 .fillbar { right: auto; width: calc((42px + 236px * var(--p)) * var(--u)); background: #fff; }
/* 4 Tabs: glass pill glides between 4 tabs */
.c4 { display: flex; padding: 0 calc(6px * var(--u)); align-items: center; width: calc(340px * var(--u)); height: calc(80px * var(--u)); border-radius: 999px; background: rgba(10,10,20,0.55); box-shadow: inset 0 0 0 calc(1px * var(--u)) rgba(255,255,255,0.25); font-size: calc(19px * var(--u)); font-weight: 700; }
.c4 span { width: calc(82px * var(--u)); text-align: center; }
.c4 .pill { inset: auto; top: calc(8px * var(--u)); left: calc((7px + 82px * var(--p)) * var(--u)); width: calc(80px * var(--u)); height: calc(64px * var(--u)); border-radius: 999px; }
.c4 .pill .lens { -webkit-backdrop-filter: url(#l-tab); backdrop-filter: url(#l-tab); }
/* tints behind the text, so it stays readable over busy backgrounds */
.c5 .rim { background: rgba(20,8,50,0.42); }
.c6 .rim, .c7 .rim { background: rgba(255,255,255,0.55); }
.c8 .rim { background: rgba(255,255,255,0.3); }
/* 5 Card */
.c5 { display: flex; flex-direction: column; justify-content: center; padding: 0 calc(34px * var(--u)); width: calc(320px * var(--u)); height: calc(200px * var(--u)); border-radius: calc(44px * var(--u)); box-shadow: 0 calc(14px * var(--u)) calc(30px * var(--u)) rgba(0,0,0,0.35); transform: translateY(calc((1 - var(--p)) * 40px * var(--u))) rotate(calc((1 - var(--p)) * -4deg)); }
.c5 .lens { -webkit-backdrop-filter: url(#l-card); backdrop-filter: url(#l-card); }
.c5 em { font-style: normal; font-size: calc(20px * var(--u)); font-weight: 700; letter-spacing: 0.02em; }
.c5 strong { font-size: calc(60px * var(--u)); line-height: 1.05; letter-spacing: -0.05em; }
.c5 small { font-size: calc(18px * var(--u)); font-weight: 700; color: #b8ff8a; }
/* 6 Search bar: types itself */
.c6 { display: flex; align-items: center; gap: calc(14px * var(--u)); padding: 0 calc(28px * var(--u)); width: calc(320px * var(--u)); height: calc(80px * var(--u)); border-radius: 999px; font-size: calc(27px * var(--u)); font-weight: 700; box-shadow: 0 calc(8px * var(--u)) calc(20px * var(--u)) rgba(0,0,0,0.22); }
.c6 .lens { -webkit-backdrop-filter: url(#l-pill); backdrop-filter: url(#l-pill); }
.c6 .mag { position: relative; flex: none; width: calc(26px * var(--u)); height: calc(26px * var(--u)); border: calc(4px * var(--u)) solid currentColor; border-radius: 50%; }
.c6 .mag::after { content: ""; position: absolute; right: calc(-9px * var(--u)); bottom: calc(-9px * var(--u)); width: calc(11px * var(--u)); height: calc(4px * var(--u)); background: currentColor; border-radius: 9px; transform: rotate(45deg); }
.c6 .q { display: block; overflow: hidden; width: calc(var(--p) * 168px * var(--u)); }
.c6 .caret { position: relative; inset: auto; width: calc(3px * var(--u)); height: calc(34px * var(--u)); margin-left: calc(-12px * var(--u)); background: currentColor; border-radius: 3px; }
/* 7 Toast: drops in from the top */
.c7 { display: flex; align-items: center; gap: calc(16px * var(--u)); padding: 0 calc(22px * var(--u)); width: calc(320px * var(--u)); height: calc(80px * var(--u)); border-radius: 999px; font-size: calc(23px * var(--u)); font-weight: 700; box-shadow: 0 calc(10px * var(--u)) calc(24px * var(--u)) rgba(0,0,0,0.3); transform: translateY(calc((1 - var(--p)) * -130px * var(--u))) scale(calc(0.8 + 0.2 * var(--p))); }
.c7 .lens { -webkit-backdrop-filter: url(#l-pill); backdrop-filter: url(#l-pill); }
.c7 .ok { position: relative; flex: none; width: calc(40px * var(--u)); height: calc(40px * var(--u)); border-radius: 50%; background: #2fd06a; }
.c7 .ok::after { content: ""; position: absolute; left: 32%; top: 22%; width: 22%; height: 40%; border: solid #fff; border-width: 0 calc(4px * var(--u)) calc(4px * var(--u)) 0; transform: rotate(45deg); }
/* 8 Dock: the hovered app grows */
.c8 { display: flex; align-items: center; gap: calc(22px * var(--u)); padding: 0 calc(14px * var(--u)); width: calc(340px * var(--u)); height: calc(96px * var(--u)); border-radius: calc(36px * var(--u)); box-shadow: 0 calc(10px * var(--u)) calc(24px * var(--u)) rgba(0,0,0,0.25); }
.c8 .lens { -webkit-backdrop-filter: url(#l-dock); backdrop-filter: url(#l-dock); }
.c8 b { position: relative; flex: none; width: calc(60px * var(--u)); height: calc(60px * var(--u)); border-radius: calc(17px * var(--u)); box-shadow: 0 calc(4px * var(--u)) calc(8px * var(--u)) rgba(0,0,0,0.25), inset 0 calc(1.5px * var(--u)) 0 rgba(255,255,255,0.5); }
.c8 b:nth-of-type(1) { background: linear-gradient(160deg, #6fd3ff, #2f6bff); }
.c8 b:nth-of-type(2) { background: linear-gradient(160deg, #b8ff8a, #2f9a3e); transform: translateY(calc(var(--p) * -14px * var(--u))) scale(calc(1 + 0.32 * var(--p))); }
.c8 b:nth-of-type(3) { background: linear-gradient(160deg, #ffd36f, #ff6a2f); }
.c8 b:nth-of-type(4) { background: linear-gradient(160deg, #ff8fc8, #8a3dff); }

/* backgrounds: something sharp and moving behind each component, so the bend is visible */
.bg { position: absolute; inset: 0; overflow: hidden; }
.pat { position: absolute; left: 0; right: 0; top: var(--bt); height: var(--bh); -webkit-mask: linear-gradient(180deg, transparent, #000 16%, #000 84%, transparent); mask: linear-gradient(180deg, transparent, #000 16%, #000 84%, transparent); }
.g1 { background: #0d1030; }
.g1 .pat { background: repeating-linear-gradient(105deg, #ff5a0a calc(0px * var(--u)) calc(16px * var(--u)), #7a2cff calc(16px * var(--u)) calc(32px * var(--u)), #2f6bff calc(32px * var(--u)) calc(48px * var(--u)), #ff3d8b calc(48px * var(--u)) calc(64px * var(--u)), #19b36b calc(64px * var(--u)) calc(80px * var(--u)));
  background-size: calc(165.64px * var(--u)) 100%; background-position: calc(var(--t) * -165.64px * var(--u)) 0; }
.g2 { background: #faf7f2; }
.g2 .pat { background: radial-gradient(circle, #fb6a3c 32%, transparent 34%) 0 0 / calc(34px * var(--u)) calc(34px * var(--u)), radial-gradient(circle, #2f6bff 22%, transparent 24%) calc(17px * var(--u)) calc(17px * var(--u)) / calc(34px * var(--u)) calc(34px * var(--u));
  background-position: calc(var(--t) * 68px * var(--u)) 0, calc((17px + var(--t) * 68px) * var(--u)) calc(17px * var(--u)); }
.g3 { background: #0f3318; }
.g3 .pat { background: radial-gradient(circle, #d8ff5c 0 38%, transparent 39%) 0 50% / calc(150px * var(--u)) calc(150px * var(--u)) repeat-x, radial-gradient(circle, #2fd68a 0 30%, transparent 31%) 50% 20% / calc(110px * var(--u)) calc(110px * var(--u)) repeat-x;
  background-position: calc(var(--t) * 150px * var(--u)) 50%, calc(var(--t) * -165px * var(--u)) 18%; }
.g4 { background: #05050a; }
.g4 .pat { background: repeating-linear-gradient(118deg, transparent 0 calc(20px * var(--u)), #2bd9ff calc(20px * var(--u)) calc(25px * var(--u)), transparent calc(25px * var(--u)) calc(44px * var(--u)), #ff3d8b calc(44px * var(--u)) calc(47px * var(--u)), transparent calc(47px * var(--u)) calc(60px * var(--u)));
  background-size: calc(67.954px * var(--u)) 100%; background-position: calc(var(--t) * 135.908px * var(--u)) 0; }
.g5 { background: #ffe1ea; }
.g5 .pat { background: radial-gradient(circle, #ff2f6d 0 44%, transparent 45%) 0 30% / calc(130px * var(--u)) calc(130px * var(--u)) repeat-x, radial-gradient(circle, #ffb400 0 36%, transparent 37%) 0 66% / calc(104px * var(--u)) calc(104px * var(--u)) repeat-x, radial-gradient(circle, #5b3df5 0 28%, transparent 29%) 0 50% / calc(90px * var(--u)) calc(90px * var(--u)) repeat-x;
  background-position: calc(var(--t) * 150px * var(--u)) 28%, calc(var(--t) * -170px * var(--u)) 70%, calc(var(--t) * 260px * var(--u)) 50%; }
.g7 { background: #0a2f8f; }
.g7 .pat { background: radial-gradient(circle, transparent 0 28%, #7fd0ff 30% 36%, transparent 38%) 0 0 / calc(76px * var(--u)) calc(76px * var(--u)), radial-gradient(circle, #ffffff 0 10%, transparent 12%) 0 0 / calc(46px * var(--u)) calc(46px * var(--u));
  background-position: 0 calc(var(--t) * -152px * var(--u)), calc(23px * var(--u)) calc(var(--t) * -184px * var(--u)); }
.g8 { background: #ff7a2e; }
.g8 .pat { background: conic-gradient(#14140f 25%, #fff3e6 0 50%, #14140f 0 75%, #fff3e6 0); background-size: calc(56px * var(--u)) calc(56px * var(--u)); background-position: calc(var(--t) * 112px * var(--u)) 0; }
.g9 { background: #1d0a40; }
.g9 .pat { overflow: hidden; }
.g9 .pat::before { content: ""; position: absolute; left: 50%; top: 50%; width: calc(700px * var(--u)); height: calc(700px * var(--u)); margin: calc(-350px * var(--u)); border-radius: 50%;
  background: repeating-conic-gradient(#ff4fa3 0 6deg, #2a0f66 6deg 12deg, #3ad7ff 12deg 18deg, #2a0f66 18deg 24deg); transform: rotate(calc(var(--t) * 48deg)); }
"""

# title colour, accent, component text colour, text shadow (per background)
DARK = ("#ffffff", "#a6ef6f", "#ffffff", "0 calc(1px * var(--u)) calc(7px * var(--u)) rgba(0,0,0,0.6)")
THEMES = {1: DARK, 3: DARK, 7: DARK, 4: DARK, 9: DARK,
          5: ("#14140f", "#b3123f", "#14140f", "0 0 calc(10px * var(--u)) rgba(255,255,255,0.9)"),
          8: ("#14140f", "#ffffff", "#14140f", "0 0 calc(8px * var(--u)) rgba(255,255,255,0.95)"),
          2: ("#14140f", "#2f7a16", "#14140f", "0 0 calc(8px * var(--u)) rgba(255,255,255,0.95)")}
AB = '<svg viewBox="0 0 256 256"><g transform="translate(128 128) scale(0.68) translate(-128 -128)"><g transform="translate(128 126) scale(0.86) translate(-147.5 -128)"><path fill="#1f4d12" fill-rule="evenodd" d="M38 216 L140 40 H172 V216 H140 V182 H93.7 L74 216 Z M140 102.1 V160 H106.5 Z"/><path fill="#7cc552" fill-rule="evenodd" d="M172 40 H190 A42 42 0 0 1 190 124 H172 Z M172 70 V94 H190 A12 12 0 0 0 190 70 Z"/><path fill="#7cc552" fill-rule="evenodd" d="M172 94 H196 A61 61 0 0 1 196 216 H172 Z M172 124 V186 H196 A31 31 0 0 0 196 124 Z"/></g></g></svg>'

# ---------- timeline: one voice line per scene, scene length rounded up to whole beats ----------
SCENE_BEATS = [max(5, math.ceil((v["dur"] + 0.45) / BEAT)) for v in VO[:8]]
OUT_BEATS = math.ceil((0.15 + VO[8]["dur"] + 0.3 + VO[9]["dur"] + 1.0) / BEAT)
starts = [0.0]
for b in SCENE_BEATS:
    starts.append(round(starts[-1] + b * BEAT, 4))
o = starts[8]
END = round(o + OUT_BEATS * BEAT, 2)
S1 = SCENE_BEATS[0] - 5   # scene 1 shows the button for its last 5 beats ("One. A button.")
# per component: start value, moves (beat, value, seconds, ease), taps (beat, x centre, y centre) — beats from the start of its own 5-beat window
E, B = "power3.out", "back.out(1.7)"
X0, Y0 = 540, 910
MOVES = [
    (0, [(1.0, 1, .18, "power2.out"), (2.6, 0, .4, E)], [(1.0, X0, Y0)]),
    (0, [(1.0, 1, .5, B), (3.4, 0, .45, E)], [(1.0, 315 + 48 * U, Y0), (3.4, 315 + 152 * U, Y0)]),
    (0, [(0.8, 1, 1.3, "power2.inOut"), (3.4, 0.35, .6, E)], [(0.8, 180 + 42 * U, Y0)]),
    (0, [(0.8, 1, .4, B), (1.9, 2, .4, B), (3.0, 3, .4, B)], [(0.8, 157.5 + 129 * U, Y0), (1.9, 157.5 + 211 * U, Y0), (3.0, 157.5 + 293 * U, Y0)]),
    (0, [(0.2, 1, .7, B)], []),
    (0, [(0.4, 1, 1.5, "steps(12)")], [(0.4, X0, Y0)]),
    (0, [(0.4, 1, .55, B), (3.8, 0, .35, E)], []),
    (0, [(1.0, 1, .35, B), (3.4, 0, .4, E)], [(1.0, 157.5 + 126 * U, Y0 + 30)]),
]
assert len(MOVES) == len(COMPS) == 8

scenes, js, events = [], [], []
for i, ((name, g, inner, _), (p0, moves, taps)) in enumerate(zip(COMPS, MOVES)):
    n, s, dur = i + 1, starts[i], round(starts[i + 1] - starts[i], 4)
    w0 = s + (S1 * BEAT if i == 0 else 0)   # where this component's moves start
    fg, acc, ct, ts = THEMES[g]
    scenes.append(
        f'<div id="s{n}" class="scene clip" data-start="{s}" data-duration="{dur}" data-track-index="1" data-track-kind="graphics" data-layout-allow-overlap data-layout-allow-overflow style="--fg:{fg};--acc:{acc};--ct:{ct};--ts:{ts}">'
        f'<div class="bg g{g}"><div class="pat"></div></div>'
        f'<div class="title"><b>8</b> liquid glass<br>components</div>'
        f'<div class="wrap" id="w{n}"><div class="c c{n}" id="c{n}">{inner}</div></div><div class="touch" id="t{n}"></div>'
        f'<div class="count">0{n} / 08</div><div class="name">{name}</div>'
        f'<div class="ask">Comment <b>REPO</b> for all 8</div></div>')
    js.append(f'tl.fromTo("#s{n}", {{"--t": 0}}, {{"--t": 1, duration: {dur}, ease: "none", immediateRender: {str(i == 0).lower()}}}, {s});')
    js.append(f'gsap.set("#c{n}", {{"--p": {p0}}});')
    if i:
        js.append(f'tl.fromTo("#w{n}", {{scale: 0.78}}, {{scale: 1, duration: 0.4, ease: "back.out(2.2)", immediateRender: false}}, {s});')
        events.append((s, "pop", f"pop:{n}"))
    prev = p0
    for beat, val, d, ease in moves:
        at = round(w0 + beat * BEAT, 4)
        js.append(f'tl.fromTo("#c{n}", {{"--p": {prev}}}, {{"--p": {val}, duration: {d}, ease: "{ease}", immediateRender: false}}, {at});')
        prev = val
    for k, (beat, x, y) in enumerate(taps):
        at = round(w0 + beat * BEAT, 4)
        js.append(f'tl.set("#t{n}", {{left: {round(x - 43)}, top: {round(y - 43)}}}, {round(at - 0.13, 4)});')
        js.append(f'tl.fromTo("#t{n}", {{opacity: 0.95, scale: 1.5}}, {{opacity: 0.95, scale: 1, duration: 0.14, immediateRender: false}}, {round(at - 0.12, 4)});')
        js.append(f'tl.fromTo("#t{n}", {{opacity: 0.95, scale: 1}}, {{opacity: 0, scale: 1.7, duration: 0.45, ease: "power2.out", immediateRender: false}}, {round(at + 0.08, 4)});')
        events.append((at, "tap", f"tap:{n}:{k}"))
    if n == 7:
        events.append((round(w0 + 0.4 * BEAT, 4), "whoosh", "pay:toast"))

chips = "".join(f'<div class="chip" id="k{i + 1}">{c[0]}</div>' for i, c in enumerate(COMPS))
scenes.append(
    f'<div id="out" class="scene clip" data-start="{o}" data-duration="{round(END - o, 4)}" data-track-index="1" data-track-kind="graphics" data-layout-allow-overlap>'
    f'<div id="h">All 8. <b>Plain CSS.</b></div><div id="grid">{chips}</div>'
    f'<div class="code" id="code"><em>+ 1 small SVG lens</em><code>backdrop-filter: <u>url(#lens)</u>;</code></div>'
    f'<div id="note">Real refraction in Chrome and Edge.</div>'
    f'<div id="cta">Comment <b>REPO</b> and I\'ll send all 8</div><div id="hp"><span id="lg">{AB}</span>@alan.build · free</div></div>')
for i in range(8):
    js.append(f'tl.fromTo("#k{i + 1}", {{opacity: 0, y: 26}}, {{opacity: 1, y: 0, duration: 0.3, ease: "power3.out"}}, {round(o + 0.1 + i * 0.06, 4)});')
T10 = round(o + 0.15 + VO[8]["dur"] + 0.3, 4)
for sel, at, kind in (("#code", o + 0.15 + 2 * BEAT, "pop"), ("#note", o + 0.15 + 3.5 * BEAT, None), ("#cta", T10, "bell"), ("#hp", T10 + 0.3, None)):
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
#root { position: relative; width: 100%; height: 100%; font-family: "SF"; --u: 2.25; --f: "SF"; --bt: 640px; --bh: 540px; }
.scene { position: absolute; inset: 0; }
/* all text sits inside the IG text box x 135-945 / y 420-1470 */
.title { position: absolute; left: 135px; width: 810px; top: 430px; text-align: center; font-size: 76px; line-height: 1.1; font-weight: 800; letter-spacing: -0.04em; color: var(--fg); }
.title b { color: var(--acc); }
.g8 ~ .title b { background: #14140f; border-radius: 16px; padding: 0 18px; }
.wrap { position: absolute; left: 135px; width: 810px; top: 710px; height: 400px; display: flex; align-items: center; justify-content: center; }
.touch { position: absolute; left: 497px; top: 867px; width: 86px; height: 86px; border-radius: 50%; border: 6px solid #fff; background: rgba(255,255,255,0.35); box-shadow: 0 0 0 3px rgba(0,0,0,0.35), 0 8px 20px rgba(0,0,0,0.35); opacity: 0; }
.count { position: absolute; left: 135px; width: 810px; top: 1160px; text-align: center; font-size: 34px; line-height: 44px; font-weight: 700; letter-spacing: 0.14em; color: var(--fg); }
.name { position: absolute; left: 135px; width: 810px; top: 1210px; text-align: center; font-size: 88px; line-height: 104px; font-weight: 800; letter-spacing: -0.045em; color: var(--fg); white-space: nowrap; }
.ask { position: absolute; left: 220px; width: 640px; top: 1356px; height: 90px; border-radius: 999px; background: #10120e; border: 2px solid rgba(255,255,255,0.28); color: #fff; display: flex; align-items: center; justify-content: center; gap: 12px; font-size: 40px; font-weight: 650; letter-spacing: -0.02em; }
.ask b, #cta b { color: #10120e; background: #a6ef6f; border-radius: 12px; padding: 2px 14px; font-weight: 800; letter-spacing: 0.01em; }
#out { background: linear-gradient(180deg, #0b1f10 0%, #12351b 50%, #0b1f10 100%); color: #fff; }
#h { position: absolute; left: 135px; width: 810px; top: 440px; text-align: center; font-size: 84px; line-height: 100px; font-weight: 800; letter-spacing: -0.045em; }
#h b { color: #a6ef6f; }
#grid { position: absolute; left: 135px; width: 810px; top: 580px; display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; }
.chip { height: 80px; border-radius: 26px; background: rgba(255,255,255,0.10); border: 1.5px solid rgba(255,255,255,0.35); box-shadow: inset 0 1.5px 0 rgba(255,255,255,0.4); display: flex; align-items: center; justify-content: center; font-size: 30px; font-weight: 700; white-space: nowrap; }
.code { position: absolute; left: 135px; width: 810px; top: 800px; height: 170px; border-radius: 32px; background: rgba(166,239,111,0.10); border: 2px solid #a6ef6f; padding: 22px 34px; opacity: 0; }
.code em { display: block; font-style: normal; font-size: 27px; line-height: 36px; font-weight: 750; letter-spacing: 0.1em; text-transform: uppercase; color: #a6ef6f; }
.code code { display: block; margin-top: 14px; font-family: "SFMono"; font-size: 40px; line-height: 56px; font-weight: 600; white-space: nowrap; }
.code u { text-decoration: none; color: #10120e; background: #a6ef6f; border-radius: 10px; padding: 2px 10px; }
#note { position: absolute; left: 135px; width: 810px; top: 996px; text-align: center; font-size: 34px; line-height: 44px; font-weight: 600; opacity: 0; }
#cta { position: absolute; left: 135px; width: 810px; top: 1150px; height: 110px; border-radius: 999px; background: #10120e; border: 2px solid rgba(255,255,255,0.3); display: flex; align-items: center; justify-content: center; gap: 14px; font-size: 42px; font-weight: 650; letter-spacing: -0.02em; opacity: 0; }
#hp { position: absolute; left: 135px; width: 810px; top: 1310px; height: 80px; display: flex; align-items: center; justify-content: center; gap: 18px; font-size: 44px; font-weight: 800; letter-spacing: -0.03em; color: #a6ef6f; opacity: 0; }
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
{filters(U)}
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

# ---------- repo demo: the same 8 components, same CSS; click each one ----------
DEMO_CSS = r"""
* { margin: 0; padding: 0; box-sizing: border-box; }
body { --u: 1; --f: system-ui, sans-serif; --bt: 0px; --bh: 100%; background: #10120e; color: #fff; font-family: system-ui, sans-serif; padding: 32px 16px; }
h1 { text-align: center; font-size: 30px; letter-spacing: -0.03em; }
p.sub { text-align: center; opacity: 0.7; margin: 6px 0 28px; }
main { display: grid; grid-template-columns: repeat(auto-fit, minmax(400px, 1fr)); gap: 18px; max-width: 1260px; margin: 0 auto; }
figure { position: relative; height: 300px; border-radius: 28px; overflow: hidden; display: flex; align-items: center; justify-content: center; animation: drift 8s linear infinite alternate; }
@keyframes drift { to { --t: 1; } }
figcaption { position: absolute; left: 18px; bottom: 14px; font-size: 14px; font-weight: 700; padding: 5px 12px; border-radius: 999px; background: #10120ecc; color: #fff; }
.c { cursor: pointer; transition: --p .45s cubic-bezier(.3, 1.4, .5, 1); }
.c6 { transition: --p 1.2s steps(12); }
@media (prefers-reduced-motion: reduce) { figure { animation: none; } .c { transition: none; } }
"""
tiles = "".join(
    f'<figure style="--ct:{THEMES[g][2]};--ts:{THEMES[g][3]}"><div class="bg g{g}"><div class="pat"></div></div><div class="c c{i + 1}" role="button" tabindex="0" aria-label="{n}" data-max="{mx}">{inner}</div><figcaption>{i + 1:02d} {n}: click it</figcaption></figure>'
    for i, (n, g, inner, mx) in enumerate(COMPS))
demo = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>8 liquid glass components</title>
<!-- Each component is plain HTML + CSS, animated by one number (--p). The glass bend is backdrop-filter: url(#l-...), an SVG displacement
     map: real refraction in Chrome and Edge; other browsers show see-through glass without the bend. Lens maps are sized to each
     component: change a size and you need a new map (lens_map() in build.py). The 4 lines of JS below only step --p on click. -->
<style>{CSS}{DEMO_CSS}</style>
</head>
<body>
{filters(1)}
<h1>8 liquid glass components</h1><p class="sub">Click each one. Real refraction in Chrome and Edge.</p>
<main>{tiles}</main>
<script>
document.querySelectorAll(".c").forEach(c => {{ let p = 0; const step = () => {{ p = p >= +c.dataset.max ? 0 : p + 1; c.style.setProperty("--p", p); }};
  c.onclick = step; c.onkeydown = e => (e.key === "Enter" || e.key === " ") && (e.preventDefault(), step()); }});
</script>
</body>
</html>
"""
open(os.path.join(ROOT, "components.html"), "w").write(demo)

# ---------- cues + sound design ----------
cues = {"_doc": f"AlanBuild post 23 cues ({FPS} fps), generated by build/build.py", "fps": FPS, "bpm": BPM, "total": round(END * FPS),
        "acts": {"stage": {"from": 0, "dur": round(o * FPS)}, "outro": {"from": round(o * FPS), "dur": round(END * FPS) - round(o * FPS)}},
        "cue": {"drop": 0.0, "logo": round(o * FPS)},
        "events": [{"f": round(t * FPS), "kind": k, "weight": 0.5 if k == "tap" else 0.6, "id": i} for t, k, i in sorted(events)]}
json.dump(cues, open(os.path.join(ROOT, "out/cues.json"), "w"), indent=1)

d = json.load(open(os.path.join(ROOT, "audio/sounddesign.json")))
d["_doc"] = f"AlanBuild post 23 (8 liquid glass components). Clone voice. New bed garage-23 ({BPM} BPM, G minor), its 8-bar body looped."
d["duration"] = END
d["samples"]["lg.chime"].update(pitch=CHIME_PITCH, _about="chime tuned to the bed's root (G)")
loop = round(LOOP_BEATS * BEAT, 4)
segs, at = [], 0.0
while at < END:
    segs.append({"label": f"body {len(segs) + 1}", "src_from": LOOP_FROM, "src_to": round(LOOP_FROM + min(loop, END - at), 3), "at": round(at, 4), "fade_in": 0.01})
    at += loop
d["music"] = {"file": "audio/assets/music/garage-23.wav", "src_bpm": BPM, "target_bpm": BPM, "stretch": "none", "gain_db": 0.0, "segments": segs}
d["buses"]["music"]["auto"] = [[0, -9], [END - 1.0, -9], [END, -20]]   # under the voice
d["buses"]["sfx"]["gain_db"] = -6.0
place = [(f"audio/vo/line{i + 1}.wav", round(starts[i] + 0.12, 3)) for i in range(8)] + [("audio/vo/line9.wav", round(o + 0.15, 3)), ("audio/vo/line10.wav", T10)]
json.dump(place, open(os.path.join(ROOT, "out/vo_place.json"), "w"))
json.dump(d, open(os.path.join(ROOT, "audio/sounddesign.json"), "w"), indent=1)
print(f"ok: {END}s, scenes {SCENE_BEATS} + out {OUT_BEATS} beats, {len(events)} cues, index.html {len(reel) // 1024} KB, components.html {len(demo) // 1024} KB")
