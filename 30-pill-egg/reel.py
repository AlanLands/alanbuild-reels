# Post 30: a wide button with border-radius: 50% is an ellipse. 999px makes it a pill. Mode "swap".
V = [("Ready to start?", "Get started", "No credit card needed.", "#1f4d12", "#fff"),
     ("Join the newsletter", "Subscribe", "One email a week.", "#a6ef6f", "#14140f"),
     ("Your cart is ready", "Check out", "Free shipping today.", "#14140f", "#fff"),
     ("Try the pro plan", "Upgrade now", "Cancel any time.", "#2f6bff", "#fff"),
     ("Save your work", "Create account", "It takes 1 minute.", "#6b4eff", "#fff"),
     ("New here?", "Take the tour", "5 short steps.", "#1f4d12", "#fff"),
     ("Like the app?", "Leave a review", "It helps a lot.", "#ff8a3d", "#14140f"),
     ("Need a hand?", "Contact us", "We answer in 1 day.", "#14140f", "#a6ef6f")]
PC = lambda v: (f'<div class="pc"><h4>{v[0]}</h4><button class="btn" style="background:{v[3]};color:{v[4]}">{v[1]}</button>'
                f'<p>{v[2]}</p></div>')
R = {
    "n": 30, "slug": "pill-egg",
    "title": "Your pill button|is !an egg.!",
    "labels": ["!50%! egg", "+999px+ pill"],
    "problem": ["!50%! radius", "That makes an ellipse."],
    "fix": ["Use +999px.+"],
    "result": "+A real pill.+|Not an egg.",
    "wall_title": "Works on|+every button.+",
    "swap": {"name": "border-radius", "from": "50%", "to": "999px"},
    "w": 280, "h": 172, "zoom": 2.6,
    "css": """
.pc { width: 280px; padding: 24px 30px 22px; border-radius: 22px; background: #fff; box-shadow: 0 8px 24px rgb(0 0 0 / 8%); text-align: center; }
.pc h4 { font-size: 20px; line-height: 24px; font-weight: 800; letter-spacing: -0.02em; white-space: nowrap; }
.btn { display: block; width: 220px; height: 56px; margin-top: 16px; border: 0; border-radius: 50%; font: inherit; font-size: 17px; line-height: 56px; font-weight: 700; letter-spacing: -0.01em; white-space: nowrap; }
.pc p { margin-top: 12px; font-size: 13px; line-height: 18px; font-weight: 550; color: #6b6f66; white-space: nowrap; }
.fx .btn { border-radius: 999px; }
""",
    "html": PC(V[0]),
    "focus": {"at": (140, 92), "land": (540, 705), "scale": 1.6},
    "wall": [PC(v) for v in V],
    "code": {"sel": ".btn", "lines": ["border-radius: [[999px]];"], "chips": ["round ends", "any width"]},
    "check": {"sel": ".btn", "prop": "border-radius"},
    "script": [
        "Your pill button is an egg. {fix}One line of CSS fixes it.",
        "The border radius is {p}50%. {s}That makes an ellipse.",
        "Set it {v1}to 999 pixels. {/v1}The ends become half circles, the top stays straight.",
        "{now}Now the button is {ok}a real pill.",
        "It works on every button.",
        "It's {hl}one line of {save}CSS. Save it.",
        "Comment repo, and I'll send you the demo.",
    ],
    "music": "assets/music/sunny-indie-electronica-groove-at-110-bp.mp3",
    "note": "999px is more than half the height of any normal button, so the browser cuts it down to exactly half the height. Keep 50% for squares that should be circles, like avatars.",
    "caption": """Your pill button is an egg. 1 line of CSS fixes it. Do your buttons use border-radius: 50%?

50% means half the width and half the height. On a 220 by 56 pixel button that is a 110 by 28 pixel curve, so the button is an ellipse. With 999px the browser cuts the radius down to half the height: the ends are half circles and the top and bottom stay straight.

Comment REPO and I'll send you the demo.

#css #webdesign #frontend #uidesign #borderradius""",
}
