# Post 48: linear-gradient in sRGB (default) goes grey in the middle -> "in oklch" (mode "swap").
# Midpoints measured (OKLab math, same as Chrome): #2f6bff -> #ffd60a in sRGB = rgb(151 160 132) (grey-olive, chroma 0.04);
# in oklch = rgb(0 207 172) (teal, chroma 0.21). Every wall pair below is a near-opposite pair with a grey sRGB middle (chroma <= 0.04).
BANS = [("#2f6bff", "#ffd60a", "Spring drop", "New colours, 30% off", "Shop"),
        ("#ff2d55", "#00c2a8", "Summer camp", "8 weeks, 12 trips", "Join"),
        ("#7b2fff", "#a6ff00", "Night run", "10 km, Friday 21:00", "Sign up"),
        ("#ff7a00", "#0077ff", "Beach days", "Hotels from $59", "Book"),
        ("#ff3fa4", "#2bd96b", "Garden fair", "Plants from $4", "Visit"),
        ("#00b3ff", "#ff4d00", "Jazz week", "6 shows, 1 pass", "Tickets"),
        ("#00d1c1", "#ff3b6b", "Fruit box", "Fresh every Monday", "Order")]
BAN = lambda p: (f'<div class="ban"><div class="hero" style="--c1:{p[0]};--c2:{p[1]}"><span class="nw">NEW</span></div>'
                 f'<div class="ftr"><div><b>{p[2]}</b><span>{p[3]}</span></div><i class="btn">{p[4]}</i></div></div>')
R = {
    "n": 48, "slug": "gradient-grey",
    "title": "Your gradient has|a !grey middle.!",
    "labels": ["!sRGB!", "+oklch+"],
    "problem": ["!Grey! middle", "Blue plus yellow."],
    "fix": ["Add +in oklch+."],
    "result": "+Bright+ all|the way.",
    "wall_title": "Works on|+every gradient.+",
    "swap": {"name": "gradient", "from": "srgb", "to": "in oklch"},
    "w": 340, "h": 236,
    "css": """
.ban { width: 340px; border-radius: 22px; background: #fff; box-shadow: 0 8px 24px rgb(0 0 0 / 8%); overflow: hidden; }
.hero { --c1: #2f6bff; --c2: #ffd60a; position: relative; height: 164px; background: linear-gradient(90deg, var(--c1), var(--c2)); }
.fx .hero { background: linear-gradient(90deg in oklch, var(--c1), var(--c2)); }
.nw { position: absolute; left: 14px; top: 14px; padding: 0 10px; border-radius: 999px; background: #fff; color: #111; font-size: 12px; line-height: 22px; font-weight: 750; letter-spacing: 0.04em; }
.ftr { display: flex; align-items: center; justify-content: space-between; height: 72px; padding: 0 18px; }
.ftr b { display: block; font-size: 18px; line-height: 23px; font-weight: 750; letter-spacing: -0.02em; white-space: nowrap; }
.ftr span { display: block; font-size: 13px; line-height: 18px; font-weight: 550; color: #6b6f66; white-space: nowrap; }
.btn { flex: none; padding: 0 16px; border-radius: 999px; background: var(--acc); color: #fff; font-size: 14px; line-height: 36px; font-weight: 700; font-style: normal; }
""",
    "html": BAN(BANS[0]),
    "focus": {"at": (170, 82), "land": (540, 700), "scale": 2.2},
    "wall": [BAN(p) for p in BANS],
    "code": {"sel": ".hero", "lines": ["background: linear-gradient(", "  90deg [[in oklch]],", "  #2f6bff, #ffd60a);"], "chips": ["oklch mixing", "no grey"]},
    "check": {"sel": ".hero", "prop": "background-image"},
    "script": [
        "Your gradient has a grey middle. {fix}One line of CSS fixes it.",
        "Blue to yellow {p}goes through grey. {s}See the dull middle?",
        "Add {v1}in oklch {/v1}to the gradient. The colors stay bright all the way.",
        "{now}Now the middle {ok}is a clean teal.",
        "It works on every gradient banner.",
        "It's {hl}one line of {save}CSS. Save it.",
        "Comment repo, and I'll send you the demo.",
    ],
    "music": "assets/music/breezy-future-funk-groove-at-112-bpm-cho.mp3",
    "note": "By default a gradient mixes in sRGB, so near-opposite colours meet in grey. in oklch keeps the colours bright; it works in Chrome and Edge 111+, Safari 16.2+ and Firefox 127+, and older browsers drop the whole line, so put a plain gradient line before it as a fallback.",
    "caption": """Your gradient has a grey middle. 1 line of CSS fixes it. Do your blue to yellow gradients look muddy?

By default the browser mixes gradient colours in sRGB, so blue and yellow meet in a dull grey. Adding in oklch mixes them by lightness, chroma and hue, so the middle is a bright teal. It works in Chrome and Edge 111+, Safari 16.2+ and Firefox 127+.

Comment REPO and I'll send you the demo.

#css #webdesign #frontend #uidesign #gradient""",
}
