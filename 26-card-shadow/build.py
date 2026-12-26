# Post 26 "Your card shadow is too dark" (v2): one big product card with a before/after divider, a close-up of the edge,
# the fix (25% black / 4px blur -> 8% black / 24px blur), a wall of cards, the line of CSS. Word-by-word captions.
# Writes index.html (reel), shadow.html (repo demo), out/cues.json, out/vo_place.json, audio/sounddesign.json.
# Run from the project folder: python3 build/build.py   (v1 = build/v1/)
import json, math, os, wave

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BPM, FPS = 112.35, 30            # measured: earshot analyze.py --music
MUSIC_FROM = 4.392               # skips the bed's quiet intro (beat 9, a bar start)
MUSIC_LEN = 48.013
CHIME_PITCH = 1.94               # chime f0 = G5 +6 c -> A5, the root of the bed's key (A major)
VO = json.load(open(os.path.join(ROOT, "audio/vo/lines.json")))
WD = json.load(open(os.path.join(ROOT, "audio/vo/words.json")))   # [word, start, end] for every word of the take (from the ElevenLabs connector)
assert len(VO) == 7   # hook, problem, fix, lifted, every card, the line, ask
# the shadow: 8px down in both states; black % and blur px, before -> after
Y, A0, A1, B0, B1 = 8, 25, 8, 4, 24
LINE = f"box-shadow: 0 {Y}px {B1}px rgb(0 0 0 / {A1}%);"
SAID = " ".join(v["text"] for v in VO)
for phrase in (f"{A0}% black", f"black down to {A1}%", f"blur up to {B1} pixels"):
    assert phrase in SAID, f"the voice does not say '{phrase}'"   # the numbers on screen are the numbers the voice says

# ---------- timeline: the voice is ONE uncut take, placed once. A scene starts in the middle of the pause before its line. ----------
VO_AT, TAIL = 0.1, 0.75
with wave.open(os.path.join(ROOT, "audio/vo/take.wav")) as w:
    TAKE = w.getnframes() / w.getframerate()
END = round(math.ceil((VO_AT + TAKE + TAIL) * FPS) / FPS, 4)
S = [0.0] + [round(VO_AT + (VO[i - 1]["end"] + VO[i]["start"]) / 2, 3) for i in range(1, 7)] + [END]
assert MUSIC_FROM + END <= MUSIC_LEN, "the reel is longer than what is left of the music bed"

def words(i):
    """[(word, second in the reel)] for voice line i"""
    k = sum(len(v["text"].split(" ")) for v in VO[:i])
    return [(wd, round(VO_AT + a, 3)) for wd, a, _ in WD[k:k + len(VO[i]["text"].split(" "))]]
def W_(i, word, nth=0):
    return [t for wd, t in words(i) if wd.strip(".,?!").lower() == word.lower()][nth]

js, events = [], []
def ft(sel, a, b, at, d=0.3, ease="power3.out"):
    js.append(f'tl.fromTo("{sel}", {json.dumps(a)}, {json.dumps({**b, "duration": round(d, 3), "ease": ease, "immediateRender": False})}, {round(at, 3)});')
def to(sel, b, at, d=0.3, ease="power3.out"):
    js.append(f'tl.to("{sel}", {json.dumps({**b, "duration": d, "ease": ease})}, {round(at, 3)});')
def st(sel, b, at):
    js.append(f'tl.set("{sel}", {json.dumps(b)}, {round(at, 3)});')
def ev(at, kind, name):
    events.append((round(at, 3), kind, name))
def show(sel, at, kind=None, y=24):
    ft(sel, {"opacity": 0, "y": y}, {"opacity": 1, "y": 0}, at)
    kind and ev(at, kind, f"{kind}:{sel}")
def pop(sel, at, kind="pop"):
    ft(sel, {"opacity": 0, "scale": 0.5}, {"opacity": 1, "scale": 1}, at, 0.35, "back.out(2.2)")
    kind and ev(at, kind, f"{kind}:{sel}")
def hide(sel, at, d=0.15):
    to(sel, {"opacity": 0}, at, d, "none")

