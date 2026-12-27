# Post 40: box-sizing: border-box on an input that is width: 100% + padding (mode "swap" + "reflow").
# Measured in Chrome with the kit font: before, every input below is 252px wide in a 208px space (28px outside the card); after, 208px.
FORMS = [("Log in", "mia@example.com", "Keep me logged in", "Log in", "No account?", "Sign up", ""),
         ("Sign up", "leo@example.com", "Send me product news", "Create account", "Have an account?", "Log in", "--ac:#1d4ed8;--tint:#eef3ff"),
         ("New password", "nora@example.com", "Log out other devices", "Send reset link", "Remembered it?", "Log in", "--ac:#c2410c;--tint:#fff3ea"),
         ("Join the list", "sam@example.com", "Tell me when it opens", "Join", "Already invited?", "Log in", "--ac:#7c3aed;--tint:#f4efff"),
         ("Newsletter", "ivy@example.com", "One email a week", "Subscribe", "Not for you?", "Unsubscribe", "--ac:#0f766e;--tint:#eaf7f5"),
         ("Invite a friend", "tom@example.com", "Add a personal note", "Send invite", "Out of invites?", "Get more", "--ac:#be185d;--tint:#fdeef4"),
         ("Track order", "Order 48213", "Email me updates", "Track", "No order number?", "Get help", "--ac:#b45309;--tint:#fdf4e3"),
         ("Redeem code", "PINE-2026-GIFT", "Apply to my next bill", "Redeem", "No code?", "Buy a gift card", "--ac:#334155;--tint:#eef1f5"),
         ("Book a demo", "ana@example.com", "Add it to my calendar", "Pick a time", "Just looking?", "See pricing", "--ac:#4d7c0f;--tint:#f1f7e6")]
FORM = lambda f: (f'<div class="login"{f" style=\"{f[6]}\"" if f[6] else ""}><div class="pane"><div class="top"><i class="mark"></i><b>{f[0]}</b></div>'
                  f'<input type="text" value="{f[1]}" aria-label="{f[0]}">'
                  f'<div class="keep"><i class="tick"></i>{f[2]}</div><button type="button" class="send">{f[3]}</button>'
                  f'<div class="foot">{f[4]} <u>{f[5]}</u></div></div></div>')
R = {
    "n": 40, "slug": "box-sizing",
    "title": "Your input sticks|!out of its card.!",
    "labels": ["!content-box!", "+border-box+"],
    "problem": ["!44px! too wide", "Padding plus border."],
    "fix": ["Set +border-box+."],
    "result": "+Fits+ inside|the card.",
    "wall_title": "Works on|+every input.+",
    "swap": {"name": "box-sizing", "from": "content-box", "to": "border-box"},
    "w": 296, "h": 250, "zoom": 2.4, "reflow": True,
    "css": """
.login { width: 296px; padding: 0 28px; --ac: #1f4d12; --tint: #f3f9ee; }   /* 28px of air at each side: room for the input that sticks out */
.pane { padding: 14px 16px 16px; border-radius: 22px; background: #fff; box-shadow: 0 8px 24px rgb(0 0 0 / 8%); }
.top { display: flex; align-items: center; gap: 10px; }
.top b { font-size: 22px; line-height: 28px; font-weight: 800; letter-spacing: -0.03em; white-space: nowrap; }
.mark { position: relative; flex: none; width: 28px; height: 28px; border-radius: 50%; background: var(--ac); }
.mark::after { content: ""; position: absolute; inset: 8px; border-radius: 50%; border: 3px solid #fff; }
.login input { display: block; width: 100%; margin-top: 10px; padding: 12px 20px; border: 2px solid var(--ac); border-radius: 12px; background: var(--tint); color: #14140f; font-family: inherit; font-size: 16px; line-height: 20px; font-weight: 550; outline: 0; }
.keep { display: flex; align-items: center; gap: 8px; margin-top: 16px; font-size: 13px; line-height: 20px; font-weight: 550; color: #3f433a; white-space: nowrap; }
.tick { position: relative; flex: none; width: 18px; height: 18px; border-radius: 5px; background: var(--ac); }
.tick::after { content: ""; position: absolute; left: 6px; top: 2.5px; width: 6px; height: 10px; border: solid #fff; border-width: 0 2px 2px 0; transform: rotate(45deg); }
.send { display: block; width: 100%; margin-top: 16px; border: 0; border-radius: 12px; background: var(--ac); color: #fff; font-family: inherit; font-size: 16px; line-height: 48px; font-weight: 750; text-align: center; }
.foot { margin-top: 16px; font-size: 13px; line-height: 18px; font-weight: 550; color: #6b6f66; text-align: center; white-space: nowrap; }
.foot u { color: var(--ac); font-weight: 700; text-decoration: none; }
/* before: content-box is the browser default for a text input (written out because this page has a border-box reset). width: 100% + padding + border. */
.b4 input { box-sizing: content-box; }
/* after: the one line. width: 100% now includes the padding and the border. */
.fx input { box-sizing: border-box; }
""",
    "html": FORM(FORMS[0]),
    # scale 1.49: the whole input and the header stay inside the IG text box in the close-up and during the camera moves; the row under the input is under the mask
    "focus": {"at": (282, 76), "land": (935, 738), "scale": 1.49},
    "wall": [FORM(f) for f in FORMS],
    "code": {"sel": "input", "lines": ["box-sizing: [[border-box]];"], "chips": ["with padding", "with border"]},
    "check": {"sel": "input", "prop": "box-sizing", "box": True},
    "script": [
        "Your input sticks out of its card. {fix}One line of CSS fixes it.",
        "It is {p}44 pixels too wide. {s}That's the padding and border.",
        "Set box-sizing {v1}to border-box. {/v1}The width then includes padding and border.",
        "{now}Now the input {ok}fits inside the card.",
        "It works on every input.",
        "It's {hl}one line of {save}CSS. Save it.",
        "Comment repo, and I'll send you the demo.",
    ],
    "music": "assets/music/sunny-uk-garage-groove-at-132-bpm-shuffl.mp3",
    "note": "Works in every browser. Most projects set it once for everything: *, *::before, *::after { box-sizing: border-box; }. If a fixed width was sized with content-box on purpose, it gets smaller by its padding and border, so check those after you add the line.",
    "caption": """Your input sticks out of its card. 1 line of CSS fixes it. Has width: 100% ever broken one of your forms?

This input is width: 100% with 20px padding and a 2px border on each side, so it is 44px wider than the space in the card. box-sizing: border-box makes the width include the padding and the border. It works in every browser.

Comment REPO and I'll send you the demo.

#css #webdesign #frontend #uidesign #boxsizing""",
}
