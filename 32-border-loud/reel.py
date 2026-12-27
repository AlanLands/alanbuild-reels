# Post 32: row borders at 100% black -> 10% black (mode "vars", one number).
IC = {"bell": "M6 16v-5a6 6 0 0 1 12 0v5l1.5 2h-15zM10 21h4", "moon": "M20 14A8 8 0 1 1 10 4a6.5 6.5 0 0 0 10 10z", "lock": "M6 11h12v9H6zM9 11V8a3 3 0 0 1 6 0v3",
      "mail": "M4 6h16v12H4zM4 7l8 6 8-6", "user": "M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM5 20a7 7 0 0 1 14 0",
      "eye": "M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12zM12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6z",
      "pin": "M12 21s-7-6-7-11a7 7 0 0 1 14 0c0 5-7 11-7 11zM12 12.5a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5z",
      "clock": "M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM12 7v5l3 2", "card": "M3 6h18v12H3zM3 10h18", "down": "M12 4v11M7 11l5 5 5-5M5 20h14",
      "shield": "M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z", "sound": "M4 9v6h4l5 4V5L8 9zM16.5 9a4 4 0 0 1 0 6",
      "globe": "M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18",
      "sun": "M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.5 1.5M17.5 17.5L19 19M5 19l1.5-1.5M17.5 6.5L19 5",
      "text": "M5 6h14M12 6v13M9 19h6", "chat": "M4 5h16v11H9l-5 4z", "wifi": "M3 9a13 13 0 0 1 18 0M6.5 12.5a8 8 0 0 1 11 0M10 16a3 3 0 0 1 4 0"}
# (title, icon tile background, icon colour, 3 rows of (icon, label, sub, switch on))
SETS = [("Settings", "", "", [("bell", "Notifications", "Email and push", 1), ("moon", "Dark mode", "Follows your system", 0), ("lock", "Two-step login", "Code by text message", 1)]),
        ("Privacy", "#dbe7ff", "#1e3a8a", [("eye", "Private profile", "Only followers see you", 1), ("pin", "Location", "Share with friends", 0), ("chat", "Read receipts", "Show when you read", 1)]),
        ("Sound", "#fdecc8", "#7a4a00", [("sound", "Sound effects", "Taps and alerts", 1), ("bell", "Reminders", "Every morning at 9", 1), ("moon", "Quiet hours", "From 10 at night", 0)]),
        ("Account", "#ffe0e6", "#9f1239", [("user", "Public name", "Shown on your posts", 1), ("mail", "Weekly email", "Sent every Monday", 0), ("shield", "Login alerts", "New device sign-ins", 1)]),
        ("Display", "#e4e4ea", "#27272a", [("sun", "Auto brightness", "Adapts to the room", 0), ("text", "Large text", "Easier to read", 1), ("globe", "24-hour time", "13:00, not 1 pm", 1)]),
        ("Billing", "#d5f2ee", "#0f766e", [("card", "Auto renew", "Renews each month", 1), ("mail", "Email receipts", "After every payment", 1), ("down", "Save invoices", "Keep PDF copies", 0)]),
        ("Updates", "#ebe1ff", "#5b21b6", [("down", "Auto update", "Installs at night", 1), ("wifi", "Wi-Fi only", "Saves mobile data", 0), ("clock", "Beta versions", "Try new features early", 0)]),
        ("Sharing", "", "", [("globe", "Public link", "Anyone can view", 0), ("chat", "Comments", "Let viewers reply", 1), ("down", "Downloads", "Allow file copies", 1)])]
def ROW(r, tint):
    off = "" if r[3] else " no"
    return (f'<div class="setting"><i class="ic"{tint}><svg viewBox="0 0 24 24"><path d="{IC[r[0]]}"/></svg></i>'
            f'<div class="tx"><b>{r[1]}</b><span>{r[2]}</span></div><i class="tg{off}"></i></div>')