# the card on screen: x 210-870, y 652-1232 (1x card 330 x 290, shown at 2x). The divider's handle sits at its middle.
CY = 942
def drag(a, b, at, d, ease="power2.inOut"):
    """the cursor drags the divider from x=a to x=b; the label of the side that grows gets bigger"""
    ft("#cam", {"--dx": a}, {"--dx": b}, at, d, ease); ft("#cur", {"x": a - 6}, {"x": b - 6}, at, d, ease)
    k = lambda x: round(0.82 + 0.36 * (x - 190) / 600, 3)     # 0.82 .. 1.18 across the card
    ft("#n25", {"scale": k(a)}, {"scale": k(b)}, at, d, ease); ft("#n8", {"scale": k(730 - a + 250)}, {"scale": k(730 - b + 250)}, at, d, ease)

# --- scene 1: hook. Left of the divider = 25% black, right = 8%. On "One line" the cursor wipes the dark shadow away.
st("#cam", {"transformOrigin": "0 0"}, 0); st("#cur", {"x": 534, "y": CY - 2}, 0)
drag(540, 770, 0.3, 0.8); ev(0.3, "tap", "tap:grab")
f0 = W_(0, "One") - 0.15
drag(770, 190, f0, 0.9, "power3.inOut"); ev(f0, "whoosh", "pay:fix"); ev(f0 + 0.75, "bell", "bell:fixed")
assert f0 + 0.9 <= S[1] - 0.2
# --- scene 2: the problem. Punch in on the card's bottom-left corner: the 25% shadow is a hard band under the edge.
Z = 2.6
ZOOM = {"scale": Z, "x": round(150 - Z * 210, 1), "y": round(800 - Z * 1232, 1)}   # the corner lands at x 150, y 800
hide("#t1, #nb, #dv, #cur", S[1], 0.1); st("#cam", {"--dx": 1100}, S[1])
ft("#cam", {"scale": 1, "x": 0, "y": 0}, ZOOM, S[1], 0.55, "power3.inOut"); ev(S[1], "whoosh", "pay:zoom")
t25, edge, hold = W_(1, "25%") - 0.05, W_(1, "See") - 0.1, W_(2, "black")   # the close-up's title stays until "black" in the next line
show("#t2a", t25, "pop"); show("#t2b", edge, "pop")
assert t25 >= S[1] + 0.5 and hold - edge >= 1.2, "'A hard, dark edge.' is on screen too briefly"
# --- scene 3: the fix. Black 25 -> 8 in the close-up, then the camera pulls back while the blur goes 4 -> 24.
hide("#t2", hold - 0.12, 0.12); show("#ch", S[2] + 0.05); show("#t3", hold + 0.03)
a0, a1 = W_(2, "down") - 0.1, W_(2, "8%") + 0.5
ft("#Ain", {"--a": A0}, {"--a": A1}, a0, a1 - a0, "power2.inOut"); ev(a0, "pop", "pop:black")
p0 = W_(2, "and") - 0.25
hide("#t3", p0, 0.12)
ft("#cam", ZOOM, {"scale": 1, "x": 0, "y": 0}, p0, 0.8, "power3.inOut"); ev(p0, "whoosh", "pay:back")
show("#t4", p0 + 0.8)   # after the camera is back: during the move the card passes under the title
b0, b1 = W_(2, "up") - 0.1, W_(2, "24") + 0.6
ft("#Ain", {"--bl": B0}, {"--bl": B1}, b0, b1 - b0, "power2.inOut"); ev(b0, "pop", "pop:blur")
assert a1 <= p0 + 0.3 and p0 + 0.8 <= b1 and b1 <= S[3] + 0.1, "the fix does not fit its line"
# --- scene 4: the fixed card. Slow push-in, the two values turn green.
now = W_(3, "Now")
hide("#t4", now - 0.12, 0.1); show("#t5", now)
lift = W_(3, "lifted") - 0.1
ft("#Ain", {"--ok": 0}, {"--ok": 1}, lift, 0.3, "none"); ev(lift, "bell", "bell:lift")
ft("#cam", {"scale": 1, "x": 0, "y": 0}, {"scale": 1.07, "x": round(-0.07 * 540, 1), "y": round(-0.07 * CY, 1)}, S[3], S[4] - S[3], "none")
# --- scene 5: a wall of cards. They start with the dark shadow and get the fixed one in a wave.
st("#Ain", {"opacity": 0}, S[4]); ev(S[4] - 0.02, "whoosh", "pay:wall")
st("#wall", {"transformPerspective": 2400, "rotationX": 44, "rotationZ": -14, "scale": 0.9}, 0)
ft("#wall", {"y": 90}, {"y": -30}, S[4], S[5] - S[4], "none")
show("#tw", S[4] + 0.03)
w0 = S[4] + 0.3
js.append(f'tl.fromTo(".wz", {{"--a": {A0}, "--bl": {B0}}}, {{"--a": {A1}, "--bl": {B1}, duration: 0.4, ease: "power2.inOut", stagger: 0.02, immediateRender: false}}, {round(w0, 3)});')
ev(w0, "pop", "pop:wave"); ev(w0 + 0.75, "bell", "bell:wave")
assert w0 + 0.4 + 23 * 0.02 <= S[5] - 0.4, "the fixed wall needs time on screen"
# --- scene 6: the line of CSS
ev(S[5] - 0.02, "whoosh", "pay:code"); show("#tk", S[5] + 0.03)
ft("#kc", {"opacity": 0, "y": 40, "scale": 0.96}, {"opacity": 1, "y": 0, "scale": 1}, S[5], 0.35, "back.out(1.6)")
h0 = W_(5, "one") - 0.1
for i in range(3):
    ft(f"#h{i + 1}", {"backgroundColor": "rgba(166,239,111,0)", "color": "#e9f5df"}, {"backgroundColor": "#a6ef6f", "color": "#10120e"}, h0 + i * 0.2, 0.2)
    pop(f"#g{i + 1}", h0 + i * 0.2)
