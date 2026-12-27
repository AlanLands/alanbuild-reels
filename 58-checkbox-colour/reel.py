# Post 58: accent-color on native checkboxes (mode "swap"). Same card before and after: only accent-color changes.
# Before = the browser's default checkbox colour (blue in Chrome) on a green brand card; after = the brand green #1f4d12.
LISTS = [("Launch week", (("Write the copy", 1), ("Make the logo", 1), ("Test the form", 1)), "Mon"),
         ("Groceries", (("Oat milk", 1), ("Bread", 1), ("Lemons", 1)), "Sat"),
         ("Moving day", (("Pack the books", 1), ("Book the van", 1), ("Clean the oven", 1)), "Fri"),
         ("Trip to Oslo", (("Book the hotel", 1), ("Buy a coat", 1), ("Print tickets", 1)), "Jun"),
         ("Garden", (("Water the roses", 1), ("Cut the grass", 1), ("Fix the gate", 1)), "Sun"),
         ("Design review", (("Check spacing", 1), ("Fix the colours", 1), ("Send to Ana", 1)), "Tue"),
         ("Morning", (("Drink water", 1), ("Walk 20 min", 1), ("Read 10 pages", 1)), "Daily"),
         ("Party", (("Invite Leo", 1), ("Order the cake", 1), ("Buy candles", 1)), "Sat"),
         ("Study", (("Read chapter 4", 1), ("Make notes", 1), ("Do the quiz", 1)), "Wed")]
LIST = lambda l: (f'<div class="todo"><div class="hd"><b>{l[0]}</b><span class="pill">{l[2]} · 3 of 3 done</span></div>'
                  + "".join(f'<label class="row"><input type="checkbox" checked><span>{t}</span></label>' for t, _ in l[1])
                  + '<div class="bar"></div></div>')
R = {
    "n": 58, "slug": "checkbox-colour",
    "title": "Your checkbox is|the !wrong colour.!",
    "labels": ["!default!", "+brand+ green"],
    "problem": ["!Blue! boxes", "On a green card."],
    "fix": ["Set +accent-color.+"],
    "result": "+Brand+ colour|in every box.",
    "wall_title": "Works on|+every list.+",
    "swap": {"name": "accent-color", "from": "auto", "to": "#1f4d12"},
    "tag": "CSS · accent-color",
    "w": 260, "h": 240,
    "css": """
.todo { width: 260px; padding: 14px 16px 16px; border-radius: 20px; background: #fff; box-shadow: 0 8px 24px rgb(0 0 0 / 8%); }
.hd { margin-bottom: 8px; }
.hd b { display: block; font-size: 19px; line-height: 26px; font-weight: 800; letter-spacing: -0.02em; color: #14210f; white-space: nowrap; }
.pill { display: inline-block; margin-top: 4px; padding: 0 10px; border-radius: 999px; background: #dff5cf; color: #1f4d12; font-size: 12px; line-height: 22px; font-weight: 700; white-space: nowrap; }
.row { display: flex; align-items: center; gap: 12px; height: 44px; border-top: 1px solid #eef0ea; }
.row input { flex: none; width: 26px; height: 26px; margin: 0; }
.row span { font-size: 15px; line-height: 22px; font-weight: 600; color: #8a8f84; text-decoration: line-through; white-space: nowrap; }
.bar { height: 8px; margin-top: 10px; border-radius: 999px; background: #1f4d12; }
.fx .todo input { accent-color: #1f4d12; }
""",
    "html": LIST(LISTS[0]),
    "focus": {"at": (29, 96), "land": (220, 790), "scale": 1.5},
    "wall": [LIST(l) for l in LISTS],
    "code": {"sel": "input", "lines": ["accent-color: [[#1f4d12]];"], "chips": ["brand green"]},
    "check": {"sel": "input", "prop": "accent-color"},
    "script": [
        "Your checkbox is the wrong colour. {fix}One line of CSS fixes it.",
        "It is {p}blue by default. {s}It clashes with the green card.",
        "Set accent-color {v1}to your brand green. {/v1}The browser paints every checkbox in that colour.",
        "{now}Now the boxes {ok}match the card.",
        "It works on every list.",
        "It's {hl}one line of {save}CSS. Save it.",
        "Comment repo, and I'll send you the demo.",
    ],
    "music": "assets/music/breezy-deep-house-groove-at-124-bpm-warm.mp3",
    "note": "Works in Chrome and Edge 93+, Firefox 92+ and Safari 15.4+, on checkboxes, radio buttons, range sliders and progress bars. The browser picks a white or black tick to keep contrast, so very light colours get a dark tick.",
    "caption": """Your checkbox is the wrong colour. 1 line of CSS fixes it. Do your checkboxes still use the browser's blue?

Native checkboxes are blue in Chrome by default, so on a green card they clash. accent-color set to your brand green paints every checkbox in that colour, and it also works on radio buttons and range sliders. It works in Chrome 93+, Firefox 92+ and Safari 15.4+.

Comment REPO and I'll send you the demo.

#css #webdesign #frontend #uidesign #forms""",
}
