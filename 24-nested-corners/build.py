# Post 24 "Your corners are wrong": nested border radius (inner = outer - padding).
# Writes index.html (reel), corners.html (repo demo), out/cues.json, out/vo_place.json, audio/sounddesign.json.
# Run from the project folder: python3 build/build.py
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BPM, FPS = 112.35, 30            # measured: earshot analyze.py --music
BEAT = 60 / BPM
MUSIC_FROM = 0.325               # first detected beat (0.859) minus one beat: the reel starts on the beat grid
CHIME_PITCH = 1.94               # chime f0 = G5 +6 c; the bed is A major
TEMPO = 1.08                     # same atempo as audio/vo/make.py
VO = json.load(open(os.path.join(ROOT, "audio/vo/lines.json")))
AL = json.load(open(os.path.join(ROOT, "audio/vo/alignment.json")))
assert len(VO) == 7   # hook, problem, fix, css, examples, catch, cta
R, P = 32, 12                    # the card in the reel: outer radius, padding
DIAG = lambda p, r: p * math.sqrt(2) + (r - R) * (math.sqrt(2) - 1)   # gap along the corner's diagonal
assert round(DIAG(P, R)) == 17 and round(DIAG(P, R - P), 3) == P     # the numbers the voice says

def wt(line, word, nth=0):
    """seconds from the start of lineN.wav to the start of `word`"""
    pos, t, i = sum(len(v["text"]) + 1 for v in VO[:line]), VO[line]["text"], -1
    for _ in range(nth + 1):
        i = t.index(word, i + 1)
    cs = AL["character_start_times_seconds"]
    return (cs[pos + i] - cs[pos]) / TEMPO + 0.03

# ---------- timeline: one voice line per scene, scene length rounded up to whole beats ----------
EXTRA = [0, 0, 1, 0, 0, 0, 1]    # extra beats: zoom out after the fix, tail on the end card
SCENE_BEATS = [math.ceil((v["dur"] + 0.3) / BEAT) + e for v, e in zip(VO, EXTRA)]
S = [0.0]
for b in SCENE_BEATS:
    S.append(round(S[-1] + b * BEAT, 4))
END = round(S[7], 2)
L = [0.12] + [round(S[i] + 0.1, 3) for i in range(1, 7)]          # where each voice line starts
W = lambda line, word, nth=0: round(L[line] + wt(line, word, nth), 3)

js, events = [], []
def ft(sel, a, b, at, d=0.3, ease="power3.out"):
    js.append(f'tl.fromTo("{sel}", {json.dumps(a)}, {json.dumps({**b, "duration": d, "ease": ease, "immediateRender": False})}, {round(at, 3)});')
def to(sel, b, at, d=0.3, ease="power3.out"):
    js.append(f'tl.to("{sel}", {json.dumps({**b, "duration": d, "ease": ease})}, {round(at, 3)});')
def ev(at, kind, name):
    events.append((round(at, 3), kind, name))
def show(sel, at, kind=None, y=24):
    ft(sel, {"opacity": 0, "y": y}, {"opacity": 1, "y": 0}, at)
    kind and ev(at, kind, f"{kind}:{sel}")
def pop(sel, at, kind="pop"):
    ft(sel, {"opacity": 0, "scale": 0.5}, {"opacity": 1, "scale": 1}, at, 0.35, "back.out(2.2)")
    kind and ev(at, kind, f"{kind}:{sel}")
def hide(sel, at, d=0.2):
    to(sel, {"opacity": 0}, at, d, "none")

ZIN, ZOUT = {"x": 130, "y": -122, "scale": 2.8}, {"x": 0, "y": 0, "scale": 1}   # zoom on the card's bottom left corner
MEAS = "#ag1, #ag2, #adg, #adl"
def zoom(at, z, name):
    to("#az", z, at, 0.7, "power3.inOut")
    to("#win", {"--fd": 1 if z is ZIN else 0}, at, 0.5, "none")
    to("#ac .btn span", {"opacity": 0 if z is ZIN else 1}, at + (0 if z is ZIN else 0.3), 0.2, "none")
    ev(at, "whoosh", f"pay:{name}")