sv = W_(5, "CSS") + 0.25   # a little before "Save it": the next line starts 0.05 s after it
pop("#sv", sv, "bell"); assert S[6] - sv >= 0.8
# --- scene 7: the ask, on the first scene's layout (the last frame = the first frame, so the reel loops)
ev(S[6] - 0.02, "whoosh", "pay:out")
st("#Ain", {"opacity": 1, "--a": A0, "--bl": B0, "--ok": 0}, S[6]); st("#cam", {"scale": 1, "x": 0, "y": 0, "--dx": 540}, S[6])
st("#nb, #dv, #cur", {"opacity": 1}, S[6]); st("#ch, #t5", {"opacity": 0}, S[6])
show("#t7", S[6] + 0.03)
g1 = min(S[6] + 0.35, END - 2.56)   # the last drag must end before the reel does
assert g1 >= S[6] + 0.15
drag(540, 300, g1, 0.85); ev(g1, "tap", "tap:grab2"); drag(300, 740, g1 + 0.9, 0.95); drag(740, 540, g1 + 1.9, 0.55)
assert g1 + 2.45 <= END - 0.1

# ---------- captions: one pill, the words turn dark as they are said ----------
CAP = [   # per voice line: (what the pill shows, {index of a shown word: how many spoken words it stands for}); "24px." = "24 pixels."
    [("Your card shadow is too dark.", {}), ("One line of CSS fixes it.", {})],
    [(f"This shadow is {A0}% black.", {}), ("See the hard edge?", {})],
    [(f"Take the black down to {A1}%,", {}), (f"and the blur up to {B1}px.", {5: 2})],
    [("Now the card looks", {}), ("lifted off the page.", {})],
    [("It works on every card.", {})],
    [("It's one line of CSS.", {}), ("Save it.", {})],
    [("Comment REPO,", {}), ("and I'll send you the demo.", {})],
]
flat = []
for i, chunks in enumerate(CAP):
    ws, j = words(i), 0
    for text, multi in chunks:
        item = []
        for n, dw in enumerate(text.split(" ")):
            item.append((dw, ws[j][1])); j += multi.get(n, 1)
        flat.append(item)
    assert j == len(ws), f"the captions of line {i + 1} do not cover its words"
