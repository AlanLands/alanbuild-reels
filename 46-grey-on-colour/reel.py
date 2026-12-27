# Post 46: grey secondary text on a coloured card -> white at 70% (mode "swap").
# Contrast (WCAG, measured): #8a8a8a on #1f6b43 = 1.9:1; rgb(255 255 255 / 70%) on #1f6b43 = 4.1:1.
PLANS = [("Pro", "#1f6b43", "$24", "For small teams.", ["10 projects", "Email support"]),
         ("Team", "#1d5fb8", "$49", "For bigger teams.", ["50 projects", "Chat support"]),
         ("Studio", "#6a3fc0", "$79", "For agencies.", ["Client spaces", "Own domain"]),
         ("Starter", "#b83a2f", "$9", "For one person.", ["3 projects", "Help center"]),
         ("Plus", "#0d6f75", "$15", "For freelancers.", ["20 projects", "Invoices"]),
         ("Growth", "#a8380b", "$99", "For online shops.", ["Reports", "Phone support"]),
         ("Creator", "#a02b61", "$19", "For daily posters.", ["Scheduler", "Link page"]),
         ("Club", "#436c0d", "$12", "For local clubs.", ["Events", "Member list"]),
         ("Scale", "#4338ca", "$199", "For big companies.", ["SSO login", "Audit log"])]
PLAN = lambda p: (f'<div class="plan" style="background:{p[1]}"><div class="top"><b>{p[0]}</b><span class="pill" style="color:{p[1]}">Popular</span></div>'
                  f'<div class="ds mu">{p[3]}</div><div class="pr">{p[2]}<span class="mu"> /month</span></div>'
                  f'<div class="ft">' + "".join(f'<div class="mu"><i class="tk"></i>{f}</div>' for f in p[4]) + '</div></div>')
R = {
    "n": 46, "slug": "grey-on-colour",
    "title": "Gray text on color|looks !dead.!",
    "labels": ["!gray!", "+white 70%+"],
    "problem": ["!Plain! gray", "Dirty on green."],
    "fix": ["+White+ at 70%."],
    "result": "+Clean+ on|the color.",
    "wall_title": "Works on|+every color.+",
    "swap": {"name": "color", "from": "#8a8a8a", "to": "white 70%"},
    "w": 300, "h": 229,
    "css": """
.plan { width: 300px; padding: 20px 22px; border-radius: 22px; background: #1f6b43; color: #fff; box-shadow: 0 8px 24px rgb(0 0 0 / 10%); }
.top { display: flex; align-items: center; gap: 10px; }
.top b { font-size: 22px; line-height: 28px; font-weight: 750; letter-spacing: -0.02em; }
.pill { padding: 0 10px; border-radius: 999px; background: #fff; color: #1f6b43; font-size: 13px; line-height: 24px; font-weight: 700; }
.pr { margin-top: 10px; font-size: 44px; line-height: 48px; font-weight: 800; letter-spacing: -0.03em; white-space: nowrap; }
.pr span { font-size: 20px; font-weight: 650; letter-spacing: 0; }
.ds { margin-top: 2px; font-size: 19px; line-height: 24px; font-weight: 600; white-space: nowrap; }
.ft { margin-top: 12px; padding-top: 12px; border-top: 1px solid rgb(255 255 255 / 22%); }
.ft div { display: flex; align-items: center; gap: 10px; font-size: 19px; line-height: 26px; font-weight: 600; white-space: nowrap; }
.tk { flex: none; width: 11px; height: 6px; margin-top: -4px; border-left: 2.5px solid #fff; border-bottom: 2.5px solid #fff; transform: rotate(-45deg); }
.plan .mu { color: #8a8a8a; }
.fx .plan .mu { color: rgb(255 255 255 / 70%); }
""",
    "html": PLAN(PLANS[0]),
    "focus": {"at": (106, 62), "land": (540, 660), "scale": 1.3},
    "wall": [PLAN(p) for p in PLANS],
    "code": {"sel": ".plan .mu", "lines": ["color: [[rgb(255 255 255 / 70%)]];"], "chips": ["white", "70% opacity"]},
    "check": {"sel": ".ds", "prop": "color"},
    "script": [
        "Gray text on color looks dead. {fix}One line of CSS fixes it.",
        "This small text is {p}plain gray. {s}It looks dirty on green.",
        "Set the color {v1}to white at 70%. {/v1}{pull}Now the green shows through the text.",
        "{now}The text {ok}matches the card.",
        "It works on every color card.",
        "It's {hl}one line of {save}CSS. Save it.",
        "Comment repo, and I'll send you the demo.",
    ],
    "music": "assets/music/sunny-liquid-drum-and-bass-groove-at-172.mp3",
    "note": "On this green, #8a8a8a has a contrast of about 1.9:1; white at 70% has about 4.1:1. On light or very pale colors use a dark text with opacity instead, and check the contrast for small text.",
    "caption": """Gray text on a colored card looks dead. 1 line of CSS fixes it. Is your small text gray on color?

On this green card, mid gray (hex 8a8a8a) has a contrast of about 1.9:1 and looks dirty. color: rgb(255 255 255 / 70%) lets the green show through the text, so it matches the card and the contrast goes up to about 4.1:1.

Comment REPO and I'll send you the demo.

#css #webdesign #frontend #uidesign #color""",
}
