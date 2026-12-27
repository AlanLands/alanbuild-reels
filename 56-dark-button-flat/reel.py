# Post 56 (mode "vars", one number): a 1px inset white top line on a dark button, 0% -> 25% white.
# Without it the dark button reads as a flat sticker; the light top edge makes it look raised.
# (title, sub line, button label, button colour)
V = [("Pro plan", "$12 a month", "Start free trial", ""),
     ("Book a call", "30 minutes with our team", "Pick a time", "#172554"),
     ("Your cart", "3 items, free shipping", "Check out", "#18181b"),
     ("New update", "Version 2.4 is ready", "Install now", "#3b0764"),
     ("Delete project?", "This can't be undone", "Delete forever", "#7f1d1d"),
     ("Join the list", "One email a week", "Subscribe", "#134e4a"),
     ("Table for 2", "Friday at 8:00 pm", "Confirm booking", "#5c230d"),
     ("Invite your team", "5 seats left on this plan", "Send invites", "#1e293b"),
     ("Order ready", "Pick up at counter 4", "I'm on my way", "#312e81")]
BC = lambda v: (f'<div class="bc"{f" style=\"--bc:{v[3]}\"" if v[3] else ""}><h3>{v[0]}</h3><p>{v[1]}</p>'
                f'<button type="button" class="btn">{v[2]}</button></div>')
R = {
    "n": 56, "slug": "dark-button-flat",
    "title": "Your dark button|looks !flat.!",
    "labels": ["!0%! white", "+25%+ white"],
    "problem": ["!0%! white", "No light on top."],
    "fix": ["Add a +top line.+"],
    "result": "+Raised+ off|the card.",
    "wall_title": "Works on|+every button.+",
    "vars": [{"id": "hi", "name": "Highlight", "from": 0, "to": 25, "unit": "%", "step": 5}],
    "w": 260, "h": 162, "zoom": 3,
    "css": """
.bc { width: 260px; padding: 20px; border-radius: 22px; background: #fff; box-shadow: 0 8px 24px rgb(0 0 0 / 8%); }
.bc h3 { font-size: 22px; line-height: 26px; font-weight: 800; letter-spacing: -0.03em; white-space: nowrap; }
.bc p { margin-top: 4px; font-size: 14px; line-height: 20px; font-weight: 550; color: #6b6f66; white-space: nowrap; }
.btn { display: block; width: 100%; height: 56px; margin-top: 16px; padding: 0; border: 0; border-radius: 14px; background: var(--bc, #14380a); color: #fff;
  font-family: inherit; font-size: 17px; line-height: 56px; font-weight: 700; letter-spacing: -0.01em; white-space: nowrap;
  box-shadow: inset 0 1px 0 rgb(255 255 255 / calc(var(--hi) * 1%)); }
""",
    "html": BC(V[0]),
    "focus": {"at": (220, 86), "land": (700, 760), "scale": 2.4},
    "wall": [BC(v) for v in V],
    "code": {"sel": ".btn", "lines": ["box-shadow: inset 0 [[1px]] 0", "  rgb(255 255 255 / [[25%]]);"], "chips": ["1px on top", "25% white"]},
    "check": {"sel": ".btn", "prop": "box-shadow"},
    "script": [
        "Your dark button looks flat. {fix}One line of CSS fixes it.",
        "The top edge has {p}0% white. {s}It looks flat.",
        "Add a 1 pixel inset line, {v1}up to {/v1}25% white. The top edge catches the light.",
        "{now}Now the button looks {ok}raised off the card.",
        "It works on every button.",
        "It's {hl}one line of {save}CSS. Save it.",
        "Comment repo, and I'll send you the demo.",
    ],
    "music": "assets/music/breezy-lo-fi-hip-hop-groove-at-90-bpm-du.mp3",
    "note": "15% to 25% white works on most dark buttons. On a light button a white line does almost nothing: use a slightly darker bottom line instead. Inset box-shadow works in every current browser.",
    "caption": """Your dark button looks flat. 1 line of CSS fixes it. Does your main button have a top edge?

This dark green button has no light on its top edge, so it looks like a flat sticker. An inset box-shadow draws a 1px line of 25% white along the top, and the button looks raised off the card.

Comment REPO and I'll send you the demo.

#css #webdesign #frontend #uidesign #buttondesign""",
}
