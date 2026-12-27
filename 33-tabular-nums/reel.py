# Post 33: font-variant-numeric: tabular-nums on right-aligned prices (mode "swap" + "reflow").
# Measured in Chrome with the kit font (SF) at 30px / 700: "$111.11" is 95 px wide and "$208.00" 120 px with normal digits (a 1 is 27% narrower than a 0);
# with tabular-nums every price is 122 px wide. Prices are in cents and every total is summed here, so the numbers are true.
ORDERS = [("Your order", [("Oak chair", 11111), ("Desk lamp", 20800), ("Stone vase", 10111)], ""),
          ("Cart", [("Sneakers", 11110), ("Headphones", 29000), ("Sunglasses", 11011)], "#1d4ed8"),
          ("Invoice", [("Logo design", 50000), ("Hosting", 11111), ("Domain", 11010)], "#b45309"),
          ("Booking", [("Flight", 41111), ("Hotel", 38000), ("Car hire", 10110)], "#be185d"),
          ("Receipt", [("Armchair", 32000), ("Table lamp", 11111), ("Rug", 20800)], "#0f766e"),
          ("Your order", [("Monitor", 31110), ("Keyboard", 10900), ("Webcam", 11111)], "#7c3aed"),
          ("Cart", [("Tent", 19900), ("Sleeping bag", 11111), ("Stove", 10010)], "#334155"),
          ("Invoice", [("Workshop", 60000), ("Travel", 11111), ("Printing", 10110)], "#4d7c0f"),
          ("Booking", [("Tickets", 21110), ("Dinner", 18000), ("Taxi", 11111)], "#c2410c")]
MONEY = lambda c: f"${c // 100}.{c % 100:02d}"
def CARD(o):
    head, items, col = o
    total = sum(c for _, c in items)
    assert all(10000 <= c <= 99999 for c in [total] + [c for _, c in items]), "every price needs 3 digits before the dot"
    st = f' style="color:{col}"' if col else ""
    rows = "".join(f'<div class="rw"><span>{n}</span><b class="price">{MONEY(c)}</b></div>' for n, c in items)
    return f'<div class="os"><div class="oh"{st}>{head}</div>{rows}<div class="rw tl"><span>Total</span><b class="price"{st}>{MONEY(total)}</b></div></div>'
R = {
    "n": 33, "slug": "tabular-nums",
    "title": "Your prices|!don't line up.!",
    "labels": ["!normal!", "+tabular-nums+"],
    "problem": ["!Narrow! 1s", "Dots don't line up."],
    "fix": ["Use +tabular-nums+"],
    "result": "Every digit|+lines up.+",
    "wall_title": "Works on|+every price list.+",
    "swap": {"name": "font-variant-numeric", "from": "normal", "to": "tabular-nums"},
    "w": 330, "h": 262, "zoom": 2.25, "reflow": True,   # reflow: the prices are the one small thing that changes, a resting divider would cut them
    "css": """
.os { width: 330px; padding: 18px 22px 16px; border-radius: 22px; background: #fff; box-shadow: 0 8px 24px rgb(0 0 0 / 8%); }
.oh { margin-bottom: 6px; font-size: 13px; line-height: 20px; font-weight: 750; letter-spacing: 0.06em; text-transform: uppercase; color: #1f4d12; }
.rw { display: flex; align-items: center; justify-content: space-between; height: 46px; }
.rw span { font-size: 16px; line-height: 22px; font-weight: 550; color: #6b6f66; white-space: nowrap; }
.price { font-size: 30px; line-height: 46px; font-weight: 700; letter-spacing: -0.01em; white-space: nowrap; }
.tl { margin-top: 8px; padding-top: 8px; height: 56px; border-top: 2px solid #e6e9e0; }
.tl span { color: #14140f; font-weight: 750; }
.tl .price { color: #1f4d12; }
.fx .price { font-variant-numeric: tabular-nums; }
""",
    "html": CARD(ORDERS[0]),
    # the first two prices, right edge at x 925: at this scale the labels and the header are off screen to the left, row 3 is under the mask
    "focus": {"at": (308, 90), "land": (925, 635), "scale": 2.3},
    "wall": [CARD(o) for o in ORDERS],
    "code": {"sel": ".price", "lines": ["font-variant-numeric: [[tabular-nums]];"], "chips": ["every digit", "same width"]},
    "check": {"sel": ".price", "prop": "font-variant-numeric", "box": True},
    "script": [
        "Your prices don't line up. {fix}One line of CSS fixes it.",
        "The {p}ones are narrower than the zeros. {s}See the dots?",
        # {pull}: the camera goes back on "Every", so the title "Use tabular-nums" stays long enough to read (1.5 s)
        "Set font-variant-numeric {v1}to tabular-nums. {/v1}{pull}Every digit gets the same width.",
        "{now}Now the dots and digits {ok}line up.",
        "It works on every price list.",
        "It's {hl}one line of {save}CSS. Save it.",
        "Comment repo, and I'll send you the demo.",
    ],
    "music": "assets/music/sunny-nu-disco-groove-at-116-bpm-funky-b.mp3",
    "note": "Use it on prices, tables, timers and counters, not in running text; it works in every current browser (Baseline since January 2020). It only changes fonts that have narrow digits by default and also tabular ones, like the Apple system font this demo uses on a Mac or iPhone: Arial, Helvetica and Verdana digits are already equal width and Georgia has no tabular digits, so nothing changes there.",
    "caption": """Your prices don't line up. 1 line of CSS fixes it. Do the decimal points on your site sit under each other?

In the Apple system font a 1 is about 27% narrower than a 0, so right-aligned prices get a ragged left edge and the dots sit in different places. font-variant-numeric: tabular-nums gives every digit the same width. It works in every current browser, but only if the font has tabular digits: Arial and Verdana digits are already equal width and Georgia has none, so nothing changes there.

Comment REPO and I'll send you the demo.

#css #webdesign #frontend #uidesign #typography""",
}
