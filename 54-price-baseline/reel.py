# Post 54: a big price and a small "/month" in one flex row: align-items center -> baseline (mode "swap").
# With center the 18px label sits at the middle of the 72px price, well above the price's baseline; with baseline both share one text line.
PLANS = [("Pro", "Popular", "$29", "/month"), ("Starter", "Basic", "$9", "/month"), ("Team", "Best value", "$79", "/month"),
         ("Studio", "New", "$129", "/year"), ("Seat", "Per user", "$12", "/user"), ("Plus", "Save 20%", "$19", "/month"),
         ("Club", "Local", "$5", "/week"), ("Scale", "Big teams", "$249", "/month"), ("Lite", "Trial", "$0", "/forever")]
PLAN = lambda p: (f'<div class="plan"><div class="top"><b>{p[0]}</b><span class="pill">{p[1]}</span></div>'
                  f'<div class="price"><span class="amt">{p[2]}</span><span class="per">{p[3]}</span></div>'
                  f'<div class="buy">Choose {p[0]}</div></div>')
R = {
    "n": 54, "slug": "price-baseline",
    "title": "Your price and label|!don't sit together.!",
    "labels": ["!center!", "+baseline+"],
    "problem": ["!Floats! up", "Not on the line."],
    "fix": ["Set +baseline+."],
    "result": "+One+ line.|One price.",
    "wall_title": "Works on|+every price.+",
    "swap": {"name": "align-items", "from": "center", "to": "baseline"},
    "w": 300, "h": 210,
    "css": """
.plan { width: 300px; padding: 20px 22px; border-radius: 22px; background: #fff; box-shadow: 0 8px 24px rgb(0 0 0 / 8%); }
.top { display: flex; align-items: center; gap: 10px; }
.top b { font-size: 20px; line-height: 26px; font-weight: 750; letter-spacing: -0.02em; white-space: nowrap; }
.pill { padding: 0 10px; border-radius: 999px; background: var(--acc2); color: var(--acc); font-size: 12px; line-height: 22px; font-weight: 700; white-space: nowrap; }
.price { display: flex; align-items: center; gap: 6px; margin-top: 8px; }
.amt { font-size: 72px; line-height: 80px; font-weight: 800; letter-spacing: -0.04em; color: #15131a; white-space: nowrap; }
.per { font-size: 20px; line-height: 24px; font-weight: 600; color: #6b6a72; white-space: nowrap; }
.fx .price { align-items: baseline; }
.buy { margin-top: 10px; border-radius: 14px; background: var(--acc); color: #fff; text-align: center; font-size: 16px; line-height: 46px; font-weight: 700; }
""",
    "html": PLAN(PLANS[0]),
    "focus": {"at": (128, 96), "land": (540, 700), "scale": 1.25},
    "wall": [PLAN(p) for p in PLANS],
    "code": {"sel": ".price", "lines": ["align-items: [[baseline]];"], "chips": ["same line"]},
    "check": {"sel": ".price", "prop": "align-items"},
    "script": [
        "Your price and label don't sit together. {fix}One line of CSS fixes it.",
        "The label is {p}centered, {s}so it floats too high.",
        "Set align items {v1}to baseline. {/v1}Now the label sits on the price line.",
        "{now}Now the price {ok}reads as one line.",
        "It works on every price.",
        "It's {hl}one line of {save}CSS. Save it.",
        "Comment repo, and I'll send you the demo.",
    ],
    "music": "assets/music/breezy-synthwave-pop-groove-at-104-bpm-a.mp3",
    "note": "align-items: baseline lines up the text baselines of the items in a flex row; it works in every current browser. If one item has no text (an icon), it uses the item's bottom edge, so give icons their own alignment.",
    "caption": """Your price and the small label next to it don't sit together. 1 line of CSS fixes it. Does your pricing card do this?

In a flex row align-items: center puts the small /month label at the middle of the big price, so it floats above the price's bottom line. align-items: baseline puts both texts on the same line.

Comment REPO and I'll send you the demo.

#css #webdesign #frontend #uidesign #flexbox""",
}
