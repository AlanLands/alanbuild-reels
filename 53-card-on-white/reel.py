# Post 53: white cards on a white page. Only the page lightness changes (100% -> 96%), the cards stay #fff.
PAGES = [
    ("Overview", "This week", "JR", [("Visits", "12.4k", 72), ("Sales", "318", 54), ("Refunds", "6", 18)], "", ""),
    ("Orders", "Today", "MK", [("New", "42", 64), ("Packed", "37", 58), ("Late", "3", 12)], "#1d4ed8", "#dbe7ff"),
    ("Team", "March", "AS", [("Tasks", "86", 80), ("Done", "61", 66), ("Open", "25", 34)], "#be185d", "#ffe0e6"),
    ("Traffic", "Last 7 days", "TB", [("Users", "8.1k", 70), ("Pages", "23k", 84), ("Bounce", "41%", 41)], "#0f766e", "#cdf3ea"),
    ("Billing", "This month", "LN", [("Paid", "$9.2k", 76), ("Due", "$1.4k", 30), ("Failed", "2", 10)], "#7c3aed", "#ece4ff"),
    ("Support", "Today", "OP", [("Tickets", "57", 62), ("Solved", "49", 74), ("Waiting", "8", 22)], "#c2410c", "#fde3cf"),
    ("Store", "This week", "DV", [("Views", "3.6k", 68), ("Carts", "214", 46), ("Buys", "97", 38)], "#4d7c0f", "#e3f5c8"),
    ("Courses", "Spring", "EH", [("Students", "1.2k", 82), ("Lessons", "48", 52), ("Quizzes", "15", 28)], "#b45309", "#fdecc8"),
    ("Projects", "Q2", "RC", [("Active", "14", 60), ("Shipped", "9", 44), ("Blocked", "2", 14)], "#334155", "#e4e7ec"),
]


def PAGE(p):
    t, sub, ini, stats, acc, acc2 = p
    ic = f' style="background:{acc2};color:{acc}"' if acc else ""
    bar = f"background:{acc};" if acc else ""
    av = f' style="background:{acc}"' if acc else ""
    cards = "".join(f'<div class="cd"><i class="ic"{ic}>{s[0][0]}</i><span>{s[0]}</span><b>{s[1]}</b>'
                    f'<em class="tr"><em class="fl" style="{bar}width:{s[2]}%"></em></em></div>' for s in stats)
    return (f'<div class="mp"><div class="hd"><div><b>{t}</b><span>{sub}</span></div><i class="av"{av}>{ini}</i></div>'
            f'<div class="row">{cards}</div></div>')


R = {
    "n": 53, "slug": "card-on-white",
    "title": "Your white cards|!vanish on the page.!",
    "labels": ["!100%! light", "+96%+ light"],
    "problem": ["!100%! white", "Same as the cards."],
    "fix": ["+Off-white+ page."],
    "result": "+Clear+ card|edges.",
    "wall_title": "Works on|+every page.+",
    "vars": [{"id": "lt", "name": "Lightness", "from": 100, "to": 96, "unit": "%", "step": 1}],
    "w": 360, "h": 214,
    "css": """
.mp { width: 360px; padding: 18px; border-radius: 18px; border: 1px solid rgb(0 0 0 / 10%); background: hsl(60 9% calc(var(--lt) * 1%)); color: #1d1f1a; }
.hd { display: flex; align-items: center; justify-content: space-between; }
.hd b { display: block; font-size: 20px; line-height: 24px; font-weight: 800; letter-spacing: -0.02em; }
.hd span { display: block; font-size: 12px; line-height: 16px; font-weight: 550; color: #6b6f66; }
.av { flex: none; width: 34px; height: 34px; border-radius: 50%; background: var(--acc); color: #fff; font-size: 12px; line-height: 34px; font-weight: 750; font-style: normal; text-align: center; }
.row { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; margin-top: 16px; }
.cd { padding: 12px; border-radius: 14px; background: #fff; }
.ic { display: block; width: 26px; height: 26px; border-radius: 8px; background: var(--acc2); color: var(--acc); font-size: 12px; line-height: 26px; font-weight: 800; font-style: normal; text-align: center; }
.cd span { display: block; margin-top: 10px; font-size: 11px; line-height: 14px; font-weight: 600; color: #6b6f66; white-space: nowrap; }
.cd b { display: block; font-size: 21px; line-height: 26px; font-weight: 800; letter-spacing: -0.02em; white-space: nowrap; }
.tr { display: block; height: 5px; margin-top: 8px; border-radius: 3px; background: #ecebe4; }
.fl { display: block; height: 5px; border-radius: 3px; background: var(--acc); }
""",
    "html": PAGE(PAGES[0]),
    "focus": {"at": (172, 92), "land": (900, 660), "scale": 1.1},
    "wall": [PAGE(p) for p in PAGES],
    "code": {"sel": "body", "lines": ["background: hsl(60 9% [[96%]]);"], "chips": ["4% darker", "not white"]},
    "check": {"sel": ".mp", "prop": "background-color"},
    "script": [
        "Your white cards vanish on the page. {fix}One line of CSS fixes it.",
        "The page is {p}100% white, {s}just like the cards.",
        "Take the page lightness {v1}down to {/v1}96%. The white cards now have clear edges.",
        "{now}Now you can {ok}see every card.",
        "It works on every dashboard.",
        "It's {hl}one line of {save}CSS. Save it.",
        "Comment repo, and I'll send you the demo.",
    ],
    "music": "assets/music/breezy-nu-disco-groove-at-120-bpm-funky.mp3",
    "note": "A 4% off-white page is enough to show white cards without a border or shadow. On a dark page do the opposite: make the cards a bit lighter than the page.",
    "caption": """Your white cards vanish on the page. 1 line of CSS fixes it. Can you see the edges of your own cards?

White cards on a 100% white page have no edge, so the content looks like it floats. Set the page to hsl(60 9% 96%), 4% darker, and every white card stands out.

Comment REPO and I'll send you the demo.

#css #webdesign #frontend #uidesign #cardui""",
}
