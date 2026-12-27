# Post 35 (mode "vars", one number): the focus ring's outline-offset 0 -> 3px.
# The ring is a 2px outline in the same colour as the button. At offset 0 it touches the button and the two read as one shape.
# (title, button label, icon path, button + ring colour, icon tint)
V = [("Save your work?", "Save changes", "M5 12.5l4.5 4.5L19 7.5", "", ""),
     ("Get the newsletter", "Subscribe", "M4 7h16v11H4zM4 8l8 6 8-6", "#1d4ed8", "#dbe7ff"),
     ("Delete this file?", "Delete file", "M6 6l12 12M18 6L6 18", "#be123c", "#ffe0e6"),
     ("Turn on alerts?", "Turn on", "M6 17v-6a6 6 0 0112 0v6M4 17h16M10 20.5h4", "#7c3aed", "#ece4ff"),
     ("Go to checkout?", "Pay $84", "M6 8h12l-1 12H7zM9 8V7a3 3 0 016 0v1", "#c2410c", "#fdecc8"),
     ("Invite your team", "Send invites", "M12 5v14M5 12h14", "#0f766e", "#d5f5ee"),
     ("Update is ready", "Install now", "M12 4v12M6 11l6 6 6-6M5 20h14", "#334155", "#e4e4ea"),
     ("Book this table?", "Confirm", "M5 7h14v13H5zM5 11h14M9 4v4M15 4v4", "#b45309", "#fdecc8"),
     ("Follow this studio", "Follow", "M12 20s-7-4.5-7-10a4 4 0 017-2.5A4 4 0 0119 10c0 5.5-7 10-7 10z", "#be185d", "#ffe0e6")]
FR = lambda v: (f'<div class="fr"{f" style=\"--bc:{v[3]};--tn:{v[4]}\"" if v[3] else ""}><i class="mk"><svg class="gl" viewBox="0 0 24 24"><path d="{v[2]}"/></svg></i>'
                f'<h3>{v[0]}</h3><button type="button" class="btn foc">{v[1]}</button></div>')
R = {
    "n": 35, "slug": "focus-ring",
    "title": "Your focus ring is|!stuck to the button.!",
    "labels": ["!0px! gap", "+3px+ gap"],
    "problem": ["!0px! gap", "You can't see it."],
    "fix": ["Add a +3px+ gap."],
    "result": "A +clear gap+|around the button.",
    "wall_title": "Works on|+every button.+",
    "vars": [{"id": "off", "name": "Offset", "from": 0, "to": 3, "unit": "px"}],
    "w": 260, "h": 198, "zoom": 3,
    "css": """
.fr { width: 260px; padding: 24px 20px; border-radius: 22px; background: #fff; box-shadow: 0 8px 24px rgb(0 0 0 / 8%); text-align: center; }
.mk { display: grid; place-items: center; width: 44px; height: 44px; margin: 0 auto; border-radius: 14px; background: var(--tn, #a6ef6f); color: var(--bc, #1f4d12); }
.gl { display: block; width: 24px; height: 24px; fill: none; stroke: currentColor; stroke-width: 2.6; stroke-linecap: round; stroke-linejoin: round; }
.fr h3 { margin-top: 14px; font-size: 22px; line-height: 26px; font-weight: 800; letter-spacing: -0.03em; white-space: nowrap; }
.btn { display: block; width: 170px; height: 48px; margin: 18px auto 0; padding: 0; border: 0; border-radius: 14px; background: var(--bc, #1f4d12); color: #fff;
  font-family: inherit; font-size: 16px; line-height: 48px; font-weight: 700; letter-spacing: -0.01em; white-space: nowrap; }
/* the focus ring: a keyboard user sees it on :focus-visible; .foc shows the same state in the video */
.btn:focus-visible, .btn.foc { outline: 2px solid var(--bc, #1f4d12); outline-offset: calc(var(--off) * 1px); }
""",
    "html": FR(V[0]),
    # scale 1.36: the card title and the whole button with its ring stay inside the IG text box (y from 420) and above the mask (y 826)
    "focus": {"at": (130, 130), "land": (540, 623), "scale": 1.36},
    "wall": [FR(v) for v in V],
    "code": {"sel": "button:focus-visible", "lines": ["outline-offset: [[3px]];"], "chips": ["3px gap"]},
    "check": {"sel": ".btn", "prop": "outline-offset"},
    "script": [
        "Your focus ring is stuck to the button. {fix}One line of CSS fixes it.",
        "The gap is {p}0 pixels. {s}You can't see the ring.",
        "Set {v1}outline-offset to {/v1}3 pixels. That leaves a gap around the button.",
        "{now}Now the ring {ok}is easy to see.",
        "It works on every button.",
        "It's {hl}one line of {save}CSS. Save it.",
        "Comment repo, and I'll send you the demo.",
    ],
    "music": "assets/music/sunny-chillhop-groove-at-92-bpm-guitar-l.mp3",
    "note": "3px is a good start: 2px to 4px all work. The gap shows what is behind the button, so the ring still needs contrast with that background, and a parent with overflow: hidden can cut the ring off. outline-offset works in every current browser; before Safari 16.4 the ring has square corners.",
    "caption": """Your focus ring is stuck to the button. 1 line of CSS fixes it. Can you see the focus ring on your own buttons?

This button has a 2px focus outline in the same green as the button, and outline-offset is 0. The ring touches the button, so the two look like one shape. outline-offset: 3px moves the ring out and leaves a 3px gap. It works in every current browser. Before Safari 16.4 the ring has square corners.

Comment REPO and I'll send you the demo.

#css #webdesign #frontend #uidesign #accessibility""",
}
