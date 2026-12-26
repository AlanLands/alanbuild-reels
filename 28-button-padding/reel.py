# Post 28 (mode "vars", two numbers): the button's padding 6px 10px -> 12px 24px. The side padding is 2 times the top padding.
V = [("Start for free", "14 days. No card needed.", "Sign up", "", "", ""),
     ("Join the waitlist", "We open in March.", "Join", " c2", "", " lm"),
     ("Get the newsletter", "One email every Friday.", "Subscribe", "", " dk", " lm"),
     ("Book a demo", "20 minutes on a call.", "Pick a time", " c3", "", " bk"),
     ("Go Pro", "$9 a month. Cancel any time.", "Upgrade", "", " gr", " wh"),
     ("Save your work", "Make a free account.", "Create account", " c4", "", ""),
     ("Invite your team", "Up to 5 people for free.", "Send invite", " c2", "", " bk"),
     ("Get the app", "For phone and desktop.", "Download", " c3", " lt", "")]
SU = lambda v: (f'<div class="su{v[4]}"><i class="mk{v[3]}"></i><h3>{v[0]}</h3>'
                f'<div class="act"><button class="btn{v[5]}">{v[2]}</button></div><p>{v[1]}</p></div>')
R = {
    "n": 28, "slug": "button-padding",
    "title": "Your button|is !too cramped.!",
    "labels": ["!6px 10px!", "+12px 24px+"],
    "problem": ["!6px! on top", "The text is squeezed."],
    "fix": ["+12px+ top, bottom", "+Sides: 2x that+"],
    "result": "+Room+ around|the text.",
    "wall_title": "Works on|+every button.+",
    "vars": [{"id": "top", "name": "Top", "from": 6, "to": 12, "unit": "px"}, {"id": "side", "name": "Sides", "from": 10, "to": 24, "unit": "px"}],
    "w": 300, "h": 226,
    "css": """
.su { width: 300px; padding: 30px 24px 18px; border-radius: 22px; background: #fff; box-shadow: 0 8px 24px rgb(0 0 0 / 8%); text-align: center; }
.mk { position: relative; display: block; width: 48px; height: 48px; margin: 0 auto 16px; border-radius: 14px; background: #a6ef6f; }
.mk::after { content: ""; position: absolute; inset: 13px; border-radius: 50%; border: 5px solid #1f4d12; }
.su h3 { font-size: 23px; line-height: 28px; font-weight: 800; letter-spacing: -0.03em; white-space: nowrap; }
.su p { margin-top: 2px; font-size: 13px; line-height: 20px; color: #6b6f66; white-space: nowrap; }
.act { display: flex; align-items: center; justify-content: center; height: 58px; margin-top: 6px; }
.btn { padding: calc(var(--top) * 1px) calc(var(--side) * 1px); border: 0; border-radius: 999px; background: #1f4d12; color: #fff;
  font-family: inherit; font-size: 16px; line-height: 18px; font-weight: 650; white-space: nowrap; }
.c2 { background: #ffd9b8; } .c3 { background: #cfe0ff; } .c4 { background: #ffd0e0; }
.dk { background: #14140f; color: #fff; } .gr { background: #1f4d12; color: #fff; } .lt { background: #eaf9dc; }
.dk p { color: #b9bdb2; } .gr p { color: #cfe6c4; }
.btn.lm { background: #a6ef6f; color: #14140f; } .btn.bk { background: #14140f; } .btn.wh { background: #fff; color: #14140f; }
""",
    "html": SU(V[0]),
    "focus": {"at": (150, 157), "land": (540, 714), "scale": 1.9},
    "wall": [SU(v) for v in V],
    "code": {"sel": ".btn", "lines": ["padding: [[12px]] [[24px]];"], "chips": ["top + bottom", "left + right", "sides = 2x"]},
    "check": {"sel": ".btn", "prop": "padding-top,padding-left", "box": True},
    "script": [
        "Your button is too cramped. {fix}One line of CSS fixes it.",
        "The padding is {p}6 pixels on top. {s}The text is squeezed.",
        "Make the top and bottom {v1}12 {/v1}pixels, {pull}and the sides {v2}2 times that, {/v2}24 pixels.",
        "{now}Now the text {ok}has space around it.",
        "It works on every button.",
        "It's {hl}one line of {save}CSS. Save it.",
        "Comment repo, and I'll send you the demo.",
    ],
    "music": "assets/music/sunny-future-funk-groove-at-114-bpm-chop.mp3",
    "note": "12px 24px is a good start for 16px text, not a law. Keep the sides at 2 times the top when you change the size. A full-width button gets its width from the layout, so there the side padding does not show.",
    "caption": """Your button is too cramped. 1 line of CSS fixes it. How much padding do your buttons have?

A button with padding: 6px 10px squeezes the text. Use 12px on the top and bottom and 24px on the sides: the side padding is 2 times the top padding.

Comment REPO and I'll send you the demo.

#css #webdesign #frontend #uidesign #buttons""",
}