caps = []
for k, item in enumerate(flat):
    t1 = flat[k + 1][0][1] - 0.06 if k + 1 < len(flat) else None
    k and st(f"#cp{k}", {"opacity": 1}, item[0][1] - 0.06)
    t1 and st(f"#cp{k}", {"opacity": 0}, t1)
    for n, (dw, t) in enumerate(item):
        st(f"#cw{k}_{n}", {"color": "#14140f", "backgroundColor": "#a6ef6f"}, t)
        n + 1 < len(item) and st(f"#cw{k}_{n}", {"backgroundColor": "rgba(166,239,111,0)"}, item[n + 1][1])
    caps.append(f'<div class="cap" id="cp{k}"{"" if k else " style=\"opacity:1\""}><div class="cpi">' + "".join(f'<span id="cw{k}_{n}">{dw}</span>' for n, (dw, _) in enumerate(item)) + '</div></div>')

# ---------- markup ----------
PROD = [   # (Pexels photo id, name, price, where the photo is cropped)
    (4296075, "Sneakers", 89, "50% 58%"), (10260111, "Sunglasses", 48, "60% 12%"), (5754116, "Flower vase", 22, "70% 45%"),
    (18646117, "Porcelain set", 120, "50% 70%"), (31410610, "Desk lamp", 59, "50% 40%"), (13092315, "Pink chair", 140, "50% 60%"),
    (11112728, "Oak chair", 180, "50% 50%"), (38986380, "Table lamp", 95, "40% 60%"), (35632442, "Armchair", 320, "50% 60%"),
    (3394650, "Headphones", 129, "50% 50%"), (29904622, "Stone vase", 35, "50% 55%"), (12269762, "Lounge chair", 260, "50% 55%"),
]
for p in PROD:
    assert os.path.exists(os.path.join(ROOT, f"assets/img/{p[0]}.jpg")), f"photo {p[0]} is missing in assets/img"
CARD = lambda p: (f'<div class="card"><div class="ph" style="background-image:url(assets/img/{p[0]}.jpg);background-position:{p[3]}"></div>'
                  f'<div class="tx"><div><b data-layout-ignore>{p[1]}</b><span data-layout-ignore>From ${p[2]}</span></div><i class="plus"></i></div></div>')
ODO = lambda nums, expr: f'<span class="odo" data-layout-ignore style="--o: ({expr})"><span data-layout-ignore>' + "".join(f"<b data-layout-ignore>{n}</b>" for n in nums) + "</span></span>"
CHIP = lambda i, name, odo, unit: f'<div class="chip" id="c{i}"><span>{name}</span><span class="v">{odo}<u>{unit}</u></span></div>'
AB = '<svg viewBox="0 0 256 256"><g transform="translate(128 128) scale(0.68) translate(-128 -128)"><g transform="translate(128 126) scale(0.86) translate(-147.5 -128)"><path fill="#1f4d12" fill-rule="evenodd" d="M38 216 L140 40 H172 V216 H140 V182 H93.7 L74 216 Z M140 102.1 V160 H106.5 Z"/><path fill="#7cc552" fill-rule="evenodd" d="M172 40 H190 A42 42 0 0 1 190 124 H172 Z M172 70 V94 H190 A12 12 0 0 0 190 70 Z"/><path fill="#7cc552" fill-rule="evenodd" d="M172 94 H196 A61 61 0 0 1 196 216 H172 Z M172 124 V186 H196 A31 31 0 0 0 196 124 Z"/></g></g></svg>'
CHEV = '<svg viewBox="0 0 24 24"><path d="M9 6l-5 6 5 6M15 6l5 6-5 6" fill="none" stroke="#14140f" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CUR = '<svg id="cur" viewBox="0 0 28 28"><path d="M5 3v19l5-4.6 3.4 7.6 3.2-1.4-3.4-7.5 6.8-.3z" fill="#14140f" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/></svg>'
UP = '<svg class="ar" viewBox="0 0 40 64"><path d="M20 62V8M6 22L20 6l14 16" fill="none" stroke="#f0421c" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>'
MARK = '<svg viewBox="0 0 24 24"><path d="M6 3h12v18l-6-4.5L6 21z" fill="#a6ef6f"/></svg>'
ATTR = 'data-track-index="1" data-track-kind="graphics" data-layout-allow-overlap data-layout-allow-overflow'
def clip(i, a, b, inner, attr=ATTR):
    return f'<div id="{i}" class="scene clip" data-start="{a}" data-duration="{round(b - a, 4)}" {attr}>{inner}</div>'
