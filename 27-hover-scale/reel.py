# Post 27: the hover scale. Three product cards in a tight row (124px wide, 4px gap); one is held in its hover state.
# At scale 1.08 it grows 4.96px on each side: more than the gap. At 1.02 it grows 1.24px.
P = {"lamp": (31410610, "Desk lamp", 59, "20% 50%"), "snk": (4296075, "Sneakers", 89, "50% 50%"), "vase": (5754116, "Flower vase", 22, "55% 50%"),
     "porc": (18646117, "Porcelain", 120, "30% 50%"), "pink": (13092315, "Pink chair", 140, "60% 50%"), "oak": (11112728, "Oak chair", 180, "50% 50%"),
     "tlamp": (38986380, "Table lamp", 95, "45% 50%"), "arm": (35632442, "Armchair", 320, "40% 50%"), "head": (3394650, "Headphones", 129, "50% 50%"),
     "stone": (29904622, "Stone vase", 35, "50% 50%"), "lounge": (12269762, "Lounge chair", 260, "50% 50%")}
CARD = lambda k, hov: (f'<div class="card{" hov" if hov else ""}"><div class="ph" style="background-image:url(assets/img/{P[k][0]}.jpg);background-position:{P[k][3]}"></div>'
                       f'<div class="tx"><b>{P[k][1]}</b><span>${P[k][2]}</span></div></div>')
SHELF = lambda keys, h=1: '<div class="shelf">' + "".join(CARD(k, i == h) for i, k in enumerate(keys.split())) + "</div>"
R = {
    "n": 27, "slug": "hover-scale",
    "title": "Your hover grows|!too much.!",
    "labels": ["!8%! bigger", "+2%+ bigger"],
    "problem": ["!8%! bigger", "The gap is gone."],
    "fix": ["+2%+ is enough."],
    "result": "A small lift.|+The gap stays.+",
    "wall_title": "Works on|+every card.+",
    "vars": [{"id": "g", "name": "Growth", "from": 8, "to": 2, "unit": "%"}],
    "w": 380, "h": 196, "zoom": 2,
    "css": """
.shelf { display: flex; gap: 4px; width: 380px; }
.card { flex: 1; min-width: 0; border-radius: 14px; background: #fff; box-shadow: 0 3px 10px rgb(0 0 0 / 8%); }
.card.hov { transform: scale(calc(1 + var(--g) / 100)); box-shadow: 0 10px 24px rgb(0 0 0 / 18%); }
.ph { height: 140px; border-radius: 14px 14px 0 0; background-size: cover; background-repeat: no-repeat; }
.tx { padding: 10px 12px 12px; }
.tx b { display: block; font-size: 13px; line-height: 18px; font-weight: 750; letter-spacing: -0.02em; white-space: nowrap; }
.tx span { display: block; font-size: 12px; line-height: 16px; font-weight: 650; color: #1f4d12; white-space: nowrap; }
""",
    "html": SHELF("lamp snk vase"),
    "focus": {"at": (126, 52), "land": (540, 700), "scale": 2.3},
    "wall": [SHELF("lamp snk vase"), SHELF("porc pink oak"), SHELF("tlamp arm head", 2), SHELF("stone lounge snk", 0), SHELF("oak head lamp"),
             SHELF("vase porc tlamp"), SHELF("pink stone arm", 2), SHELF("lounge vase oak", 0)],
    "code": {"sel": ".card:hover", "lines": ["transform: scale([[1.02]]);"], "chips": ["2% bigger", "gap stays"]},
    "check": {"sel": ".hov", "prop": "transform"},
    "script": [
        "Your hover grows too much. {fix}One line of CSS fixes it.",
        "On hover this card gets {p}8% {s}bigger. The gap is gone.",
        "Take it {v1}down to {/v1}2%. In CSS that is scale 1.02.",
        "{now}Now it lifts a little {ok}and the gap stays.",
        "It works on every card.",
        "It's {hl}one line of {save}CSS. Save it.",
        "Comment repo, and I'll send you the demo.",
    ],
    "music": "assets/music/sunny-bossa-pop-groove-at-104-bpm-nylon.mp3",
    "note": "1.02 to 1.03 is enough when cards sit close together; one big card with space around it can take more. In the demo one card is held in its hover state so you can compare.",
    "caption": """Your hover grows too much. 1 line of CSS fixes it. How much do your cards scale on hover?

scale(1.08) makes a hovered card 8% bigger. In a tight grid that is more than the gap, so it lands on the cards next to it. scale(1.02) still shows the hover and keeps the gap.

Comment REPO and I'll send you the demo.

#css #webdesign #frontend #uidesign #hovereffect""",
}
