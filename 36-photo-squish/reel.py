# Post 36: object-fit: cover on a profile photo (mode "swap" + "reflow": the divider never rests across the photo).
# Every file in assets/img/ is a 16:9 crop of the Pexels photo with that id; the box is 252 x 252, so "fill" squeezes each one to 56% of its width.
PEOPLE = [(4296075, "White sneakers", "Mia Torres", "Shoe designer"), (12269762, "Grey lounge chair", "Leo Brandt", "Furniture maker"),
          (35632442, "Armchair between plants", "Nora Kim", "Interior stylist"), (29904622, "Stone vase", "Sam Okafor", "Sculptor"),
          (38986380, "Table lamp", "Ivy Chen", "Lighting designer"), (18646117, "Blue and white vases", "Tom Reyes", "Ceramic artist"),
          (5754116, "Pink flower in a vase", "Ana Novak", "Florist"), (31410610, "Wooden desk lamp", "Ben Hale", "Woodworker"),
          (13092315, "Pink chair with flowers", "Zoe Park", "Furniture painter")]
CARD = lambda p: (f'<div class="profile"><img src="assets/img/{p[0]}.jpg" alt="{p[1]}">'
                  f'<div class="who"><div><b>{p[2]}</b><span>{p[3]}</span></div><i class="fol">Follow</i></div></div>')
R = {
    "n": 36, "slug": "photo-squish",
    "title": "Your photo|is !squished.!",
    "labels": ["!fill!", "+cover+"],
    "problem": ["Default: !fill!", "Squeezed to fit."],
    "fix": ["Set +cover+."],
    "result": "+Real shape.+|Not squished.",
    "wall_title": "Works on|+every photo.+",
    "swap": {"name": "object-fit", "from": "fill", "to": "cover"},
    "w": 280, "h": 336, "reflow": True,
    "css": """
.profile { width: 280px; padding: 14px 14px 16px; border-radius: 26px; background: #fff; box-shadow: 0 8px 24px rgb(0 0 0 / 8%); }
.profile img { display: block; width: 252px; height: 252px; border-radius: 16px; }
.who { display: flex; align-items: center; justify-content: space-between; margin-top: 14px; padding: 0 4px; }
.who b { display: block; font-size: 18px; line-height: 22px; font-weight: 750; letter-spacing: -0.02em; white-space: nowrap; }
.who span { display: block; font-size: 13px; line-height: 18px; font-weight: 550; color: #6b6f66; white-space: nowrap; }
.fol { flex: none; padding: 0 16px; border-radius: 999px; background: #1f4d12; color: #fff; font-size: 13px; line-height: 34px; font-weight: 700; font-style: normal; }
.fx .profile img { object-fit: cover; }
""",
    "html": CARD(PEOPLE[0]),
    "focus": {"at": (140, 250), "land": (540, 800), "scale": 1.4},
    "wall": [CARD(p) for p in PEOPLE],
    "code": {"sel": ".profile img", "lines": ["object-fit: [[cover]];"], "chips": ["keeps shape", "crops sides"]},
    "check": {"sel": "img", "prop": "object-fit"},
    "script": [
        "Your photo is squished. {fix}One line of CSS fixes it.",
        "The default object-fit is {p}fill. {s}It squeezes a wide photo to fit.",
        "Set object-fit {v1}to cover. {/v1}The photo keeps its shape and gets cropped.",
        "{now}Now the sneakers {ok}have their real shape.",
        "It works on every photo.",
        "It's {hl}one line of {save}CSS. Save it.",
        "Comment repo, and I'll send you the demo.",
    ],
    "music": "assets/music/sunny-lo-fi-hip-hop-groove-at-86-bpm-dus.mp3",
    "note": "cover crops what does not fit, here the left and right ends of the photo. If it cuts off something important, move the crop with object-position, or use contain to show the whole photo with empty bands. Works in all current browsers; Internet Explorer never supported it.",
    "caption": """Your photo is squished. 1 line of CSS fixes it. Do the photos in your square boxes look too thin?

A 16:9 photo in a square box is squeezed to 56% of its width, because the default object-fit is fill. object-fit: cover keeps the photo's shape and crops the sides instead. It works in all current browsers.

Comment REPO and I'll send you the demo.

#css #webdesign #frontend #uidesign #objectfit""",
}
