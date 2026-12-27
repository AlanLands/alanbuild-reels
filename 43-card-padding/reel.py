# Post 43: card padding 8px -> 24px (mode "vars", one number, "reflow": the card gets 32px taller, so the divider never rests across it).
# Measured in Chrome with the kit font: the card is 238px high at 8px and 270px at 24px (with its 1.5px border); no text line wraps in either state.
# (name, tag, price, per, 3 features, button, accent colours or "")
PLANS = [("Pro", "Popular", "$19", "/month", ["10 projects", "Custom domain", "Priority support"], "Choose Pro", ""),
         ("Starter", "Free", "$0", "/month", ["1 project", "Basic themes", "Community help"], "Start free", "--ac:#1d4ed8;--tb:#dbe7ff;--tc:#1e3a8a"),
         ("Team", "Best value", "$49", "/month", ["5 team seats", "Shared library", "Phone support"], "Choose Team", "--ac:#be185d;--tb:#ffe0e6;--tc:#9f1239"),
         ("Solo", "New", "$9", "/month", ["3 projects", "Custom domain", "Email support"], "Choose Solo", "--ac:#b45309;--tb:#fdecc8;--tc:#7a4a00"),
         ("Studio", "Popular", "$29", "/month", ["25 projects", "Client logins", "Priority support"], "Choose Studio", "--ac:#0f766e;--tb:#ccfbf1;--tc:#115e59"),
         ("Business", "Yearly", "$990", "/year", ["Single sign-on", "Audit log", "Phone support"], "Choose Business", "--ac:#334155;--tb:#e4e4ea;--tc:#27272a"),
         ("Plus", "Save 20%", "$12", "/month", ["5 projects", "No ads", "Email support"], "Choose Plus", ""),
         ("Agency", "50 sites", "$149", "/month", ["White label", "Client billing", "Account manager"], "Choose Agency", "--ac:#7c3aed;--tb:#ede9fe;--tc:#5b21b6"),
         ("Lifetime", "Pay once", "$299", "once", ["All templates", "All updates", "Email support"], "Buy Lifetime", "--ac:#1d4ed8;--tb:#dbe7ff;--tc:#1e3a8a")]
def PLAN(p):
    feats = "".join(f'<div><i class="ck"></i>{f}</div>' for f in p[4])
    return (f'<div class="hold"><div class="card"{f" style={chr(34)}{p[6]}{chr(34)}" if p[6] else ""}><div class="nm">{p[0]}<span class="tg">{p[1]}</span></div>'
            f'<div class="pr">{p[2]}<span>{p[3]}</span></div><div class="ft">{feats}</div><div class="go">{p[5]}</div></div></div>')
R = {
    "n": 43, "slug": "card-padding",
    "title": "Your card has|!no room to breathe.!",
    "labels": ["!8px! padding", "+24px+ padding"],
    "problem": ["!8px! padding", "Almost touches the edge."],
    "fix": ["+24px+ padding."],
    "result": "+Room+ to breathe|on every side.",
    "wall_title": "Works on|+every card.+",
    "vars": [{"id": "pad", "name": "Padding", "from": 8, "to": 24, "unit": "px", "step": 2}],
    "w": 330, "h": 270, "reflow": True,
    # .hold is only the place the card sits in (270px = the card's height at 24px), so the card grows from its middle and the wall does not jump.
    "css": """
.hold { width: 330px; height: 270px; display: flex; align-items: center; }
.card { width: 330px; padding: calc(var(--pad) * 1px); border: 1.5px solid #cfd5c8; border-radius: 22px; background: #fff; box-shadow: 0 8px 24px rgb(0 0 0 / 10%); }
.nm { display: flex; align-items: center; gap: 8px; font-size: 17px; line-height: 22px; font-weight: 750; letter-spacing: -0.02em; white-space: nowrap; }
.tg { padding: 0 9px; border-radius: 999px; background: var(--tb, #a6ef6f); color: var(--tc, #1f4d12); font-size: 11px; line-height: 20px; font-weight: 700; letter-spacing: 0; }
.pr { margin-top: 2px; font-size: 40px; line-height: 44px; font-weight: 850; letter-spacing: -0.04em; white-space: nowrap; }
.pr span { margin-left: 4px; font-size: 14px; line-height: 20px; font-weight: 550; letter-spacing: 0; color: #6b6f66; }
.ft { margin-top: 10px; padding-top: 12px; border-top: 1px solid #e3e6dd; display: grid; gap: 6px; font-size: 14px; line-height: 20px; font-weight: 550; color: #2c2f28; }
.ft div { display: flex; align-items: center; gap: 8px; white-space: nowrap; }
.ck { position: relative; flex: none; width: 16px; height: 16px; border-radius: 50%; background: var(--tb, #a6ef6f); }
.ck::after { content: ""; position: absolute; left: 6px; top: 3px; width: 4px; height: 7px; border: solid var(--tc, #1f4d12); border-width: 0 1.6px 1.6px 0; transform: rotate(45deg); }
.go { margin-top: 14px; border-radius: 12px; background: var(--ac, #1f4d12); color: #fff; font-size: 15px; line-height: 42px; font-weight: 700; text-align: center; }
""",
    "html": PLAN(PLANS[0]),
    # the top-left corner: plan name and price next to the card's edge. Total scale 2.2 x 2.1 = 4.6, so the price stays left of x 945 after the fix.
    "focus": {"at": (8, 70), "land": (190, 712), "scale": 2.1},
    "wall": [PLAN(p) for p in PLANS],
    "code": {"sel": ".card", "lines": ["padding: [[24px]];"], "chips": ["all 4 sides"]},
    "check": {"sel": ".card", "prop": "padding-top", "box": True},
    "script": [
        "Your card has no room to breathe. {fix}One line of CSS fixes it.",
        "The padding is {p}8 pixels. {s}The text almost touches the edge.",
        "Take the padding {v1}up to {/v1}24 pixels. The text gets 3 times the space.",
        "{now}Now the card {ok}has room to breathe.",
        "It works on every card.",
        "It's {hl}one line of {save}CSS. Save it.",
        "Comment repo, and I'll send you the demo.",
    ],
    "music": "assets/music/sunny-boom-bap-groove-at-92-bpm-jazzy-pi.mp3",
    "note": "24px suits a card about this size. A small chip or a dense table needs less, a wide hero card can take 32px or more. More padding makes the card taller: here by 32px.",
    "caption": """Your card has no room to breathe. 1 line of CSS fixes it. How much padding do your cards have?

This card has 8px of padding, so the text almost touches the edge. padding: 24px gives it 3 times the space on all 4 sides. The card gets 32px taller, so check the layout around it.

Comment REPO and I'll send you the demo.

#css #webdesign #frontend #uidesign #spacing""",
}
