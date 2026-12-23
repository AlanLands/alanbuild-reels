# Post 25 "Your play button is off-centre": optical centring of a triangle (move it by 1/6 of its width).
# Writes index.html (reel), play.html (repo demo), out/cues.json, out/vo_place.json, audio/sounddesign.json.
# Run from the project folder: python3 build/build.py
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BPM, FPS = 103.36, 30            # measured: earshot analyze.py --music
BEAT = 60 / BPM
MUSIC_FROM = 4.647               # 20 ms before beat 7 (4.667): skips the quiet intro, scene cuts sit on the beat grid, the bed's own ending falls in the end card
MUSIC_LEN = 43.964
CHIME_PITCH = 1.94               # chime f0 = G5 +6 c -> A5, the fifth of the bed's key (D major)
TEMPO = 1.08                     # same atempo as audio/vo/make.py
VO = json.load(open(os.path.join(ROOT, "audio/vo/lines.json")))
AL = json.load(open(os.path.join(ROOT, "audio/vo/alignment.json")))
assert len(VO) == 7   # hook, problem, fix, css, examples, catch, cta
# the button in the reel, in px at 1x: circle radius, triangle width and height (flat side left, tip right)
R, W, H = 96, 72, 83
SH = W / 6                                                   # the fix: 1/2 - 1/3 = 1/6 of the width
BACK = lambda sh: R - math.hypot(W / 2 - sh, H / 2)         # a back corner's distance to the circle's edge
TIP = lambda sh: R - W / 2 - sh                              # the tip's distance to the edge
PAD = 120                                                    # the catch: the same triangle in a 120 px wide icon box
assert (TIP(0), round(BACK(0)), TIP(SH), round(BACK(SH)), SH, PAD / 6) == (60, 41, 48, 48, 12, 20)   # the numbers the voice says

def wt(line, word, nth=0):
    """seconds from the start of lineN.wav to the start of `word`"""
    pos, t, i = sum(len(v["text"]) + 1 for v in VO[:line]), VO[line]["text"], -1
    for _ in range(nth + 1):
        i = t.index(word, i + 1)
    cs = AL["character_start_times_seconds"]
    return (cs[pos + i] - cs[pos]) / TEMPO + 0.03

# ---------- timeline: one voice line per scene, scene length rounded up to whole beats ----------
EXTRA = [0, 0, 0, 0, 1, 0, 1]    # extra beats: time to read the third tile, tail on the end card
SCENE_BEATS = [math.ceil((v["dur"] + 0.3) / BEAT) + e for v, e in zip(VO, EXTRA)]
S = [0.0]
for b in SCENE_BEATS:
    S.append(round(S[-1] + b * BEAT, 4))
END = round(S[7], 2)
assert MUSIC_FROM + END <= MUSIC_LEN, "the reel is longer than what is left of the music bed"
L = [0.12] + [round(S[i] + 0.1, 3) for i in range(1, 7)]          # where each voice line starts
W_ = lambda line, word, nth=0: round(L[line] + wt(line, word, nth), 3)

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
def fade(sel, at, d=0.25):          # for the rotated measure lines (they use CSS rotate, so GSAP must not transform them)
    ft(sel, {"opacity": 0}, {"opacity": 1}, at, d, "none")
def hide(sel, at, d=0.2):
    to(sel, {"opacity": 0}, at, d, "none")

