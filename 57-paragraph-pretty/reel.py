# Post 57: text-wrap: pretty on a paragraph (mode "swap" + "reflow").
# Every paragraph below was measured in Chrome with the kit font at 282 px (16/24, weight 450), and at 280-286 px:
# 4 lines, 1 word on the last line with wrap; 4 lines, 2 words on the last line with pretty.
ARTS = [("Work", "Files that sort", "Name your files by date first. They sort themselves, and you find the work from last week in two seconds flat.", "RA", "Rita Alves", 3, "", ""),
        ("Team", "Afternoon standups", "We moved our standups to the afternoon and found that people came with real questions instead of plans.", "JM", "Jon Mertz", 4, "#dbe7ff;color:#1e3a8a", "#1d4ed8"),
        ("Hiring", "Day one starts early", "Good onboarding starts before day one, with a short note that tells new people what their first week looks like.", "PL", "Pia Lund", 5, "#fdecc8;color:#7a4a00", "#c2410c"),
        ("Writing", "Error text first", "Write the error message first. If you cannot explain the problem in one sentence, the screen is not ready yet.", "OD", "Omar Diaz", 3, "#ffe0e6;color:#9f1239", "#be185d"),
        ("Food", "Bread a day early", "Bake the bread a day early. The crumb sets overnight, and the slices come out clean and even in the morning.", "KV", "Kai Voss", 2, "#fdecc8;color:#7a4a00", "#b45309"),
        ("Testing", "Three tests first", "Run three short tests before launch: one on a slow phone, one with a screen reader, and one with no mouse.", "EH", "Eva Holm", 4, "#e4e4ea;color:#27272a", "#334155"),
        ("News", "Reading room opens", "The new reading room opens on Monday with forty seats, quiet hours until noon, and free tea at the front desk.", "TS", "Tia Sato", 2, "#dbe7ff;color:#1e3a8a", "#7c3aed"),
        ("Garden", "Tomato season", "Our garden club plants tomatoes in late spring, when the soil is warm enough and the nights stay mild and dry.", "BN", "Ben Nash", 3, "", "#4d7c0f"),
        ("Travel", "One-card packing", "A good packing list fits on one small card: what you wear, what you charge, and what you cannot buy there.", "LF", "Lea Faro", 6, "#ffe0e6;color:#9f1239", "#0f766e")]
ART = lambda a: (f'<div class="art"><div class="mt"><span class="tg"{f" style=\"background:{a[6]}\"" if a[6] else ""}>{a[0]}</span><span>{a[5]} min read</span></div>'
                 f'<h3>{a[1]}</h3><p>{a[2]}</p>'
                 f'<div class="ft"><i class="avt"{f" style=\"background:{a[7]}\"" if a[7] else ""}>{a[3]}</i><span>{a[4]}</span><b>Read</b></div></div>')
R = {
    "n": 57, "slug": "paragraph-pretty",
    "title": "Your paragraph ends|with !one word.!",
    "labels": ["!wrap!", "+pretty+"],
    "problem": ["!1 word! alone", "The rest is empty."],
    "fix": ["Set +pretty+."],
    "result": "+2 words+ on|the last line.",
    "wall_title": "Works on|+every card.+",
    "swap": {"name": "text-wrap", "from": "wrap", "to": "pretty"},
    "w": 326, "h": 240, "reflow": True,
    "css": """
.art { width: 326px; padding: 20px 22px; text-align: left; border-radius: 22px; background: #fff; box-shadow: 0 8px 24px rgb(0 0 0 / 8%); }
.mt { display: flex; align-items: center; justify-content: space-between; font-size: 12px; line-height: 22px; font-weight: 550; color: #6b6f66; }
.tg { padding: 0 10px; border-radius: 999px; background: var(--acc2); color: var(--acc); font-size: 12px; line-height: 22px; font-weight: 700; }
.art h3 { margin-top: 10px; font-size: 21px; line-height: 26px; font-weight: 800; letter-spacing: -0.02em; color: #15171a; white-space: nowrap; }
.art p { margin-top: 6px; font-size: 16px; line-height: 24px; font-weight: 450; color: #3d4148; }
.ft { display: flex; align-items: center; gap: 8px; margin-top: 14px; font-size: 13px; line-height: 18px; font-weight: 600; color: #3d4148; }
.ft b { margin-left: auto; font-weight: 700; color: var(--acc); }
.avt { flex: none; width: 26px; height: 26px; border-radius: 50%; background: var(--acc); color: #fff; font-size: 10px; line-height: 26px; font-weight: 750; font-style: normal; text-align: center; }
.fx .art p { text-wrap: pretty; }
""",
    "html": ART(ARTS[0]),
    "focus": {"at": (163, 168), "land": (540, 810), "scale": 0.95},
    "wall": [ART(a) for a in ARTS],
    "code": {"sel": "p", "lines": ["text-wrap: [[pretty]];"], "chips": ["no lone word"]},
    "check": {"sel": "p", "prop": "text-wrap"},
    "script": [
        "Your paragraph ends with one word. {fix}One line of CSS fixes it.",
        "The last line {p}has 1 word. {s}The rest is empty.",
        "Set text-wrap {v1}to pretty. {/v1}The browser moves one more word down.",
        "{now}Now the last line {ok}has 2 words.",
        "It works on every card.",
        "It's {hl}one line of {save}CSS. Save it.",
        "Comment repo, and I'll send you the demo.",
    ],
    "music": "assets/music/breezy-afro-house-groove-at-118-bpm-mari.mp3",
    "note": "Works in Chrome and Edge 117+ and Safari 26; Firefox ignores the line and wraps as before. Use it on paragraphs and short text: it only changes the last few lines, so it costs almost nothing.",
    "caption": """Your paragraph ends with one word on its own line. 1 line of CSS fixes it. Do your paragraphs do this?

With normal wrapping the last line of this paragraph has 1 word. text-wrap: pretty lets the browser move a word down, so the last line has 2 words. It works in Chrome and Edge 117+ and Safari 26. Firefox ignores it and wraps as before.

Comment REPO and I'll send you the demo.

#css #webdesign #frontend #uidesign #typography""",
}