def CARD(c):
    tint = f' style="background:{c[1]};color:{c[2]}"' if c[1] else ""
    return f'<div class="panel"><h4>{c[0]}</h4>' + "".join(ROW(r, tint) for r in c[3]) + '</div>'
R = {
    "n": 32, "slug": "border-loud",
    "title": "Your borders|are !too loud.!",
    "labels": ["!100%! black", "+10%+ black"],
    "problem": ["!100%! black", "Louder than the text."],
    "fix": ["+Less+ black."],
    "result": "+Quiet+ lines.|Clear text.",
    "wall_title": "Works on|+every border.+",
    "vars": [{"id": "a", "name": "Black", "from": 100, "to": 10, "unit": "%", "step": 10}],
    "w": 340, "h": 278, "zoom": 2,   # 2 (not the automatic 2.15) keeps a clear gap between the card and the chips during the push-in
    "css": """
.panel { width: 340px; padding: 18px; border-radius: 22px; background: #fff; box-shadow: 0 8px 24px rgb(0 0 0 / 8%); }
.panel h4 { margin: 0 2px 12px; font-size: 18px; line-height: 24px; font-weight: 800; letter-spacing: -0.02em; }
.setting { display: flex; align-items: center; gap: 12px; padding: 12px 14px; border-radius: 14px; border: 1px solid rgb(0 0 0 / calc(var(--a) * 1%)); }
.setting + .setting { margin-top: 10px; }
.ic { flex: none; display: grid; place-items: center; width: 36px; height: 36px; border-radius: 10px; background: #e3f6d2; color: #1f4d12; }
.ic svg { display: block; width: 20px; height: 20px; fill: none; stroke: currentColor; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }
.tx { flex: 1; min-width: 0; }
.tx b { display: block; font-size: 15px; line-height: 20px; font-weight: 700; letter-spacing: -0.01em; white-space: nowrap; }
.tx span { display: block; font-size: 12px; line-height: 16px; font-weight: 500; color: #6b6f66; white-space: nowrap; }
.tg { flex: none; position: relative; width: 42px; height: 24px; border-radius: 12px; background: #1f4d12; }
.tg::after { content: ""; position: absolute; top: 3px; left: 21px; width: 18px; height: 18px; border-radius: 50%; background: #fff; }
.tg.no { background: #d6d9d0; }
.tg.no::after { left: 3px; }
""",
    "html": CARD(SETS[0]),
    # the bottom-left corner of row 1 lands at (167, 803): the card title and the whole first row sit inside the IG text box, row 2's text is under the mask
    "focus": {"at": (18, 116), "land": (167, 803), "scale": 1.85},
    "wall": [CARD(c) for c in SETS],
    "code": {"sel": ".setting", "lines": ["border: 1px solid [[rgb(0 0 0 / 10%)]];"], "chips": ["10% black"]},
    "check": {"sel": ".setting", "prop": "border-top-color"},
    "script": [
        "Your borders are too loud. {fix}One line of CSS fixes it.",
        "These borders are {p}100% black. {s}Louder than the text.",
        "Take the black {v1}down to {/v1}10%. The lines are still there, just quiet.",
        "{now}Now you see {ok}the text first.",
        "It works on every border.",
        "It's {hl}one line of {save}CSS. Save it.",
        "Comment repo, and I'll send you the demo.",
    ],
    "music": "assets/music/sunny-funk-pop-groove-at-118-bpm-muted-g.mp3",
    "note": "10% black is for borders that only group things on a white or light page. A border people need to find a control, like a text input, needs 3:1 contrast, and on a dark page use white at 10-15% instead.",
    "caption": """Your borders are too loud. 1 line of CSS fixes it. What colour are the borders in your own app?

A 1px border at 100% black is louder than the text inside it. Take the black down to 10% with rgb(0 0 0 / 10%). The lines still separate the rows and you see the text first. This is for light pages. On a dark page use white at 10-15% instead.

Comment REPO and I'll send you the demo.

#css #webdesign #frontend #uidesign #uitips""",
}