# --- scene 1: hook. 60 on both sides and it still looks off; on "Fix" the triangle moves into place
ft("#agl .lb, #agr .lb", {"scale": 1}, {"scale": 1.25, "yoyo": True, "repeat": 1}, 0.35, 0.18, "power2.out"); ev(0.35, "pop", "pop:hook")
fx1 = W_(0, "Fix") - 0.1
hide("#agl, #agr", fx1 - 0.1, 0.15)
ft("#ab", {"--sh": 0}, {"--sh": SH}, fx1, 0.5, "back.out(2)"); ev(fx1, "whoosh", "pay:fix1")
pop("#b1", W_(0, "one"))
# --- scene 2: the box is centred (60 / 60), the triangle is not (tip 60, back corners 41)
hide("#t1, #b1", S[1])
ft("#ab", {"--sh": SH}, {"--sh": 0}, S[1], 0.4, "power2.inOut"); ev(S[1], "whoosh", "pay:back2")
show("#t2a1", W_(1, "Sixty") - 0.05); pop("#agl", W_(1, "Sixty") - 0.05); pop("#agr", W_(1, "sixty") - 0.05)
box = W_(1, "sixty") + 0.2                        # a little before the voice says "Centred", so the line can be read
show("#t2a2", box); fade("#abx", box); ev(box, "pop", "pop:box")
but = W_(1, "tip") - 0.3
assert but - box >= 1.7, "'The box is centred.' is on screen too briefly"
hide("#t2a, #agl, #abx", but)
show("#t2b1", W_(1, "tip") - 0.05); ft("#agr .lb", {"scale": 1}, {"scale": 1.25, "yoyo": True, "repeat": 1}, W_(1, "tip") - 0.05, 0.18, "power2.out"); ev(W_(1, "tip") - 0.05, "pop", "pop:tip")
show("#t2b2", W_(1, "back") - 0.05); fade("#ak1, #ak2", W_(1, "back") - 0.05); pop("#al1", W_(1, "back") - 0.05); pop("#al2", W_(1, "back") + 0.1)
# --- scene 3: the fix. balance point 1/3 in, the box's centre is 1/2 in, so move by 1/6
hide("#t2b", S[2]); show("#t3k", S[2] + 0.05)
show("#t3a", W_(2, "A triangle") - 0.05); pop("#acg", W_(2, "balances") - 0.05)
show("#t3b, #t3c", W_(2, "one third") - 0.05, "pop")
fade("#acl", W_(2, "not half") - 0.05); pop("#acd", W_(2, "not half") - 0.05)
m0, m1 = W_(2, "move"), W_(2, "width") + 0.25
pop("#f1, #f2, #f3", W_(2, "sixth") - 0.05, None); pop("#f4, #f5", W_(2, "width") + 0.05)
ft("#ab", {"--sh": 0}, {"--sh": SH}, m0, round(m1 - m0, 3), "power2.inOut"); ev(m0, "whoosh", "pay:fix3")
now = W_(2, "Now")
assert now > m1 - 0.05 and S[3] - now > 1.2, "the fixed button needs time on screen"
hide("#t3k, #t3a, #t3b, #t3c", now - 0.2); show("#t3d", now - 0.05)
ft("#ab", {"--ok": 0}, {"--ok": 1}, W_(2, "forty-eight") - 0.1, 0.3, "none"); ev(W_(2, "forty-eight") - 0.05, "bell", "bell:fix")
# --- scenes 4 + 5: the line of CSS, then other sizes and directions
show("#tb1", S[3] + 0.02); show("#cb", S[3] + 0.05, "pop"); ev(S[3] - 0.02, "whoosh", "pay:code")
ft("#cb .hl", {"backgroundColor": "rgba(166,239,111,0)", "color": "#e9f5df"}, {"backgroundColor": "#a6ef6f", "color": "#10120e"}, W_(3, "one"), 0.25)
hide("#tb1", S[4] - 0.05); show("#tb2", S[4] + 0.1)
for i, word in enumerate(("size", "left", "down")):
    pop(f"#x{i + 1}", W_(4, word) - 0.25)
# --- scene 6: the catch. 100% is the icon's box: 120 px wide moves it 20, cropped to 72 it moves 12
show("#tc", S[5] + 0.02); ft("#cc", {"opacity": 0, "scale": 0.9}, {"opacity": 1, "scale": 1}, S[5], 0.4, "back.out(1.6)"); ev(S[5] - 0.02, "whoosh", "pay:catch")
BAD, GOOD = {"backgroundColor": "#f0421c", "color": "#ffffff", "borderColor": "#f0421c"}, {"backgroundColor": "#12a150", "color": "#ffffff", "borderColor": "#12a150"}
pct = W_(5, "One hundred") - 0.05
fade("#cbx", pct); show("#ro", pct, "pop")
to("#rp2", BAD, W_(5, "icon") - 0.05, 0.2); ft("#rp2", {"scale": 1}, {"scale": 1.15, "yoyo": True, "repeat": 1}, W_(5, "icon") - 0.05, 0.16, "power2.out"); ev(W_(5, "icon") - 0.05, "pop", "pop:far")
c0 = W_(5, "crop")
show("#cd", c0 - 0.1, "pop")
ft("#C", {"--bw": PAD}, {"--bw": W}, c0, 0.7, "power2.inOut"); to("#rp2", GOOD, c0 + 0.6, 0.25); ev(c0 + 0.6, "bell", "bell:crop")
# --- scene 7: before / after + the ask
ev(S[6] - 0.02, "whoosh", "pay:out")
for i, sel in enumerate(("#d1", "#d2")):
    ft(sel, {"opacity": 0, "y": 40}, {"opacity": 1, "y": 0}, S[6] + 0.02 + i * 0.12, 0.4)