# --- scene 1: hook, starts on the zoomed corner with the 3 gaps measured
ft("#adl", {"scale": 1, "transformOrigin": "0% 50%"}, {"scale": 1.3, "yoyo": True, "repeat": 1}, 0.35, 0.18, "power2.out"); ev(0.35, "pop", "pop:hook")
zo1 = W(0, "Fix") - 0.15
zoom(zo1, ZOUT, "out1"); hide(MEAS, zo1)
pop("#b1", W(0, "one"))
# --- scene 2: both radii are 32, so the gap is 12, 12, 17
hide("#t1", S[1]); hide("#b1", S[1]); zoom(S[1], ZIN, "in2")
for sel, word in (("#t2a1, #aoc, #alo", "card"), ("#t2a2, #aic, #ali", "button")):
    pop(sel, W(1, word) - 0.05)
hide("#t2a", W(1, "So") - 0.15)
show("#t2b1", W(1, "gap") - 0.05)
pop("#ag1", W(1, "twelve") - 0.05); pop("#ag2", W(1, "twelve") + 0.1)
pop("#adg, #adl", W(1, "seventeen") - 0.05); show("#t2b2", W(1, "seventeen") - 0.05)
# --- scene 3: the fix, the button radius goes 32 -> 20 while the voice does the sum
hide("#t2b", S[2]); show("#t3k", S[2] + 0.05)
for sel, word, n in (("#t3a", "Inner", 0), ("#t3b", "outer", 0), ("#t3c", "minus", 0)):
    show(sel, W(2, word, n) - 0.05, "pop")
r0, r1 = W(2, "Thirty-two"), W(2, "twenty")
for sel, t in (("#f1", r0), ("#f2, #f3", W(2, "minus", 1)), ("#f4, #f5", r1)):
    pop(sel, t - 0.05, None)
ft("#ac", {"--ri": R}, {"--ri": R - P}, r0, round(r1 + 0.3 - r0, 3), "power2.inOut")
ft("#ac", {"--ok": 0}, {"--ok": 1}, r1, 0.3, "none"); ev(r1 + 0.05, "bell", "bell:fix")
zo3 = round(S[3] - 0.95, 3)
assert zo3 > r1 + 0.5, "no time to show the fixed corner: add a beat to scene 3"
zoom(zo3, ZOUT, "out3"); hide("#aoc, #aic, #alo, #ali, " + MEAS, zo3)
# --- scenes 4 + 5: the line of CSS, then 3 more nested things
show("#tb1", S[3] + 0.02); show("#cb", S[3] + 0.05, "pop"); ev(S[3] - 0.02, "whoosh", "pay:code")
ft("#cb .hl", {"backgroundColor": "rgba(166,239,111,0)", "color": "#e9f5df"}, {"backgroundColor": "#a6ef6f", "color": "#10120e"}, W(3, "one"), 0.25)
hide("#tb1", S[4] - 0.05); show("#tb2", S[4] + 0.1)
for i, word in enumerate(("photos", "inputs", "menus")):
    pop(f"#x{i + 1}", W(4, word) - 0.25)
# --- scene 6: the catch, padding 12 -> 40 makes the radius 0; max() keeps 8
show("#tc", S[5] + 0.02); ft("#cc", {"opacity": 0, "scale": 0.9}, {"opacity": 1, "scale": 1}, S[5], 0.4, "back.out(1.6)"); ev(S[5] - 0.02, "whoosh", "pay:catch")
show("#ro", S[5] + 0.25)
p0, p1 = W(5, "When"), W(5, "radius") + 0.2
ft("#C", {"--pi": P}, {"--pi": 40}, p0, round(p1 - p0, 3), "power2.inOut")
BAD, GOOD = {"backgroundColor": "#f0421c", "color": "#ffffff", "borderColor": "#f0421c"}, {"backgroundColor": "#12a150", "color": "#ffffff", "borderColor": "#12a150"}
to("#rp2", BAD, W(5, "zero") - 0.05, 0.2); ft("#rp2", {"scale": 1}, {"scale": 1.15, "yoyo": True, "repeat": 1}, W(5, "zero") - 0.05, 0.16, "power2.out"); ev(W(5, "zero") - 0.05, "pop", "pop:zero")
show("#cd", W(5, "Wrap") - 0.1, "pop")
ft("#C", {"--mn": 0}, {"--mn": 8}, W(5, "max"), 0.45, "back.out(2)"); to("#rp2", GOOD, W(5, "max"), 0.25); ev(W(5, "max"), "pop", "pop:max")
# --- scene 7: before / after + the ask
ev(S[6] - 0.02, "whoosh", "pay:out")
for i, sel in enumerate(("#d1", "#d2")):
    ft(sel, {"opacity": 0, "y": 40}, {"opacity": 1, "y": 0}, S[6] + 0.02 + i * 0.12, 0.4)
