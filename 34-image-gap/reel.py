# Post 34: the gap under an inline image (mode "swap"). A real <img> in a card with 16px text and line-height 1.5.
# Measured in Chrome with the kit font: the white strip under the photo is 6px at 1x (card 268px high before, 262px after).
# Every photo crop below ends on a dark or coloured area, so the white strip shows on every wall tile.
ITEMS = [(18646117, "Porcelain set", "3 vases, hand painted", "$120", "50% 80%", ""),
         (5754116, "Flower vase", "Ceramic, 18 cm high", "$22", "50% 65%", "#1e3a8a"),
         (4296075, "Sneakers", "White canvas, sizes 36-46", "$89", "50% 58%", "#14140f"),
         (13092315, "Pink chair", "Painted pine wood", "$140", "50% 100%", "#9f1239"),
         (38986380, "Table lamp", "Oak and warm light", "$95", "50% 90%", "#7c2d12"),
         (35632442, "Armchair", "Grey wool, steel legs", "$320", "50% 80%", ""),
         (29904622, "Stone vase", "Two parts, hand cut", "$35", "50% 70%", "#0f766e"),
         (12269762, "Lounge chair", "Swivel base, grey fabric", "$260", "50% 85%", "#3f3f46")]
SHOT = lambda p: (f'<div class="shot"><img src="assets/img/{p[0]}.jpg" alt="" style="object-position:{p[4]}"><i class="tag">{p[3]}</i>'
                  f'<div class="info"{f" style=\"background:{p[5]}\"" if p[5] else ""}><b>{p[1]}</b><span>{p[2]}</span></div></div>')
R = {
    "n": 34, "slug": "image-gap",
    "title": "There is a gap|!under your image.!",
    "labels": ["!inline!", "+block+"],
    "problem": ["!6px! gap", "Room for letter tails."],
    "fix": ["display: +block+"],
    "result": "+No gap+ under|the image.",
    "wall_title": "Works on|+every image.+",
    "swap": {"name": "display", "from": "inline", "to": "block"},
    "w": 340, "h": 268,
    "css": """
.shot { position: relative; width: 340px; border-radius: 24px; overflow: hidden; background: #fff; font-size: 16px; line-height: 1.5; box-shadow: 0 8px 24px rgb(0 0 0 / 8%); }
.shot img { width: 100%; height: 190px; object-fit: cover; }
.tag { position: absolute; right: 14px; top: 14px; padding: 0 12px; border-radius: 999px; background: #a6ef6f; color: #1f4d12; font-size: 14px; line-height: 28px; font-weight: 800; font-style: normal; }
.info { padding: 14px 20px 16px; background: #1f4d12; color: #fff; }
.info b { display: block; font-size: 20px; line-height: 24px; font-weight: 800; letter-spacing: -0.02em; white-space: nowrap; }
.info span { display: block; font-size: 13px; line-height: 18px; font-weight: 550; color: rgb(255 255 255 / 75%); white-space: nowrap; }
.fx .shot img { display: block; }
""",
    "html": SHOT(ITEMS[0]),
    "focus": {"at": (245, 193), "land": (540, 770), "scale": 2.6},   # x 245: the bar text and the card edge stay out of the close-up
    "wall": [SHOT(p) for p in ITEMS],
    "code": {"sel": "img", "lines": ["display: [[block]];"], "chips": ["no gap below"]},
    "check": {"sel": ".shot", "prop": "height"},
    "script": [
        "There is a gap under your image. {fix}One line of CSS fixes it.",
        "This gap is {p}6 pixels. {s}It is room for letters like g.",
        "Set display {v1}to block. {/v1}The image {pull}leaves the text line.",   # {pull}: the camera is back early enough for the fix title to be read
        "{now}Now the photo {ok}touches the bar.",
        "It works on every image.",
        "It's {hl}one line of {save}CSS. Save it.",
        "Comment repo, and I'll send you the demo.",
    ],
    "music": "assets/music/sunny-synthwave-pop-groove-at-106-bpm-an.mp3",
    "note": "An inline image sits on the text baseline, and the space under the baseline shows as a gap. Its size depends on the font, the font size and the line height: 6px here (16px text, line height 1.5). vertical-align: bottom also closes it; an image that is a flex or grid item never has it.",
    "caption": """There is a gap under your image. 1 line of CSS fixes it. Have you seen this strip under your photos?

By default an image is inline, so it sits on a text line like a letter. The space under that line, kept for letters like g and y, shows as a gap: 6px here with 16px text and a line height of 1.5. display: block takes the image off the text line and the gap closes. It works in every browser.

Comment REPO and I'll send you the demo.

#css #webdesign #frontend #uidesign #csstips""",
}