show("#df", S[6] + 0.45); show("#cta", W_(6, "Comment") + 0.25, "bell"); show("#hp", W_(6, "Comment") + 0.8)

# ---------- markup ----------
ODO = lambda nums, expr: f'<span class="odo" data-layout-ignore style="--o: ({expr})"><span data-layout-ignore>' + "".join(f"<b data-layout-ignore>{n}</b>" for n in nums) + "</span></span>"
def BTN(pre=""):      # the play button; ids only on the main one
    i = lambda n: f' id="{pre}{n}"' if pre else ""
    return f'<div class="ic"><div class="tri"></div><div class="bx"{i("bx")}></div><div class="cg"{i("cg")}></div></div>'
MEASURES = (
    '<div class="m cl" id="acl"></div><div class="m cd" id="acd"></div>'
    '<div class="m gl" id="agl"><u class="lb">60</u></div>'
    '<div class="m gr" id="agr"><u class="lb tp">' + ODO(range(60, 47, -1), "var(--sh)") + '</u></div>'
    '<div class="m bk k1" id="ak1"></div><div class="m bk k2" id="ak2"></div>'
    + "".join(f'<u class="m lb bl l{n}" id="al{n}">' + ODO(range(41, 49), f"{R} - hypot({W / 2} - var(--sh), {H / 2}) - {BACK(0):.3f}") + '</u>' for n in (1, 2)))
AB = '<svg viewBox="0 0 256 256"><g transform="translate(128 128) scale(0.68) translate(-128 -128)"><g transform="translate(128 126) scale(0.86) translate(-147.5 -128)"><path fill="#1f4d12" fill-rule="evenodd" d="M38 216 L140 40 H172 V216 H140 V182 H93.7 L74 216 Z M140 102.1 V160 H106.5 Z"/><path fill="#7cc552" fill-rule="evenodd" d="M172 40 H190 A42 42 0 0 1 190 124 H172 Z M172 70 V94 H190 A12 12 0 0 0 190 70 Z"/><path fill="#7cc552" fill-rule="evenodd" d="M172 94 H196 A61 61 0 0 1 196 216 H172 Z M172 124 V186 H196 A31 31 0 0 0 196 124 Z"/></g></g></svg>'
ATTR = 'data-track-index="1" data-track-kind="graphics" data-layout-allow-overlap data-layout-allow-overflow'
def scene(i, a, b, inner):
    return f'<div id="{i}" class="scene clip" data-start="{S[a]}" data-duration="{round(S[b] - S[a], 4)}" {ATTR}>{inner}</div>'
