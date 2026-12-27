# Post 45: overflow: hidden on a rounded card with a full-bleed photo (mode "swap").
# The card has border-radius 24px, the photo inside has square corners. Without overflow: hidden the photo's corners stick out over the card's round corners.
PROD = [(4296075, "White sneakers", "Sneakers", 89, "50% 58%"), (12269762, "Lounge chair", "Lounge chair", 260, "50% 55%"),
        (35632442, "Armchair", "Armchair", 320, "50% 60%"), (29904622, "Stone vase", "Stone vase", 35, "50% 55%"),
        (38986380, "Table lamp", "Table lamp", 95, "40% 60%"), (18646117, "Porcelain set", "Porcelain set", 120, "50% 70%"),
        (5754116, "Flower vase", "Flower vase", 22, "70% 45%"), (31410610, "Desk lamp", "Desk lamp", 59, "50% 40%"),
        (13092315, "Pink chair", "Pink chair", 140, "50% 60%")]
CARD = lambda p: (f'<div class="pcard"><img src="assets/img/{p[0]}.jpg" alt="{p[1]}" style="object-position:{p[4]}">'
                  f'<div class="pb"><div><b>{p[2]}</b><span>From ${p[3]}</span></div><i class="add">Add</i></div></div>')
R = {
    "n": 45, "slug": "photo-corner",
    "title": "Your photo pokes|!out of the corner.!",
    "labels": ["!visible!", "+hidden+"],
    "problem": ["!Square! corner", "On a round card."],
    "fix": ["Set +hidden+."],
    "result": "+Round+ corners.|Photo clipped.",
    "wall_title": "Works on|+every card.+",
    "swap": {"name": "overflow", "from": "visible", "to": "hidden"},
    "w": 300, "h": 253,
    "css": """
.pcard { box-sizing: border-box; width: 300px; border: 1.5px solid rgb(0 0 0 / 18%); border-radius: 24px; background: #fff; box-shadow: 0 10px 28px rgb(0 0 0 / 14%); }
.pcard img { display: block; width: 297px; height: 180px; object-fit: cover; }
.pb { display: flex; align-items: center; justify-content: space-between; padding: 14px 18px 16px; }
.pb b { display: block; font-size: 17px; line-height: 22px; font-weight: 750; letter-spacing: -0.02em; white-space: nowrap; color: #16181a; }
.pb span { display: block; font-size: 13px; line-height: 18px; font-weight: 550; color: #6b6f66; white-space: nowrap; }
.add { flex: none; padding: 0 16px; border-radius: 999px; background: var(--acc); color: #fff; font-size: 13px; line-height: 36px; font-weight: 700; font-style: normal; }
.fx .pcard { overflow: hidden; }
""",
    "html": CARD(PROD[5]),
    "focus": {"at": (0, 0), "land": (330, 660), "scale": 2.6},
    "wall": [CARD(p) for p in PROD],
    "code": {"sel": ".pcard", "lines": ["overflow: [[hidden]];"], "chips": ["clips photo", "keeps radius"]},
    "check": {"sel": ".pcard", "prop": "overflow"},
    "script": [
        "Your photo pokes out of the corner. {fix}One line of CSS fixes it.",
        "The card is round, {p}the photo is square. {s}The corners stick out.",
        "Set overflow {v1}to hidden. {/v1}The card cuts the photo to its round corners.",
        "{now}Now the photo {ok}follows the card's corners.",
        "It works on every card.",
        "It's {hl}one line of {save}CSS. Save it.",
        "Comment repo, and I'll send you the demo.",
    ],
    "music": "assets/music/sunny-french-house-groove-at-120-bpm-fil.mp3",
    "note": "overflow: hidden also clips anything else that sticks out of the card, like a dropdown or a badge on the edge. If you need those, round the photo's own top corners instead (border-radius: 24px 24px 0 0). Works in all browsers.",
    "caption": """Your photo pokes out of the corner. 1 line of CSS fixes it. Do your cards have square photo corners?

The card has a 24px radius, but the photo inside has square corners, so they stick out over the round edge. overflow: hidden on the card cuts the photo to the card's round corners. It also clips anything else that sticks out, so watch for dropdowns.

Comment REPO and I'll send you the demo.

#css #webdesign #frontend #uidesign #borderradius""",
}