WALL = [PROD[(i * 5 + 3) % 12] for i in range(24)]   # 4 x 6; the sneakers land in row 3, column 2
assert WALL[9] is PROD[0]
scenes = [
    clip("A", 0, END, '<div id="Ain">'
        f'<div id="cam"><div class="ly" id="la"><div class="slot"><div class="cw z2 fx">{CARD(PROD[0])}</div></div></div>'
        f'<div class="ly" id="lb"><div class="slot"><div class="cw z2">{CARD(PROD[0])}</div></div></div>'
        f'<div id="dv"><i></i><b>{CHEV}</b></div></div>'
        '<div class="tt" id="t1"><div>Your card shadow</div><div>is <b class="bad">too dark.</b></div></div>'
        f'<div class="lz" id="t2"><div id="t2a">{UP}<div class="big"><b class="bad">{A0}%</b> black</div></div><div class="sub" id="t2b">A hard, dark edge.</div></div>'
        '<div class="lz" id="t3"><div class="big"><b class="ok">Less</b> black.</div></div>'
        '<div class="tt" id="t4"><div>Less black.</div><div><b class="ok">More blur.</b></div></div>'
        '<div class="tt" id="t5"><div><b class="ok">Lifted</b> off</div><div>the page.</div></div>'
        f'<div class="tt" id="t7"><div>Comment <b class="repo">REPO</b></div><div class="s7"><span id="lg">{AB}</span>I\'ll send you the demo. Free.</div></div>'
        f'<div id="nb"><div class="nl" id="n25"><b class="bad">{A0}%</b> black</div><div class="nl" id="n8"><b class="ok">{A1}%</b> black</div></div>'
        '<div id="ch">' + CHIP(1, "Black", ODO(range(A0, A1 - 1, -1), f"{A0} - var(--a)"), "%") + CHIP(2, "Blur", ODO(range(B0, B1 + 1), f"var(--bl) - {B0}"), "px") + '</div>'
        + CUR + '</div>'),
    clip("W", S[4], S[5], '<div id="wm"><div id="wall">' + "".join(f'<div class="cw wz">{CARD(p)}</div>' for p in WALL) + '</div></div>'
        '<div class="tt" id="tw"><div>Works on</div><div><b class="ok">every card.</b></div></div>'),
    clip("K", S[5], S[6], '<div class="tt one" id="tk"><div><b class="ok">1 line</b> of CSS.</div></div>'
        f'<div class="code" id="kc"><code>.card {{</code><code>  box-shadow: <span class="hl" id="h1">0 {Y}px</span> <span class="hl" id="h2">{B1}px</span></code>'
        f'<code>    <span class="hl" id="h3">rgb(0 0 0 / {A1}%)</span><span class="sc">;</span></code><code>}}</code></div>'
        f'<div id="lg3"><span class="lc" id="g1">{Y}px down</span><span class="lc" id="g2">{B1}px blur</span><span class="lc" id="g3">{A1}% black</span></div>'
        f'<div id="sv">{MARK}Save it</div>'),
    clip("CP", 0, END, "".join(caps), 'data-track-index="3" data-track-kind="captions" data-layout-allow-overlap data-layout-allow-overflow'),
]