RB = lambda cls, px: f'<div class="rb {cls}" style="width:{px}px"><i></i></div>'
TILES = [
    ("Any size", "calc(100% / 6)", RB("", 44) + RB("", 68) + RB("", 104)),
    ("Points left", "calc(100% / -6)", RB("lf", 150)),
    ("Points down", "0 calc(100% / 6)", RB("dn", 150)),
]
scenes = [
    scene("A", 0, 3,
        '<div class="tt" id="t1"><div>Your play button<br>is <b>off-centre.</b></div></div>'
        '<div class="tt" id="t2a"><div id="t2a1"><b>60</b>px left · <b>60</b>px right</div><div id="t2a2">The box is <b class="ok">centred.</b></div></div>'
        '<div class="tt" id="t2b"><div id="t2b1">Tip: <b>60</b> from the edge</div><div id="t2b2">Back corners: <b class="bad">41</b></div></div>'
        '<div class="tt" id="t3"><small id="t3k">The fix</small><div class="fx"><span id="t3a">A triangle balances</span><br><span id="t3b"><em>1/3</em> of the way in,</span> <span id="t3c">not 1/2</span></div><div class="fx" id="t3d">Every corner: <b class="ok">48</b></div></div>'
        f'<div class="pb" id="ab">{BTN("a")}{MEASURES}</div>'
        '<div class="pill" id="b1">Fix: <b>1 line</b> of CSS</div>'
        '<div id="b3"><span id="f1">72</span><span id="f2">÷</span><span id="f3">6</span><span id="f4">=</span><span id="f5">12px</span></div>'),
    scene("B", 3, 5,
        '<div class="tt one" id="tb1"><div><b class="ok">1 line</b> of CSS</div></div><div class="tt one" id="tb2"><div>Any size. Any direction.</div></div>'
        '<div class="code" id="cb"><code class="dim">/* 100% = the icon\'s width */</code><code>.play svg {</code><code>  <span class="hl">translate: calc(100% / 6);</span></code><code>}</code></div>'
        '<div id="ex">' + "".join(f'<div class="tile" id="x{i + 1}"><div class="st">{h}</div><b>{n}</b><code>{c}</code></div>' for i, (n, c, h) in enumerate(TILES)) + '</div>'),
    scene("C", 5, 6,
        '<div class="tt one" id="tc"><div>One <b>catch.</b></div></div>'
        f'<div class="pb" id="cc">{BTN("c")}</div>'
        '<div id="ro"><div class="rp" id="rp1">icon box&nbsp;' + ODO(range(PAD, W - 1, -1), f"{PAD} - var(--bw)") + 'px</div><div class="rp" id="rp2">moves&nbsp;' + ODO(range(PAD // 6, W // 6 - 1, -1), f"({PAD} - var(--bw)) / 6") + 'px</div></div>'
        f'<div class="code" id="cd"><code class="dim">/* crop the box to the triangle */</code><code>&lt;svg <span class="hl on">viewBox="0 0 {W} {H}"</span>&gt;</code></div>'),
    scene("D", 6, 7,
        f'<div class="ba" id="d1"><b class="bad">Before</b><div class="pb">{BTN()}</div></div><div class="ba" id="d2"><b class="ok">After</b><div class="pb" style="--sh:{SH:g}">{BTN()}</div></div>'
        '<div id="df">translate: calc(100% / 6);</div>'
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
#t1 { font-family: "Fraunces"; font-size: 92px; line-height: 96px; font-weight: 700; letter-spacing: -0.035em; white-space: nowrap; }
#t2a, #t2b { font-size: 58px; line-height: 84px; font-weight: 800; letter-spacing: -0.035em; white-space: nowrap; }
#t2a > div, #t2b > div, #t3k, #t3 span, #t3d, #b1, #b3 span, #tb1, #tb2, #tc, .tile, #cb, #cd, #cc, #ro, #d1, #d2, #df, #cta, #hp { opacity: 0; }
#t3 { height: 230px; justify-content: flex-start; }
#t3 small { font-size: 34px; line-height: 50px; font-weight: 750; letter-spacing: 0.16em; text-transform: uppercase; color: #2f7a16; }
#t3 .fx { font-family: "Fraunces"; font-size: 66px; line-height: 88px; font-weight: 700; letter-spacing: -0.03em; white-space: nowrap; }
#t3 span { display: inline-block; } #t3 em { font-style: normal; color: #7c3aed; }
#t3d { position: absolute; left: 0; width: 810px; top: 60px; font-size: 84px !important; }
.pill { position: absolute; left: 215px; width: 650px; top: 1356px; height: 104px; border-radius: 999px; background: #14140f; color: #fff; display: flex; align-items: center; justify-content: center; gap: 14px; font-size: 46px; font-weight: 750; letter-spacing: -0.02em; }
.pill b, #cta b { color: #10120e; background: #a6ef6f; border-radius: 12px; padding: 2px 14px; font-weight: 800; }
#b3 { position: absolute; left: 135px; width: 810px; top: 1350px; height: 116px; display: flex; align-items: center; justify-content: center; gap: 26px; font-size: 92px; font-weight: 800; letter-spacing: -0.04em; }
#b3 span { display: inline-block; } #f5 { color: #fff; background: #7c3aed; border-radius: 22px; padding: 0 22px; line-height: 108px; }
/* the play button: every size is 1x px times --u. --sh = how far the icon is moved, --bw = the icon box's width (plain numbers, so one tween moves everything) */
.pb { --u: 1; --sh: 0; --bw: 72; --ok: 0; position: relative; flex: none; width: calc(192px * var(--u)); height: calc(192px * var(--u)); border-radius: 50%; background: #17360f; box-shadow: 0 calc(8px * var(--u)) calc(18px * var(--u)) rgba(20,40,20,0.28), inset 0 0 0 calc(2px * var(--u)) rgba(166,239,111,0.22); }
.ic { position: absolute; left: calc((96 - var(--bw) / 2) * 1px * var(--u)); top: calc(54.5px * var(--u)); width: calc(var(--bw) * 1px * var(--u)); height: calc(83px * var(--u)); translate: calc(var(--sh) * 1px * var(--u)) 0; }
.tri { position: absolute; left: 50%; top: 0; width: calc(72px * var(--u)); height: 100%; margin-left: calc(-36px * var(--u)); background: #a6ef6f; clip-path: polygon(0 0, 100% 50%, 0 100%); }
.bx { position: absolute; inset: 0; border: calc(1.3px * var(--u)) dashed #fff; opacity: 0; }
.cg { position: absolute; left: calc((var(--bw) / 2 - 12) * 1px * var(--u)); top: 50%; width: calc(9px * var(--u)); height: calc(9px * var(--u)); margin: calc(-4.5px * var(--u)); border-radius: 50%; background: #7c3aed; box-shadow: 0 0 0 calc(1.4px * var(--u)) #fff; opacity: 0; }
#ab { position: absolute; left: 252px; top: 742px; --u: 3; }
/* measurements, drawn in the button's own units so they follow --sh */
.m { position: absolute; pointer-events: none; }
.cl { left: calc(95.3px * var(--u)); top: calc(14px * var(--u)); width: 0; height: calc(164px * var(--u)); border-left: calc(1.4px * var(--u)) dashed #fff; opacity: 0; }
.cd { left: calc(96px * var(--u)); top: calc(96px * var(--u)); width: calc(9px * var(--u)); height: calc(9px * var(--u)); margin: calc(-4.5px * var(--u)); border-radius: 50%; background: #2563eb; box-shadow: 0 0 0 calc(1.4px * var(--u)) #fff; opacity: 0; }
.gl, .gr, .bk { height: calc(1.6px * var(--u)); margin-top: calc(-0.8px * var(--u)); background: #fff; }
.gl::before, .gl::after, .gr::before, .gr::after, .bk::before, .bk::after { content: ""; position: absolute; top: calc(-3px * var(--u)); width: calc(1.6px * var(--u)); height: calc(7.6px * var(--u)); background: #fff; }
.gl::after, .gr::after, .bk::after { right: 0; }
.gl { left: 0; top: calc(96px * var(--u)); width: calc((60 + var(--sh)) * 1px * var(--u)); }
.gr { left: calc((132 + var(--sh)) * 1px * var(--u)); top: calc(96px * var(--u)); width: calc((60 - var(--sh)) * 1px * var(--u)); }
.bk { left: calc((60 + var(--sh)) * 1px * var(--u)); width: calc((96 - hypot(36 - var(--sh), 41.5)) * 1px * var(--u)); transform-origin: 0 50%; opacity: 0; }
.k1 { top: calc(54.5px * var(--u)); rotate: atan2(-41.5, var(--sh) - 36); }
.k2 { top: calc(137.5px * var(--u)); rotate: atan2(41.5, var(--sh) - 36); }
.lb { display: flex; align-items: center; justify-content: center; position: absolute; height: calc(21px * var(--u)); min-width: calc(31px * var(--u)); padding: 0 calc(4px * var(--u)); border-radius: calc(10px * var(--u)); background: #fff; color: #14140f; font-size: calc(13.5px * var(--u)); font-weight: 800; letter-spacing: -0.02em; text-decoration: none; box-shadow: 0 calc(1.5px * var(--u)) calc(4px * var(--u)) rgba(0,0,0,0.3); }
.gl .lb, .gr .lb { left: 50%; margin-left: calc(-15.5px * var(--u)); top: calc(-28px * var(--u)); }
.tp { background: color-mix(in srgb, #12a150 calc(var(--ok) * 100%), #fff); color: color-mix(in srgb, #fff calc(var(--ok) * 100%), #14140f); }
.bl { left: calc((10 + var(--sh) * 0.6) * 1px * var(--u)); color: #fff; background: color-mix(in srgb, #12a150 calc(var(--ok) * 100%), #f0421c); opacity: 0; }
.l1 { top: calc(30px * var(--u)); } .l2 { top: calc(141px * var(--u)); }
/* a number that rolls: the strip moves by --o lines */
.odo { display: block; height: 1em; line-height: 1; overflow: hidden; }
.odo > span { display: block; transform: translateY(calc(var(--o) * -1em)); }
.odo b { display: block; height: 1em; font-weight: inherit; text-align: center; }
/* code cards */
.code { position: absolute; left: 135px; width: 810px; border-radius: 34px; background: #10120e; color: #e9f5df; padding: 30px 36px; box-shadow: 0 18px 40px rgba(20,40,20,0.25); }
.code code { display: block; font-family: "SFMono"; font-size: 36px; line-height: 56px; font-weight: 600; white-space: pre; }
.code .dim { opacity: 0.55; } .hl { border-radius: 10px; padding: 3px 8px; margin: 0 -8px; } .hl.on { background: #a6ef6f; color: #10120e; margin: 0; }
#cb { top: 575px; } #cd { top: 1190px; padding: 26px 36px; }
/* scene 5: the same line at other sizes and directions (these use the real line) */
#ex { position: absolute; left: 135px; width: 810px; top: 965px; display: flex; gap: 20px; }
.tile { flex: 1; display: flex; flex-direction: column; align-items: center; }
.tile .st { height: 240px; display: flex; align-items: center; justify-content: center; gap: 12px; }
.tile > b { margin-top: 14px; font-size: 40px; line-height: 52px; font-weight: 800; letter-spacing: -0.03em; white-space: nowrap; }
.tile > code { font-family: "SFMono"; font-size: 28px; line-height: 44px; font-weight: 650; letter-spacing: -0.03em; color: #2f7a16; white-space: nowrap; }
.rb { flex: none; aspect-ratio: 1; display: grid; place-items: center; border-radius: 50%; background: #17360f; box-shadow: 0 8px 18px rgba(20,40,20,0.28); }
.rb > i { width: 37.5%; aspect-ratio: 72 / 83; background: #a6ef6f; clip-path: polygon(0 0, 100% 50%, 0 100%); translate: calc(100% / 6); }
.rb.lf > i { clip-path: polygon(100% 0, 0 50%, 100% 100%); translate: calc(100% / -6); }
.rb.dn > i { width: 43.2%; aspect-ratio: 83 / 72; clip-path: polygon(0 0, 100% 0, 50% 100%); translate: 0 calc(100% / 6); }
/* scene 6: --sh follows the icon box's width, like the real line does */
#C { --bw: 120; }
#cc { position: absolute; left: 338px; top: 585px; --u: 2.1; --bw: inherit; --sh: calc(var(--bw) / 6); }
#cc .bx { border-color: #ffd9cf; }
#ro { position: absolute; left: 135px; width: 810px; top: 1050px; height: 76px; display: flex; align-items: center; justify-content: center; gap: 20px; }
.rp { height: 76px; padding: 0 28px; border-radius: 999px; background: #fff; border: 3px solid #14140f; display: flex; align-items: center; font-size: 38px; font-weight: 750; letter-spacing: -0.02em; white-space: nowrap; }
.rp .odo { min-width: 1.2em; } #rp1 .odo { min-width: calc((1.2 + 0.55 * clamp(0, var(--bw) - 99, 1)) * 1em); } .rp .odo b { text-align: right; }
/* scene 7 */
.ba { position: absolute; top: 432px; width: 375px; display: flex; flex-direction: column; align-items: center; gap: 16px; }
.ba > b { font-size: 46px; line-height: 56px; font-weight: 800; letter-spacing: -0.03em; }
.ba .pb { --u: 1.85; } #d1 { left: 135px; } #d2 { left: 570px; }
#df { position: absolute; left: 135px; width: 810px; top: 912px; height: 100px; border-radius: 26px; background: #10120e; color: #a6ef6f; display: flex; align-items: center; justify-content: center; font-family: "SFMono"; font-size: 44px; font-weight: 650; white-space: nowrap; }
#cta { position: absolute; left: 135px; width: 810px; top: 1062px; height: 112px; border-radius: 999px; background: #14140f; color: #fff; display: flex; align-items: center; justify-content: center; gap: 14px; font-size: 41px; font-weight: 650; letter-spacing: -0.02em; white-space: nowrap; }
#hp { position: absolute; left: 135px; width: 810px; top: 1224px; height: 80px; display: flex; align-items: center; justify-content: center; gap: 18px; font-size: 44px; font-weight: 800; letter-spacing: -0.03em; color: #1f4d12; }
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
{chr(10).join(js)}
window.__timelines = window.__timelines || {{}};
window.__timelines["main"] = tl;
</script>
</body>
</html>
"""
open(os.path.join(ROOT, "index.html"), "w").write(reel)

# ---------- repo demo: the real CSS, with a size slider ----------
demo = open(os.path.join(ROOT, "build/play.src.html")).read()
open(os.path.join(ROOT, "play.html"), "w").write(demo)

# ---------- cues + sound design ----------
cues = {"_doc": f"AlanBuild post 25 cues ({FPS} fps), generated by build/build.py", "fps": FPS, "bpm": BPM, "total": round(END * FPS),
        "acts": {"stage": {"from": 0, "dur": round(S[6] * FPS)}, "outro": {"from": round(S[6] * FPS), "dur": round(END * FPS) - round(S[6] * FPS)}},
        "cue": {"drop": 0.0, "logo": round(S[6] * FPS)},
        "events": [{"f": round(t * FPS), "kind": k, "weight": 0.6, "id": i} for t, k, i in sorted(events)]}
json.dump(cues, open(os.path.join(ROOT, "out/cues.json"), "w"), indent=1)
d = json.load(open(os.path.join(ROOT, "audio/sounddesign.json")))
d["_doc"] = f"AlanBuild post 25 (play button). Clone voice. New bed jazzfunk-25 ({BPM} BPM, D major), from beat 7 to its own ending."
d["duration"] = END
d["samples"]["lg.chime"].update(pitch=CHIME_PITCH, _about="chime tuned to A, the fifth of the bed's key (D major)")
d["music"] = {"file": "audio/assets/music/jazzfunk-25.wav", "src_bpm": BPM, "target_bpm": BPM, "stretch": "none", "gain_db": 0.0,
              "segments": [{"label": "body", "src_from": MUSIC_FROM, "src_to": round(MUSIC_FROM + END, 3), "at": 0.0, "fade_in": 0.01, "fade_out": 0.3}]}
MUSIC_DB = -12
d["buses"]["music"]["auto"] = [[0, MUSIC_DB], [END - 1.0, MUSIC_DB], [END, MUSIC_DB - 10]]   # under the voice; this bed is brighter than post 24's
d["buses"]["sfx"]["gain_db"] = -6.0
json.dump([(f"audio/vo/line{i + 1}.wav", L[i]) for i in range(7)], open(os.path.join(ROOT, "out/vo_place.json"), "w"))
json.dump(d, open(os.path.join(ROOT, "audio/sounddesign.json"), "w"), indent=1)
print(f"ok: {END}s, scenes {SCENE_BEATS} beats, starts {S}, {len(events)} cues, index.html {len(reel) // 1024} KB")
print("box", box, "but", but, "| tip", W_(1, "tip"), "| back", W_(1, "back"))
print("hook fix", fx1, "| move", m0, "->", m1, "| now", now, "| scene 3 ends", S[3], "| crop", c0, "| scene 6 ends", S[6])
