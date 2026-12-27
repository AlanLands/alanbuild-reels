# Post 50: letter-spacing 0 -> 0.08em on 11px uppercase labels. Mode "vars" (one number).
# At 0 the bold capitals touch each other and read as one block; 0.08em gives each letter room.
STATS = [("Q3 report", [("Monthly revenue", "$48,210", "+12%"), ("Active users", "9,340", "+8%"), ("Churn rate", "2.1%", "-0.4")], ""),
         ("This week", [("New signups", "1,286", "+21%"), ("Page views", "84,900", "+5%"), ("Bounce rate", "38%", "-3%")], "#1d4ed8"),
         ("Store", [("Total orders", "3,412", "+9%"), ("Average basket", "$62", "+4%"), ("Return rate", "4.8%", "-1%")], "#0f766e"),
         ("Support", [("Open tickets", "128", "-14%"), ("Median reply", "2h 10m", "-22%"), ("Happy users", "94%", "+2%")], "#be185d"),
         ("Podcast", [("Weekly listens", "22,400", "+18%"), ("New followers", "1,050", "+7%"), ("Average minutes", "31", "+3")], "#7c3aed"),
         ("Gym app", [("Workouts logged", "6,780", "+11%"), ("Members", "2,145", "+6%"), ("Monthly cancels", "57", "-9%")], "#b45309"),
         ("Newsletter", [("Subscribers", "18,920", "+4%"), ("Open rate", "46%", "+2%"), ("Click rate", "7.3%", "+1%")], "#15803d"),
         ("Marketplace", [("Gross volume", "$1.2M", "+16%"), ("Sellers", "4,820", "+10%"), ("Disputes", "0.6%", "-0.2")], "#c2410c")]
ST = lambda s: (f'<div class="sx"><span class="hd"><i{f" style=\"background:{s[2]}\"" if s[2] else ""}></i>{s[0]}</span>'
                + "".join(f'<div class="st"><span class="label">{l}</span><div class="nm"><b>{v}</b><em>{d}</em></div></div>' for l, v, d in s[1])
                + '</div>')
R = {
    "n": 50, "slug": "caps-tracking",
    "title": "Your small caps|are !cramped.!",
    "labels": ["!0em! spacing", "+0.08em+"],
    "problem": ["!0em! spacing", "Letters too close."],
    "fix": ["+0.08em+ apart."],
    "result": "+Clear+ labels.|Easy to scan.",
    "wall_title": "Works on|+every label.+",
    "vars": [{"id": "ls", "name": "Spacing", "from": 0, "to": 0.08, "unit": "em", "step": 0.01}],
    "w": 190, "h": 254,   # measured in Chrome with the kit font: 254 at 0 and at 0.08em; widest label 129 of 158 px
    "css": """
.sx { width: 190px; padding: 14px 16px 12px; border-radius: 20px; background: #fff; box-shadow: 0 8px 24px rgb(0 0 0 / 8%); }
.hd { display: flex; align-items: center; gap: 7px; font-size: 13px; line-height: 18px; font-weight: 700; color: #22251f; }
.hd i { flex: none; width: 8px; height: 8px; border-radius: 50%; background: var(--acc); }
.st { margin-top: 10px; padding-top: 10px; border-top: 1px solid #ecede8; }
.label { display: block; font-size: 11px; line-height: 14px; font-weight: 800; text-transform: uppercase; color: #464a41; white-space: nowrap; letter-spacing: calc(var(--ls) * 1em); }
.nm { display: flex; align-items: baseline; justify-content: space-between; margin-top: 3px; }
.nm b { font-size: 26px; line-height: 32px; font-weight: 800; letter-spacing: -0.03em; color: #1b1d18; }
.nm em { padding: 0 6px; border-radius: 999px; background: var(--acc2); color: var(--acc); font-size: 11px; line-height: 20px; font-weight: 700; font-style: normal; }
""",
    "html": ST(STATS[0]),
    "focus": {"at": (60, 50), "land": (430, 700), "scale": 2.35},
    "wall": [ST(s) for s in STATS],
    "code": {"sel": ".label", "lines": ["letter-spacing: [[0.08em]];"], "chips": ["0.08em apart", "11px caps"]},
    "check": {"sel": ".label", "prop": "letter-spacing", "box": True},
    "script": [
        "Your small caps are cramped. {fix}One line of CSS fixes it.",
        "The letter spacing is {p}0. {s}The capitals touch each other.",
        "Set letter spacing {v1}to {/v1}0.08 em. Each letter gets a little room.",
        "{now}Now the labels are {ok}clear and easy to scan.",
        "It works on every stats card.",
        "It's {hl}one line of {save}CSS. Save it.",
        "Comment repo, and I'll send you the demo.",
    ],
    "music": "assets/music/breezy-city-pop-groove-at-114-bpm-clean.mp3",
    "note": "Small uppercase labels (about 10-13px) need extra letter spacing, 0.05em to 0.1em; use em so it grows with the font. Do not add it to normal lowercase text or big headlines: those usually need 0 or less. Works in every browser.",
    "caption": """Your small uppercase labels are cramped. 1 line of CSS fixes it. How much letter spacing do your labels have?

At 11px, bold capitals with letter-spacing 0 touch each other and read as one block. letter-spacing: 0.08em gives each letter room, so the labels are easy to scan. Works in every browser.

Comment REPO and I'll send you the demo.

#css #webdesign #frontend #uidesign #typography""",
}