show("#df", S[6] + 0.45); show("#cta", W(6, "Comment") + 0.25, "bell"); show("#hp", W(6, "Comment") + 0.8)

# ---------- markup ----------
ODO = lambda nums, expr: f'<span class="odo" data-layout-ignore style="--o: ({expr})"><span data-layout-ignore>' + "".join(f"<b data-layout-ignore>{n}</b>" for n in nums) + "</span></span>"
CARD = '<div class="n shot"><i></i><i></i><i></i><i></i></div><div class="txt" data-layout-ignore><b data-layout-ignore>Pro plan</b><span data-layout-ignore>$12 a month</span></div><div class="n btn"><span>Upgrade</span></div>'
MEASURES = (
    '<div class="m oc" id="aoc"></div><div class="m ic" id="aic"></div>'
    '<div class="m g1" id="ag1"><u class="lb">12</u></div><div class="m g2" id="ag2"><u class="lb">12</u></div>'
    '<div class="m dg" id="adg"></div><u class="m lb dl" id="adl">' + ODO(range(17, 11, -1), f"({DIAG(P, R):.3f} - var(--pi) * 1.4142 - (var(--ri) - {R}) * 0.4142) * {5 / (DIAG(P, R) - P):.4f}") + '</u>'
    '<u class="m lb lo" id="alo">32</u><u class="m lb li" id="ali">' + ODO(range(R, R - P - 1, -1), f"{R} - var(--ri)") + '</u>')
AB = '<svg viewBox="0 0 256 256"><g transform="translate(128 128) scale(0.68) translate(-128 -128)"><g transform="translate(128 126) scale(0.86) translate(-147.5 -128)"><path fill="#1f4d12" fill-rule="evenodd" d="M38 216 L140 40 H172 V216 H140 V182 H93.7 L74 216 Z M140 102.1 V160 H106.5 Z"/><path fill="#7cc552" fill-rule="evenodd" d="M172 40 H190 A42 42 0 0 1 190 124 H172 Z M172 70 V94 H190 A12 12 0 0 0 190 70 Z"/><path fill="#7cc552" fill-rule="evenodd" d="M172 94 H196 A61 61 0 0 1 196 216 H172 Z M172 124 V186 H196 A31 31 0 0 0 196 124 Z"/></g></g></svg>'
ATTR = 'data-track-index="1" data-track-kind="graphics" data-layout-allow-overlap data-layout-allow-overflow'
def scene(i, a, b, inner):
    return f'<div id="{i}" class="scene clip" data-start="{S[a]}" data-duration="{round(S[b] - S[a], 4)}" {ATTR}>{inner}</div>'
