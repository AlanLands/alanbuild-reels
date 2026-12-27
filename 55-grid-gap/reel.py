# Post 55: grid gap on a 3 x 2 photo grid (mode "vars", one number: gap 2px -> 16px).
# The grid box is fixed (312 x 196 at 1x, rows and columns 1fr), so the card keeps its size; only the space between tiles changes.
P = {"sneak": (4296075, "50% 58%"), "vase": (5754116, "70% 45%"), "porc": (18646117, "50% 70%"), "lamp": (31410610, "50% 40%"),
     "pink": (13092315, "50% 60%"), "oak": (11112728, "50% 50%"), "tlamp": (38986380, "40% 60%"), "arm": (35632442, "50% 60%"),
     "head": (3394650, "50% 50%"), "stone": (29904622, "50% 55%"), "lounge": (12269762, "50% 55%")}
# (title, 6 photos, chip style)
SETS = [("Spring picks", ["sneak", "vase", "porc", "pink", "oak", "head"], ""),
        ("Living room", ["arm", "tlamp", "lounge", "stone", "lamp", "vase"], "background:#fde68a;color:#854d0e"),
        ("Chairs", ["pink", "oak", "lounge", "arm", "sneak", "stone"], "background:#cfe0ff;color:#1e3a8a"),
        ("Desk setup", ["lamp", "head", "tlamp", "porc", "vase", "oak"], "background:#99f6e4;color:#115e59"),
        ("New in", ["stone", "sneak", "head", "lounge", "pink", "porc"], "background:#fecdd3;color:#9f1239"),
        ("Gift ideas", ["head", "porc", "vase", "sneak", "tlamp", "stone"], "background:#fed7aa;color:#9a3412"),
        ("Lighting", ["tlamp", "lamp", "arm", "oak", "head", "pink"], "background:#e2e8f0;color:#1e293b"),
        ("Saved", ["oak", "stone", "pink", "vase", "lounge", "lamp"], "")]
def GAL(s):
    chip = f' style="{s[2]}"' if s[2] else ""
    tiles = "".join(f'<i class="tile" style="background-image:url(assets/img/{P[k][0]}.jpg);background-position:{P[k][1]}"></i>' for k in s[1])
    return f'<div class="gal"><div class="grid">{tiles}</div><div class="gh"><b>{s[0]}</b><span{chip}>6 photos</span></div></div>'
R = {
    "n": 55, "slug": "grid-gap",
    "title": "Your grid is|!suffocating.!",
    "labels": ["!2px! gap", "+16px+ gap"],
    "problem": ["!2px! gap", "Photos run together."],
    "fix": ["Set +16px+ gap."],
    "result": "+Room+ around|every photo.",
    "wall_title": "Works on|+every grid.+",
    "vars": [{"id": "g", "name": "Gap", "from": 2, "to": 16, "unit": "px", "step": 2}],
    "w": 340, "h": 264,
    "css": """
.gal { width: 340px; padding: 14px; border-radius: 22px; background: #fff; box-shadow: 0 8px 24px rgb(0 0 0 / 8%); }
.gh { display: flex; align-items: center; justify-content: center; gap: 8px; height: 30px; margin-top: 10px; }
.gh b { font-size: 18px; line-height: 30px; font-weight: 800; letter-spacing: -0.02em; white-space: nowrap; }
.gh span { padding: 0 10px; border-radius: 999px; background: var(--acc2); color: var(--acc); font-size: 12px; line-height: 24px; font-weight: 700; white-space: nowrap; }
.grid { display: grid; grid-template-columns: repeat(3, 1fr); grid-template-rows: repeat(2, 1fr); height: 196px; gap: calc(var(--g) * 1px); }
.tile { display: block; border-radius: 10px; background-color: #e7e5e0; background-size: cover; background-repeat: no-repeat; }
""",
    "html": GAL(SETS[0]),
    "focus": {"at": (170, 112), "land": (540, 720), "scale": 1.3},
    "wall": [GAL(s) for s in SETS],
    "code": {"sel": ".grid", "lines": ["gap: [[16px]];"], "chips": ["16px apart", "rows too"]},
    "check": {"sel": ".grid", "prop": "row-gap,column-gap"},
    "script": [
        "Your grid is suffocating. {fix}One line of CSS fixes it.",
        "The gap between the photos {p}is 2 pixels. {s}They run together.",
        "Set the gap {v1}to {/v1}16 pixels. It adds space between the rows and the columns.",
        "{now}Now every photo {ok}stands on its own.",
        "It works on every grid.",
        "It's {hl}one line of {save}CSS. Save it.",
        "Comment repo, and I'll send you the demo.",
    ],
    "music": "assets/music/breezy-chillhop-groove-at-90-bpm-guitar.mp3",
    "note": "gap sets the space between rows and columns of a grid (or flex) container, never on the outer edge. 16px suits photo tiles this size; small thumbnails can take 8px. Grid gap works in every current browser.",
    "caption": """Your grid is suffocating. 1 line of CSS fixes it. How much space is between the photos in your grid?

With a 2px gap the 6 photos in this grid run together into one block. gap: 16px puts 16px between every row and column, and nothing on the outer edge. It works in every current browser.

Comment REPO and I'll send you the demo.

#css #webdesign #frontend #uidesign #cssgrid""",
}