CSS = r"""
@font-face { font-family: "SF"; src: url('assets/fonts/SFNS.ttf') format('truetype'); font-weight: 1 1000; }
@font-face { font-family: "SFMono"; src: url('assets/fonts/SFNSMono.ttf') format('truetype'); font-weight: 1 1000; }
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1080px; height: 1920px; overflow: hidden; background: #f4f4ef; }
/* --a = how black the shadow is (%), --bl = its blur (px), --ok = the value chips turn green, --dx = where the divider is (px).
   Plain numbers, so one tween moves the shadow, the chips and the digits. */
#root { position: relative; width: 100%; height: 100%; font-family: "SF"; color: #14140f; --a: __A1__; --bl: __B1__; --ok: 0; }
/* light studio page: bright in the middle where the card sits, sage at the top and bottom */
.bg { position: absolute; inset: 0; background:
  radial-gradient(90% 44% at 50% 49%, #fcfcf9 0%, #f4f4ef 60%, rgba(244,244,239,0) 100%),
  linear-gradient(180deg, #bfd0b8 0%, #e9ede4 21%, #f4f4ef 50%, #e9ede4 79%, #b9cbb1 100%); }
.scene { position: absolute; inset: 0; }
#Ain { position: absolute; inset: 0; --a: __A0__; --bl: __B0__; }
/* the camera. Two copies of the card: #lb (left of the divider) has the live shadow, #la (right of it) always has the fixed one. */
#cam { position: absolute; inset: 0; --dx: 540; }
.ly { position: absolute; inset: 0; }
#la { clip-path: inset(0 0 0 calc(var(--dx) * 1px)); }
#lb { clip-path: inset(0 calc(1080px - var(--dx) * 1px) 0 0); }
.slot { position: absolute; left: 210px; top: 652px; width: 660px; height: 580px; }
.z2 { zoom: 2; } .fx { --a: __A1__; --bl: __B1__; }
/* the card is real CSS at 1x, shown bigger with zoom */
.card { width: 330px; border-radius: 22px; background: #fff; box-shadow: 0 __Y__px calc(var(--bl) * 1px) rgb(0 0 0 / calc(var(--a) * 1%)); }
.ph { height: 220px; border-radius: 22px 22px 0 0; background-size: cover; background-repeat: no-repeat; }
.tx { display: flex; align-items: center; justify-content: space-between; padding: 14px 18px 16px; }
.tx b { display: block; font-size: 17px; line-height: 22px; font-weight: 750; letter-spacing: -0.02em; white-space: nowrap; }
.tx span { display: block; font-size: 13px; line-height: 18px; font-weight: 550; color: #6b6f66; white-space: nowrap; }
.plus { position: relative; flex: none; width: 38px; height: 38px; border-radius: 50%; background: #1f4d12; }
.plus::before, .plus::after { content: ""; position: absolute; left: 11px; top: 17.5px; width: 16px; height: 3px; border-radius: 2px; background: #fff; }
.plus::after { left: 17.5px; top: 11px; width: 3px; height: 16px; }
#dv { position: absolute; left: calc(var(--dx) * 1px); top: 630px; width: 0; height: 624px; }
#dv i { position: absolute; left: -2px; top: 0; bottom: 0; width: 4px; border-radius: 2px; background: #14140f; }
#dv b { position: absolute; left: -42px; top: 270px; width: 84px; height: 84px; border-radius: 50%; background: #fff; border: 4px solid #14140f; display: grid; place-items: center; }
#dv svg { width: 46px; height: 46px; display: block; }
#cur { position: absolute; left: 0; top: 0; width: 76px; height: 76px; }
/* all text sits inside the IG text box x 135-945 / y 420-1470 */
.tt { position: absolute; left: 135px; width: 810px; top: 428px; height: 190px; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; font-size: 80px; line-height: 92px; font-weight: 850; letter-spacing: -0.045em; white-space: nowrap; }
.tt.one { height: 110px; }
b.ok { color: #0e8f45; } b.bad { color: #f0421c; }
.repo { color: #10120e; background: #a6ef6f; border-radius: 20px; padding: 0 20px; }
.s7 { display: flex; align-items: center; gap: 16px; font-size: 46px; line-height: 80px; font-weight: 750; letter-spacing: -0.03em; color: #1f4d12; }
#lg { width: 64px; height: 64px; border-radius: 50%; background: #fbfdf8; box-shadow: 0 0 0 2px rgba(31,77,18,0.25); }
#lg svg { width: 100%; height: 100%; display: block; }
/* titles for the close-up: on the page, under the card's edge */
.lz { position: absolute; left: 135px; width: 810px; top: 884px; display: flex; flex-direction: column; align-items: center; text-align: center; white-space: nowrap; }
.lz .ar { display: block; width: 40px; height: 64px; margin: 0 auto 8px; }
.lz .big { font-size: 110px; line-height: 118px; font-weight: 850; letter-spacing: -0.05em; }
.lz .sub { font-size: 64px; line-height: 84px; font-weight: 800; letter-spacing: -0.04em; }
#t3 { top: 956px; }
#t2a, #t2b, #t3, #t4, #t5, #t7, #ch, #tw, #tk, #kc, .lc, #sv, .cap { opacity: 0; }
/* under the card: the two numbers of the hook, then the two values of the fix */
#nb, #ch { position: absolute; left: 135px; width: 810px; top: 1262px; height: 92px; display: flex; }
.nl { flex: 1; display: flex; align-items: baseline; justify-content: center; gap: 12px; font-size: 42px; line-height: 92px; font-weight: 750; letter-spacing: -0.03em; white-space: nowrap; }
.nl b { font-size: 84px; font-weight: 850; letter-spacing: -0.05em; }
.chip { flex: 1; display: flex; align-items: center; justify-content: center; gap: 18px; font-size: 46px; font-weight: 800; letter-spacing: -0.03em; }
.chip u { text-decoration: none; }
.v { flex: none; width: 170px; height: 72px; border-radius: 999px; display: flex; align-items: center; justify-content: center; border: 3px solid; background: color-mix(in srgb, #12a150 calc(var(--ok) * 100%), #fff); color: color-mix(in srgb, #fff calc(var(--ok) * 100%), #14140f); border-color: color-mix(in srgb, #12a150 calc(var(--ok) * 100%), #14140f); }
#c1 .odo { min-width: calc((0.62 + 0.6 * clamp(0, var(--a) - 9.5, 1)) * 1em); } #c2 .odo { min-width: calc((0.62 + 0.6 * clamp(0, var(--bl) - 9.5, 1)) * 1em); }
/* a number that rolls: the strip moves by --o lines */
.odo { display: block; height: 1em; line-height: 1; overflow: hidden; }
.odo > span { display: block; transform: translateY(calc(var(--o) * -1em)); }
.odo b { display: block; height: 1em; font-weight: inherit; text-align: right; }
/* scene 5: the wall. Real cards on a tilted plane, faded out at the top and bottom. */
#wm { position: absolute; inset: 0; -webkit-mask-image: linear-gradient(to bottom, transparent 640px, #000 860px, #000 1500px, transparent 1790px); mask-image: linear-gradient(to bottom, transparent 640px, #000 860px, #000 1500px, transparent 1790px); }
#wall { position: absolute; left: -351px; top: -245px; width: 1782px; display: grid; grid-template-columns: repeat(4, 412.5px); gap: 44px; }
.wz { zoom: 1.25; --a: __A0__; --bl: __B0__; }
/* scene 6: the line */
.code { position: absolute; left: 135px; width: 810px; top: 640px; border-radius: 40px; background: #10120e; color: #e9f5df; padding: 38px 40px; }
.code code { display: block; font-family: "SFMono"; font-size: 42px; line-height: 68px; font-weight: 600; letter-spacing: -0.02em; white-space: pre; }
.hl { border-radius: 10px; padding: 3px 8px; margin: 0 -8px; } .sc { margin-left: 10px; }
#lg3 { position: absolute; left: 135px; width: 810px; top: 1040px; height: 76px; display: flex; gap: 18px; }
.lc { flex: 1; height: 76px; border-radius: 999px; background: #fff; box-shadow: 0 __Y__px __B1__px rgb(0 0 0 / __A1__%); display: flex; align-items: center; justify-content: center; font-size: 38px; font-weight: 750; letter-spacing: -0.02em; white-space: nowrap; }
#sv { position: absolute; left: 345px; width: 390px; top: 1166px; height: 100px; border-radius: 999px; background: #1f4d12; color: #fff; display: flex; align-items: center; justify-content: center; gap: 14px; font-size: 48px; font-weight: 800; letter-spacing: -0.03em; }
#sv svg { width: 46px; height: 46px; display: block; }
/* captions */
.cap { position: absolute; left: 135px; width: 810px; top: 1384px; height: 76px; display: flex; justify-content: center; }
.cpi { display: flex; align-items: center; height: 76px; padding: 0 26px; border-radius: 999px; background: #fff; box-shadow: 0 __Y__px __B1__px rgb(0 0 0 / __A1__%); font-size: 40px; font-weight: 700; letter-spacing: -0.02em; color: #70746b; white-space: nowrap; }
.cpi span { padding: 3px 7px; border-radius: 10px; }
"""
for k, v in (("__A0__", A0), ("__A1__", A1), ("__B0__", B0), ("__B1__", B1), ("__Y__", Y)):
    CSS = CSS.replace(k, str(v))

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