NEST = lambda cls, r, p, inner: f'<div class="nest {cls}" style="--r:{r}px;--p:{p}px">{inner}</div>'
TILES = [
    ("Photos", 36, 12, NEST("ph", 36, 12, '<div class="in"></div>')),
    ("Inputs", 40, 10, NEST("inp", 40, 10, '<span>Email</span><div class="in">Join</div>')),
    ("Menus", 30, 10, NEST("mn", 30, 10, '<div class="in">Copy</div><div>Paste</div><div>Delete</div>')),
]
scenes = [
    scene("A", 0, 3,
        '<div class="tt" id="t1"><div>Your corners<br>are <b>wrong.</b></div></div>'
        '<div class="tt" id="t2a"><div id="t2a1"><i class="sw" style="background:#2563eb"></i>Card radius: 32px</div><div id="t2a2"><i class="sw" style="background:#7c3aed"></i>Button radius: 32px</div></div>'
        '<div class="tt" id="t2b"><div id="t2b1">Gap: <b>12</b> on the sides,</div><div id="t2b2"><b class="bad">17</b> in the corner.</div></div>'
        '<div class="tt" id="t3"><small id="t3k">The fix</small><div class="fx"><span id="t3a" style="color:#7c3aed">inner</span> <span id="t3b">= <em style="color:#2563eb">outer</em></span> <span id="t3c">− padding</span></div></div>'
        f'<div id="win"><div id="az"><div class="card" id="ac">{CARD}{MEASURES}</div></div></div>'
        '<div class="pill" id="b1">Fix: <b>1 line</b> of CSS</div>'
        '<div id="b3"><span id="f1" style="color:#2563eb">32</span><span id="f2">−</span><span id="f3">12</span><span id="f4">=</span><span id="f5">20</span></div>'),
    scene("B", 3, 5,
        '<div class="tt one" id="tb1"><div><b class="ok">1 line</b> of CSS</div></div><div class="tt one" id="tb2"><div>Works on anything nested</div></div>'
        '<div class="code" id="cb"><code class="dim">.card { --r: 32px; --p: 12px; }</code><code>.card &gt; * {</code><code>  <span class="hl">border-radius:</span></code><code>    <span class="hl">calc(var(--r) - var(--p));</span></code><code>}</code></div>'
        '<div id="ex">' + "".join(f'<div class="tile" id="x{i + 1}"><div class="st">{h}</div><b>{n}</b><code>{r} − {p} = {r - p}</code></div>' for i, (n, r, p, h) in enumerate(TILES)) + '</div>'),
    scene("C", 5, 6,
        '<div class="tt one" id="tc"><div>One <b>catch.</b></div></div>'
        f'<div class="card" id="cc">{CARD}</div>'
        '<div id="ro"><div class="rp" id="rp1">padding&nbsp;' + ODO(range(P, 41), f"var(--pi) - {P}") + 'px</div><div class="rp" id="rp2">inner radius&nbsp;' + ODO(range(R - P, -1, -1), f"{R - P} - var(--ri)") + 'px</div></div>'
        '<div class="code" id="cd"><code>border-radius: <span class="hl on">max(8px,</span></code><code>  calc(var(--r) - var(--p))<span class="hl on">)</span>;</code></div>'),
    scene("D", 6, 7,
        f'<div class="ba" id="d1"><b class="bad">Before</b><div class="card" style="--ri:{R}">{CARD}</div></div><div class="ba" id="d2"><b class="ok">After</b><div class="card" style="--ri:{R - P}">{CARD}</div></div>'
        '<div id="df">inner = outer − padding</div>'
        '<div id="cta">Comment <b>REPO</b> and I\'ll send the demo</div>'
        f'<div id="hp"><span id="lg">{AB}</span>@alan.build · free</div>'),
]

