# Post 61 (mode "vars", one number): dark-mode page background lightness 0% -> 8%.
# Pure black (#000) behind white text is the harshest contrast a screen can show; a dark grey page (8% light, near Material's #121212) is softer.
# (screen title, card 1 label, card 1 value, card 2 label, card 2 value, bar % , accent)
V = [("Today", "Steps", "8,240", "Sleep", "7h 20m", 72, ""),
     ("Wallet", "Balance", "$2,418", "Spent", "$312", 40, "#60a5fa"),
     ("Focus", "Deep work", "3h 05m", "Breaks", "4", 60, "#f472b6"),
     ("Weather", "Now", "18°", "Rain", "20%", 20, "#38bdf8"),
     ("Run", "Distance", "5.2 km", "Pace", "5:41", 85, "#fb923c"),
     ("Inbox", "Unread", "12", "Sent", "48", 30, "#a3e635"),
     ("Water", "Drunk", "1.6 L", "Goal", "2.5 L", 64, "#22d3ee"),
     ("Music", "Played", "42 min", "Songs", "11", 50, "#facc15"),
     ("Budget", "Food", "$184", "Left", "$216", 46, "#34d399")]
APP = lambda v: (f'<div class="app"{f" style=\"--ac:{v[6]}\"" if v[6] else ""}><div class="hd"><b>{v[0]}</b><i class="av">AL</i></div>'
                 f'<div class="cds"><div class="cd"><span>{v[1]}</span><strong>{v[2]}</strong><em class="bar"><u style="width:{v[5]}%"></u></em></div>'
                 f'<div class="cd"><span>{v[3]}</span><strong>{v[4]}</strong><em class="bar"><u style="width:{100 - v[5]}%"></u></em></div></div></div>')
R = {
    "n": 61, "slug": "dark-too-black",
    "title": "Your dark mode|is !too black.!",
    "labels": ["!0%! light", "+8%+ light"],
    "problem": ["!0%! light", "Pure black glares."],
    "fix": ["Go +8% light.+"],
    "result": "+Dark grey.+|Easier on eyes.",
    "wall_title": "Works on|+every dark screen.+",
    "vars": [{"id": "lt", "name": "Lightness", "from": 0, "to": 8, "unit": "%"}],
    "w": 340, "h": 216, "zoom": 2,
    "css": """
.app { width: 340px; padding: 20px; border-radius: 26px; background: hsl(0 0% calc(var(--lt) * 1%)); color: #fff; box-shadow: 0 8px 24px rgb(0 0 0 / 12%); }
.hd { display: flex; align-items: center; justify-content: space-between; }
.hd b { font-size: 26px; line-height: 32px; font-weight: 800; letter-spacing: -0.03em; white-space: nowrap; }
.av { flex: none; width: 32px; height: 32px; border-radius: 50%; background: var(--ac, var(--acc2)); color: #111; font-size: 12px; line-height: 32px; font-weight: 800; font-style: normal; text-align: center; }
.cds { display: flex; gap: 12px; margin-top: 18px; }
.cd { flex: 1; padding: 16px; border-radius: 18px; background: hsl(0 0% 15%); }
.cd span { display: block; font-size: 13px; line-height: 18px; font-weight: 600; color: #b8b8b8; white-space: nowrap; }
.cd strong { display: block; margin-top: 4px; font-size: 26px; line-height: 32px; font-weight: 800; letter-spacing: -0.03em; white-space: nowrap; }
.bar { display: block; height: 6px; margin-top: 12px; border-radius: 3px; background: hsl(0 0% 26%); overflow: hidden; }
.bar u { display: block; height: 6px; border-radius: 3px; background: var(--ac, var(--acc2)); }
""",
    "html": APP(V[0]),
    "focus": {"at": (170, 108), "land": (540, 720), "scale": 1.08},
    "wall": [APP(v) for v in V],
    "code": {"sel": ".app", "lines": ["background: hsl(0 0% [[8%]]);"], "chips": ["8% light", "not #000"]},
    "check": {"sel": ".app", "prop": "background-color"},
    "script": [
        "Your dark mode is too black. {fix}One line of CSS fixes it.",
        "This page is {p}0% light. {s}Pure black glares.",
        "Take the lightness {v1}up to {/v1}8%. Dark grey is softer on the eyes.",
        "{now}Now white text {ok}is easier to read.",
        "It works on every dark screen.",
        "It's {hl}one line of {save}CSS. Save it.",
        "Comment repo, and I'll send you the demo.",
    ],
    "music": "assets/music/breezy-acoustic-pop-groove-at-102-bpm-st.mp3",
    "note": "8% light is close to the #121212 that Material Design uses for dark themes. Keep cards lighter than the page (here 15%) so they still stand out. hsl() works in every current browser.",
    "caption": """Your dark mode is too black. 1 line of CSS fixes it. Is your dark page pure black?

A pure black page (0% light) behind white text is the harshest contrast a screen can show, and the text glares. Set the page to hsl(0 0% 8%): dark grey is softer on the eyes and the cards still stand out at 15%.

Comment REPO and I'll send you the demo.

#css #webdesign #frontend #uidesign #darkmode""",
}