# ---------- repo demo: the real CSS, with sliders ----------
demo = open(os.path.join(ROOT, "build/shadow.src.html")).read()
assert LINE.replace("box-shadow: ", "").rstrip(";") in demo, "the demo does not contain the reel's line"
open(os.path.join(ROOT, "shadow.html"), "w").write(demo)

# ---------- cues + sound design ----------
cues = {"_doc": f"AlanBuild post 26 cues ({FPS} fps), generated by build/build.py", "fps": FPS, "bpm": BPM, "total": round(END * FPS),
        "acts": {"stage": {"from": 0, "dur": round(S[6] * FPS)}, "outro": {"from": round(S[6] * FPS), "dur": round(END * FPS) - round(S[6] * FPS)}},
        "cue": {"drop": 0.0, "logo": round(S[6] * FPS)},
        "events": [{"f": round(t * FPS), "kind": k, "weight": 0.6, "id": i} for t, k, i in sorted(events)]}
os.makedirs(os.path.join(ROOT, "out"), exist_ok=True)
json.dump(cues, open(os.path.join(ROOT, "out/cues.json"), "w"), indent=1)
d = json.load(open(os.path.join(ROOT, "audio/sounddesign.json")))
d["_doc"] = f"AlanBuild post 26 (card shadow, v2). Clone voice (eleven_v4 through the ElevenLabs connector, the Gabriel way), one uncut take. New bed citypop-26 ({BPM} BPM, A major), played once from beat 9."
d["duration"] = END
d["samples"]["lg.chime"].update(pitch=CHIME_PITCH, _about="chime tuned to A, the root of the bed's key (A major)")
d["music"] = {"file": "audio/assets/music/citypop-26.wav", "src_bpm": BPM, "target_bpm": BPM, "stretch": "none", "gain_db": 0.0,
              "segments": [{"label": "body", "src_from": MUSIC_FROM, "src_to": round(MUSIC_FROM + END, 3), "at": 0.0, "fade_in": 0.01, "fade_out": 0.3}]}
MUSIC_DB = -10
d["buses"]["music"]["auto"] = [[0, MUSIC_DB], [END - 0.8, MUSIC_DB], [END, MUSIC_DB - 8]]   # under the voice, short fade at the end
d["buses"]["sfx"]["gain_db"] = -6.0
json.dump([("audio/vo/take.wav", VO_AT)], open(os.path.join(ROOT, "out/vo_place.json"), "w"))   # the voice: one piece, never cut
json.dump(d, open(os.path.join(ROOT, "audio/sounddesign.json"), "w"), indent=1)
print(f"ok: {END}s, scene starts {S}, {len(events)} cues, {len(flat)} caption groups, index.html {len(reel) // 1024} KB")
print("hook fix", f0, "| 25", t25, "| edge", edge, "| black", round(a0, 2), "->", round(a1, 2), "| pull back", round(p0, 2), "| blur", round(b0, 2), "->", round(b1, 2), "| now", now, "| lift", round(lift, 2), "| wave", round(w0, 2), "| code hl", round(h0, 2), "| save", W_(5, "Save"))