CSS = r"""
@font-face { font-family: "SF"; src: url('assets/fonts/SFNS.ttf') format('truetype'); font-weight: 1 1000; }
@font-face { font-family: "SFMono"; src: url('assets/fonts/SFNSMono.ttf') format('truetype'); font-weight: 1 1000; }
@font-face { font-family: "Fraunces"; src: url('assets/fonts/Fraunces.ttf') format('truetype'); font-weight: 1 1000; }
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1080px; height: 1920px; overflow: hidden; background: #faf7f2; }
#root { position: relative; width: 100%; height: 100%; font-family: "SF"; --f: "SF"; color: #14140f; }
/* calm full-screen page: cream, dot grid, two soft colour washes */
.bg { position: absolute; inset: 0; background:
  radial-gradient(circle at 12% 18%, rgba(166,239,111,0.38), transparent 46%),
  radial-gradient(circle at 92% 84%, rgba(251,145,106,0.30), transparent 44%),
  radial-gradient(circle, rgba(31,77,18,0.26) 2px, transparent 2.6px) 0 0 / 40px 40px, #faf7f2; }
.scene { position: absolute; inset: 0; }
/* all text sits inside the IG text box x 135-945 / y 420-1470 */
.tt { position: absolute; left: 135px; width: 810px; top: 425px; height: 190px; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; }
.tt.one { height: 130px; font-family: "Fraunces"; font-size: 80px; line-height: 96px; font-weight: 700; letter-spacing: -0.03em; white-space: nowrap; }
.tt b.ok, .ba b.ok { color: #12a150; } .tt b.bad, .ba b.bad, #tc b, #t1 b { color: #f0421c; }
#tb2 { font-size: 68px; }
#t1 { font-family: "Fraunces"; font-size: 98px; line-height: 98px; font-weight: 700; letter-spacing: -0.035em; }
#t2a, #t2b { font-size: 58px; line-height: 84px; font-weight: 800; letter-spacing: -0.035em; white-space: nowrap; }
#t2a > div, #t2b > div, #t3k, #t3 span, #b1, #b3 span, #tb1, #tb2, #tc, .tile, #cb, #cd, #cc, #ro, #d1, #d2, #df, #cta, #hp { opacity: 0; }
.sw { display: inline-block; width: 34px; height: 34px; border-radius: 50%; margin-right: 18px; vertical-align: -2px; }
#t3 small { font-size: 34px; line-height: 44px; font-weight: 750; letter-spacing: 0.16em; text-transform: uppercase; color: #2f7a16; }
#t3 .fx { font-family: "Fraunces"; font-size: 70px; line-height: 100px; font-weight: 700; letter-spacing: -0.03em; white-space: nowrap; }
#t3 span { display: inline-block; } #t3 em { font-style: normal; }
#win { --fd: 1; position: absolute; left: 0; top: 620px; width: 1080px; height: 820px; overflow: hidden; -webkit-mask-image: linear-gradient(rgba(0,0,0,calc(1 - var(--fd))) 20px, #000 170px); mask-image: linear-gradient(rgba(0,0,0,calc(1 - var(--fd))) 20px, #000 170px); }
#az { position: absolute; inset: 0; transform-origin: 210px 712px; }
#ac { position: absolute; left: 210px; top: 30px; --u: 2.2; }
#ac .btn span { opacity: 0; }
.pill { position: absolute; left: 215px; width: 650px; top: 1356px; height: 104px; border-radius: 999px; background: #14140f; color: #fff; display: flex; align-items: center; justify-content: center; gap: 14px; font-size: 46px; font-weight: 750; letter-spacing: -0.02em; }
.pill b, #cta b { color: #10120e; background: #a6ef6f; border-radius: 12px; padding: 2px 14px; font-weight: 800; }
#b3 { position: absolute; left: 135px; width: 810px; top: 1350px; height: 116px; display: flex; align-items: center; justify-content: center; gap: 26px; font-size: 92px; font-weight: 800; letter-spacing: -0.04em; }
#b3 span { display: inline-block; } #f5 { color: #fff; background: #7c3aed; border-radius: 22px; padding: 0 22px; line-height: 108px; }
/* the card: every size is 1x px times --u; --ri = inner radius, --pi = padding (plain numbers, so one tween moves everything) */
.card { --ri: 32; --pi: 12; --ok: 0; --u: 1; position: relative; flex: none; width: calc(300px * var(--u)); height: calc(310px * var(--u)); padding: calc(var(--pi) * 1px * var(--u)); border-radius: calc(32px * var(--u)); display: flex; flex-direction: column; gap: calc(10px * var(--u)); background: #17360f; box-shadow: 0 calc(8px * var(--u)) calc(18px * var(--u)) rgba(20,40,20,0.28); font-family: var(--f); }
.card > .n { border-radius: calc(var(--ri) * 1px * var(--u)); }
.shot { flex: 1; min-height: 0; overflow: hidden; display: flex; align-items: flex-end; gap: calc(9px * var(--u)); padding: calc(16px * var(--u)) calc(22px * var(--u)) 0; background: linear-gradient(150deg, #e3f5d3, #8fd063); }
.shot i { flex: 1; border-radius: calc(5px * var(--u)) calc(5px * var(--u)) 0 0; background: rgba(23,54,15,0.8); height: 38%; }
.shot i:nth-child(2) { height: 62%; } .shot i:nth-child(3) { height: 48%; } .shot i:nth-child(4) { height: 88%; }
.txt { flex: none; height: calc(54px * var(--u)); padding: 0 calc(8px * var(--u)); display: flex; flex-direction: column; justify-content: center; color: #f4f1e8; white-space: nowrap; }
.txt b { font-size: calc(23px * var(--u)); line-height: 1.15; font-weight: 800; letter-spacing: -0.03em; }
.txt span { font-size: calc(15.5px * var(--u)); line-height: 1.25; font-weight: 600; opacity: 0.72; }
.btn { flex: none; height: calc(76px * var(--u)); display: flex; align-items: center; justify-content: center; background: #a6ef6f; color: #14140f; font-size: calc(26px * var(--u)); font-weight: 800; letter-spacing: -0.03em; }
/* measurements, drawn in the card's own units so they follow --ri and --pi */
.m { position: absolute; pointer-events: none; }
.oc, .ic { border-radius: 50%; border: calc(1.2px * var(--u)) dashed var(--mc); opacity: 0; }
.oc { --mc: #2563eb; left: 0; bottom: 0; width: calc(64px * var(--u)); height: calc(64px * var(--u)); }
.ic { --mc: #7c3aed; left: calc(var(--pi) * 1px * var(--u)); bottom: calc(var(--pi) * 1px * var(--u)); width: calc(var(--ri) * 2px * var(--u)); height: calc(var(--ri) * 2px * var(--u)); }
.oc::after, .ic::after { content: ""; position: absolute; left: 50%; top: 50%; width: calc(5px * var(--u)); height: calc(5px * var(--u)); margin: calc(-2.5px * var(--u)); border-radius: 50%; background: var(--mc); }
.g1, .g2, .g1::before, .g1::after, .g2::before, .g2::after { background: #fff; }
.g1::before, .g1::after, .g2::before, .g2::after { content: ""; position: absolute; }
.g1 { left: 0; bottom: calc(49.2px * var(--u)); width: calc(var(--pi) * 1px * var(--u)); height: calc(1.6px * var(--u)); }
.g1::before, .g1::after { top: calc(-3px * var(--u)); width: calc(1.6px * var(--u)); height: calc(7.6px * var(--u)); } .g1::after { right: 0; }
.g2 { left: calc(70px * var(--u)); bottom: 0; width: calc(1.6px * var(--u)); height: calc(var(--pi) * 1px * var(--u)); }
.g2::before, .g2::after { left: calc(-3px * var(--u)); height: calc(1.6px * var(--u)); width: calc(7.6px * var(--u)); } .g2::after { bottom: 0; }
.dg { left: calc(9.373px * var(--u)); bottom: calc(8.573px * var(--u)); height: calc(1.6px * var(--u)); width: calc((var(--pi) * 1.4142 + (var(--ri) - 32) * 0.4142) * 1px * var(--u)); transform-origin: 0 50%; transform: rotate(-45deg); background: color-mix(in srgb, #5dfc9a calc(var(--ok) * 100%), #ff6a45); }
.lb { display: flex; align-items: center; justify-content: center; position: absolute; height: calc(12px * var(--u)); min-width: calc(22px * var(--u)); padding: 0 calc(3px * var(--u)); border-radius: calc(6px * var(--u)); background: #14140f; color: #fff; font-size: calc(7.4px * var(--u)); font-weight: 800; letter-spacing: -0.02em; text-decoration: none; }
.g1 .lb { right: calc(100% + 9px * var(--u)); top: calc(-5.2px * var(--u)); }
.g2 .lb { top: calc(100% + 5px * var(--u)); left: calc(-10.2px * var(--u)); }
.dl { left: calc(-31px * var(--u)); bottom: calc(-17px * var(--u)); background: color-mix(in srgb, #12a150 calc(var(--ok) * 100%), #f0421c); }
.lo { left: calc(-31px * var(--u)); bottom: calc(26px * var(--u)); background: #2563eb; opacity: 0; }
.li { left: calc((var(--pi) + var(--ri) - 11) * 1px * var(--u)); bottom: calc((var(--pi) + var(--ri) + 5) * 1px * var(--u)); background: #7c3aed; opacity: 0; }
/* a number that rolls: the strip moves by --o lines */
.odo { display: block; height: 1em; line-height: 1; overflow: hidden; }
.odo > span { display: block; transform: translateY(calc(var(--o) * -1em)); }
.odo b { display: block; height: 1em; font-weight: inherit; text-align: center; }
/* code cards */
.code { position: absolute; left: 135px; width: 810px; border-radius: 34px; background: #10120e; color: #e9f5df; padding: 30px 36px; box-shadow: 0 18px 40px rgba(20,40,20,0.25); }
.code code { display: block; font-family: "SFMono"; font-size: 36px; line-height: 56px; font-weight: 600; white-space: pre; }
.code .dim { opacity: 0.55; } .hl { border-radius: 10px; padding: 3px 8px; margin: 0 -8px; } .hl.on { background: #a6ef6f; color: #10120e; margin: 0; }
#cb { top: 575px; } #cd { top: 1276px; padding: 26px 36px; }
/* scene 5: the same rule on 3 other things */
#ex { position: absolute; left: 135px; width: 810px; top: 965px; display: flex; gap: 30px; }
.tile { flex: 1; display: flex; flex-direction: column; align-items: center; }
.tile .st { height: 240px; display: flex; align-items: center; justify-content: center; }
.tile > b { margin-top: 14px; font-size: 42px; line-height: 52px; font-weight: 800; letter-spacing: -0.03em; }
.tile > code { font-family: "SFMono"; font-size: 29px; line-height: 40px; font-weight: 650; color: #2f7a16; white-space: nowrap; }
.nest { border-radius: var(--r); padding: var(--p); background: #fff; box-shadow: 0 10px 24px rgba(20,40,20,0.22), 0 0 0 2px rgba(20,20,15,0.12); font-size: 30px; font-weight: 700; letter-spacing: -0.02em; }
.nest > .in { border-radius: calc(var(--r) - var(--p)); }
.ph { width: 216px; height: 216px; } .ph .in { height: 100%; background: radial-gradient(circle at 70% 30%, #fff3c4 0 13%, transparent 14%), linear-gradient(165deg, #ffb48a 0%, #fb7c5a 48%, #1f4d12 49%, #2f7a16 100%); }
.inp { width: 240px; height: 96px; display: flex; align-items: center; gap: 8px; } .inp span { flex: 1; overflow: hidden; padding-left: 14px; font-size: 28px; color: rgba(20,20,15,0.55); }
.inp .in { height: 100%; padding: 0 20px; display: flex; align-items: center; background: #17360f; color: #fff; }
.mn { width: 216px; display: flex; flex-direction: column; gap: 4px; } .mn div { height: 62px; padding: 0 18px; display: flex; align-items: center; } .mn .in { background: #a6ef6f; }
/* scene 6 */
#C { --pi: 12; --mn: 0; --ri: max(var(--mn), 32 - var(--pi)); }
#cc { position: absolute; left: 255px; top: 566px; --u: 1.9; --pi: inherit; --ri: inherit; }
#ro { position: absolute; left: 135px; width: 810px; top: 1176px; height: 76px; display: flex; align-items: center; justify-content: center; gap: 20px; }
.rp { height: 76px; padding: 0 28px; border-radius: 999px; background: #fff; border: 3px solid #14140f; display: flex; align-items: center; font-size: 38px; font-weight: 750; letter-spacing: -0.02em; white-space: nowrap; }
.rp .odo { min-width: 1.2em; } .rp .odo b { text-align: right; }
/* scene 7 */
.ba { position: absolute; top: 432px; width: 375px; display: flex; flex-direction: column; align-items: center; gap: 14px; }
.ba > b { font-size: 46px; line-height: 56px; font-weight: 800; letter-spacing: -0.03em; }
.ba .card { --u: 1.25; } #d1 { left: 135px; } #d2 { left: 570px; }
#df { position: absolute; left: 135px; width: 810px; top: 950px; text-align: center; font-family: "Fraunces"; font-size: 64px; line-height: 90px; font-weight: 700; letter-spacing: -0.03em; white-space: nowrap; }
#cta { position: absolute; left: 135px; width: 810px; top: 1082px; height: 112px; border-radius: 999px; background: #14140f; color: #fff; display: flex; align-items: center; justify-content: center; gap: 14px; font-size: 41px; font-weight: 650; letter-spacing: -0.02em; white-space: nowrap; }
#hp { position: absolute; left: 135px; width: 810px; top: 1244px; height: 80px; display: flex; align-items: center; justify-content: center; gap: 18px; font-size: 44px; font-weight: 800; letter-spacing: -0.03em; color: #1f4d12; }
#lg { width: 76px; height: 76px; border-radius: 50%; background: #fbfdf8; box-shadow: 0 0 0 2px rgba(31,77,18,0.25); }
#lg svg { width: 100%; height: 100%; display: block; }
"""

