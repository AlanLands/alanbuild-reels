# Post 41: letter-spacing on a big headline (mode "vars", one number, "reflow": the divider never rests across the text).
# Every headline below was measured in Chrome with the kit font: 2 lines with 0 and with -0.03em, same line breaks.
HEROES = [("New", "Design faster with your team", "One shared board for every project.", "Start free", "", ""),
          ("Hosting", "Websites that load instantly", "Fast hosting for small shops.", "Get started", "#dbe7ff;color:#1e3a8a", "#1d4ed8"),
          ("Sleep", "Sleep better in seven nights", "A 10 minute wind-down every evening.", "Try it free", "#e4e4ea;color:#27272a", "#334155"),
          ("Billing", "Invoices paid twice as fast", "Send, remind and get paid in one place.", "Send an invoice", "#fdecc8;color:#7a4a00", "#b45309"),
          ("Calendar", "Meetings that end on time", "A timer and an agenda in every call.", "Book a demo", "#ffe0e6;color:#9f1239", "#be185d"),
          ("Books", "Read one book every week", "15 minutes a day is enough.", "Start reading", "", "#0f766e"),
          ("Coffee", "Better coffee every month", "Fresh beans from small roasters.", "Subscribe", "#fdecc8;color:#7a4a00", "#c2410c"),
          ("Garden", "Grow herbs on your window", "Seeds, soil and a pot in one box.", "Order a kit", "", "#4d7c0f"),
          ("Hiring", "Meet your next best hire", "A short list in 48 hours.", "Post a job", "#dbe7ff;color:#1e3a8a", "#7c3aed")]
HERO = lambda p: (f'<div class="hero"><span class="eb"{f" style=\"background:{p[4]}\"" if p[4] else ""}>{p[0]}</span><h2>{p[1]}</h2>'
                  f'<div class="lead">{p[2]}</div><div class="act"><span class="btn"{f" style=\"background:{p[5]}\"" if p[5] else ""}>{p[3]}</span>'
                  f'<span class="lnk"{f" style=\"color:{p[5]}\"" if p[5] else ""}>See a demo</span></div></div>')
R = {
    "n": 41, "slug": "headline-tight",
    "title": "Your big headline|looks !loose.!",
    "labels": ["!0! spacing", "+-0.03em+"],
    "problem": ["!0! spacing", "Wide gaps between letters."],
    "fix": ["+Tighter+ letters."],
    "result": "Same headline.|Now it's +tight.+",
    "wall_title": "Works on|+every headline.+",
    "vars": [{"id": "ls", "name": "Spacing", "from": 0, "to": -0.03, "unit": "em", "step": 0.01}],
    "w": 340, "h": 264, "zoom": 2.2, "reflow": True,   # 2.2 leaves a gap between the card and the resting divider
    "css": """
.hero { width: 340px; padding: 26px 26px 24px; border-radius: 24px; background: #fff; box-shadow: 0 8px 24px rgb(0 0 0 / 8%); }
.eb { display: block; width: fit-content; padding: 0 10px; border-radius: 999px; background: #a6ef6f; color: #1f4d12; font-size: 12px; line-height: 22px; font-weight: 700; }
.hero h2 { margin-top: 12px; font-size: 40px; line-height: 44px; font-weight: 800; letter-spacing: calc(var(--ls) * 1em); }
.lead { margin-top: 10px; font-size: 15px; line-height: 22px; font-weight: 500; color: #6b6f66; white-space: nowrap; }
.act { display: flex; align-items: center; gap: 16px; margin-top: 18px; }
.btn { padding: 0 20px; border-radius: 999px; background: #1f4d12; color: #fff; font-size: 15px; line-height: 42px; font-weight: 700; white-space: nowrap; }
.lnk { font-size: 14px; line-height: 20px; font-weight: 650; color: #1f4d12; white-space: nowrap; }
""",
    "html": HERO(HEROES[0]),
    # scale 1.3: both lines of the headline stay inside the IG text box (x 135-945) and above the mask (y 826)
    "focus": {"at": (164, 104), "land": (540, 700), "scale": 1.3},
    "wall": [HERO(p) for p in HEROES],
    "code": {"sel": "h1, h2", "lines": ["letter-spacing: [[-0.03em]];"], "chips": ["3% of size", "big text"]},
    "check": {"sel": "h2", "prop": "letter-spacing"},
    "script": [
        "Your big headline looks loose. {fix}One line of CSS fixes it.",
        "The letter spacing {p}is 0. {s}See the wide gaps?",
        "Set letter spacing {v1}to minus {/v1}0.03 em. Big text needs tighter letters.",
        "{now}Now the headline looks {ok}tight and clean.",
        "It works on every big headline.",
        "It's {hl}one line of {save}CSS. Save it.",
        "Comment repo, and I'll send you the demo.",
    ],
    "music": "assets/music/sunny-acoustic-pop-groove-at-104-bpm-str.mp3",
    "note": "-0.03em is a good start for big bold headlines (about 32px and up), not a law: check it with your own font. Leave body text at the default spacing. letter-spacing works in every browser.",
    "caption": """Your big headline looks loose. 1 line of CSS fixes it. What letter-spacing do your headlines use?

Fonts are spaced for small text. At 40px with letter-spacing 0 the gaps between the letters look wide. letter-spacing: -0.03em moves every letter 1.2px closer, and because it is in em it scales with the font size. Use it on big headlines, not on body text.

Comment REPO and I'll send you the demo.

#css #webdesign #frontend #uidesign #typography""",
}
