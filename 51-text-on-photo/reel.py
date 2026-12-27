# Post 51: dark gradient under white text on a photo (mode "vars", one number).
# Only light photos: white text on them is hard to read without the gradient.
P = [(3394650, "Studio headphones", "Audio · 12 min read", "50% 60%"),
     (13092315, "The pink chair", "Interior · 6 min read", "50% 75%"),
     (11112728, "Oak, made slowly", "Craft · 8 min read", "50% 70%"),
     (31410610, "A lamp for late work", "Desk · 5 min read", "50% 80%"),
     (5754116, "One flower is enough", "Home · 4 min read", "50% 85%"),
     (38986380, "Warm light at night", "Lighting · 7 min read", "50% 75%"),
     (35632442, "Green room ideas", "Interior · 9 min read", "50% 80%"),
     (4296075, "White shoes, 3 ways", "Style · 5 min read", "50% 85%")]
CARD = lambda p: (f'<div class="pc" style="background-image:url(assets/img/{p[0]}.jpg);background-position:{p[3]}">'
                  f'<div class="shade"></div><div class="cap1"><b>{p[1]}</b><span>{p[2]}</span></div></div>')
R = {
    "n": 51, "slug": "text-on-photo",
    "title": "Your text on a photo|is !unreadable.!",
    "labels": ["!0%! black", "+65%+ black"],
    "problem": ["!White! on white", "You can't read it."],
    "fix": ["+Dark+ gradient."],
    "result": "+Readable+ on|any photo.",
    "wall_title": "Works on|+every photo.+",
    "vars": [{"id": "a", "name": "Black", "from": 0, "to": 65, "unit": "%", "step": 5}],
    "w": 320, "h": 260,
    "css": """
.pc { position: relative; width: 320px; height: 260px; border-radius: 22px; overflow: hidden; background-color: #ddd; background-size: cover; background-repeat: no-repeat; box-shadow: 0 8px 24px rgb(0 0 0 / 8%); }
.shade { position: absolute; left: 0; right: 0; bottom: 0; height: 65%; background: linear-gradient(transparent, rgb(0 0 0 / calc(var(--a) * 1%))); }
.cap1 { position: absolute; left: 22px; right: 22px; bottom: 20px; color: #fff; }
.cap1 b { display: block; font-size: 25px; line-height: 30px; font-weight: 800; letter-spacing: -0.02em; white-space: nowrap; }
.cap1 span { display: block; margin-top: 4px; font-size: 14px; line-height: 18px; font-weight: 600; white-space: nowrap; }
""",
    "html": CARD(P[0]),
    "focus": {"at": (120, 215), "land": (500, 700), "scale": 1.3},
    "wall": [CARD(p) for p in P],
    "code": {"sel": ".shade", "lines": ["background: linear-gradient(", "  transparent, [[rgb(0 0 0 / 65%)]]);"], "chips": ["65% black"]},
    "check": {"sel": ".shade", "prop": "background-image"},
    "script": [
        "Your text on a photo is unreadable. {fix}One line of CSS fixes it.",
        "{p}White text on a white photo. {s}You can't read it.",
        "Add a dark gradient under the text, {v1}up to {/v1}65% black at the bottom.",
        "{now}Now the title {ok}is easy to read.",
        "It works on every photo card.",
        "It's {hl}one line of {save}CSS. Save it.",
        "Comment repo, and I'll send you the demo.",
    ],
    "music": "assets/music/breezy-indie-electronica-groove-at-108-b.mp3",
    "note": "65% black at the bottom suits light photos; on dark photos 40% is often enough. Keep the gradient only under the text so the top of the photo stays bright.",
    "caption": """Your text on a photo is unreadable. 1 line of CSS fixes it. Can people read the titles on your photo cards?

White text on a light photo has almost no contrast. A gradient from transparent to 65% black under the text makes it readable, and the top of the photo stays bright.

Comment REPO and I'll send you the demo.

#css #webdesign #frontend #uidesign #typography""",
}