reel = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>{CSS}</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920" data-layout-allow-overlap>
<audio id="music" src="assets/soundtrack.wav" data-start="0" data-duration="{END}"></audio>
<div class="bg" id="bg"></div>
{chr(10).join(scenes)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
gsap.set("#az", {json.dumps(ZIN)});
{chr(10).join(js)}
window.__timelines = window.__timelines || {{}};
window.__timelines["main"] = tl;
</script>
</body>
</html>
"""
open(os.path.join(ROOT, "index.html"), "w").write(reel)

# ---------- repo demo: the real CSS, with sliders ----------
demo = open(os.path.join(ROOT, "build/corners.src.html")).read()
open(os.path.join(ROOT, "corners.html"), "w").write(demo)

# ---------- cues + sound design ----------
cues = {"_doc": f"AlanBuild post 24 cues ({FPS} fps), generated by build/build.py", "fps": FPS, "bpm": BPM, "total": round(END * FPS),
        "acts": {"stage": {"from": 0, "dur": round(S[6] * FPS)}, "outro": {"from": round(S[6] * FPS), "dur": round(END * FPS) - round(S[6] * FPS)}},
        "cue": {"drop": 0.0, "logo": round(S[6] * FPS)},
        "events": [{"f": round(t * FPS), "kind": k, "weight": 0.6, "id": i} for t, k, i in sorted(events)]}
json.dump(cues, open(os.path.join(ROOT, "out/cues.json"), "w"), indent=1)
d = json.load(open(os.path.join(ROOT, "audio/sounddesign.json")))
d["_doc"] = f"AlanBuild post 24 (nested corners). Clone voice. New bed indie-24 ({BPM} BPM, A major), played once from its first beat."
d["duration"] = END
d["samples"]["lg.chime"].update(pitch=CHIME_PITCH, _about="chime tuned to the bed's root (A)")
d["music"] = {"file": "audio/assets/music/indie-24.wav", "src_bpm": BPM, "target_bpm": BPM, "stretch": "none", "gain_db": 0.0,
              "segments": [{"label": "body", "src_from": MUSIC_FROM, "src_to": round(MUSIC_FROM + END, 3), "at": 0.0, "fade_in": 0.01}]}
d["buses"]["music"]["auto"] = [[0, -10], [END - 1.0, -10], [END, -20]]   # under the voice
d["buses"]["sfx"]["gain_db"] = -6.0
json.dump([(f"audio/vo/line{i + 1}.wav", L[i]) for i in range(7)], open(os.path.join(ROOT, "out/vo_place.json"), "w"))
json.dump(d, open(os.path.join(ROOT, "audio/sounddesign.json"), "w"), indent=1)
print(f"ok: {END}s, scenes {SCENE_BEATS} beats, starts {S}, {len(events)} cues, index.html {len(reel) // 1024} KB")
print("fix lands", r1, "zoom out", zo3, "| scene 3 ends", S[3])
