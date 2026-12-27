# Post 52: white-space: nowrap on the buttons of a confirm dialog (mode "swap" + "reflow": the long button gets wider after, the short one narrower).
# Two buttons share the row with flex: 1. Before, the long label breaks onto 2 lines and that button is taller. After, nowrap keeps it on 1 line and flex gives it the room.
D = [("Delete this project?", "All 24 files go to the bin.", "Cancel", "Delete project", " rd", ""),
     ("Discard your edits?", "3 changes are not saved.", "Keep", "Discard changes", "", " i2"),
     ("Cancel your plan?", "You keep Pro until May 31.", "Back", "Cancel my plan", " rd", " i3"),
     ("Log out everywhere?", "You sign in again next time.", "Stay", "Log out of all", " dk", ""),
     ("Send the invoice?", "Nora Kim gets it by email.", "Later", "Send invoice", "", " i4"),
     ("Publish this post?", "Everyone can see it after.", "Draft", "Publish post", " bu", " i5"),
     ("Reset your password?", "We send a link to your email.", "Cancel", "Send reset link", "", " i3"),
     ("Remove this member?", "Leo Brandt loses access.", "Keep", "Remove member", " rd", " i2"),
     ("Archive 12 emails?", "Find them in Archive later.", "Undo", "Archive emails", " dk", " i4")]   # 9 variants: the kit picks tile i as (5i + 3) % len, so 10 would show only 2 of them
DLG = lambda d: (f'<div class="dlg"><i class="ic{d[5]}"></i><h3>{d[0]}</h3><p>{d[1]}</p>'
                 f'<div class="acts"><span class="btn no">{d[2]}</span><span class="btn go{d[4]}">{d[3]}</span></div></div>')
R = {
    "n": 52, "slug": "button-wrap",
    "title": "Your button text|!breaks in two.!",
    "labels": ["!2 lines!", "+1 line+"],
    "problem": ["!2 lines!", "The button grows."],
    "fix": ["Set +nowrap+."],
    "result": "+One line.+|Same height.",
    "wall_title": "Works on|+every button.+",
    "swap": {"name": "white-space", "from": "normal", "to": "nowrap"},
    "w": 300, "h": 228, "reflow": True,
    "css": """
.dlg { width: 300px; padding: 22px; border-radius: 22px; background: #fff; box-shadow: 0 8px 24px rgb(0 0 0 / 8%); text-align: center; }
.ic { position: relative; display: block; width: 40px; height: 40px; margin: 0 auto; border-radius: 50%; background: var(--acc2); }
.ic::before { content: ""; position: absolute; left: 18px; top: 9px; width: 4px; height: 14px; border-radius: 2px; background: var(--acc); }
.ic::after { content: ""; position: absolute; left: 18px; top: 26px; width: 4px; height: 4px; border-radius: 2px; background: var(--acc); }
.ic.i2 { background: #ffe0e6; } .ic.i2::before, .ic.i2::after { background: #be185d; }
.ic.i3 { background: #fdecc8; } .ic.i3::before, .ic.i3::after { background: #b45309; }
.ic.i4 { background: #dbe7ff; } .ic.i4::before, .ic.i4::after { background: #1d4ed8; }
.ic.i5 { background: #e4e4ea; } .ic.i5::before, .ic.i5::after { background: #334155; }
.dlg h3 { margin-top: 14px; font-size: 20px; line-height: 26px; font-weight: 800; letter-spacing: -0.03em; white-space: nowrap; }
.dlg p { margin-top: 4px; font-size: 14px; line-height: 20px; font-weight: 500; color: #6b6f66; white-space: nowrap; }
.acts { display: flex; align-items: center; gap: 10px; margin-top: 18px; }
.btn { flex: 1; display: block; padding: 11px 16px; border-radius: 12px; font-size: 15px; line-height: 20px; font-weight: 700; text-align: center; }
.btn.no { background: #f0f1ec; color: #2a2d26; }
.btn.go { background: var(--acc); color: #fff; }
.btn.rd { background: #c8322b; } .btn.dk { background: #14140f; } .btn.bu { background: #1d4ed8; }
.fx .btn { white-space: nowrap; }
""",
    "html": DLG(D[0]),
    "focus": {"at": (150, 196), "land": (540, 815), "scale": 1.1},   # 1.1 + centred text: during the extra push-in the title and both labels stay inside x 135-945 and the tall button above the mask
    "wall": [DLG(d) for d in D],
    "code": {"sel": ".btn", "lines": ["white-space: [[nowrap]];"], "chips": ["one line", "same height"]},
    "check": {"sel": ".go", "prop": "white-space", "box": True},
    "script": [
        "Your button text breaks in two. {fix}One line of CSS fixes it.",
        "The label is on {p}2 lines, {s}so this button is taller.",
        "Set white-space {v1}to nowrap. {/v1}The button gets wider instead of taller.",
        "{now}Now both buttons {ok}have the same height.",
        "It works on every button.",
        "It's {hl}one line of {save}CSS. Save it.",
        "Comment repo, and I'll send you the demo.",
    ],
    "music": "assets/music/breezy-funk-pop-groove-at-116-bpm-muted.mp3",
    "note": "nowrap keeps a short label on one line, so use it on buttons, tags and tabs, not on long text. In a flex row the button then takes the width it needs and its neighbour gets narrower; if the row is too narrow for both, let the buttons stack instead. Works in every browser.",
    "caption": """Your button text breaks in two. 1 line of CSS fixes it. Do any of your buttons have a 2-line label?

Two buttons share a narrow row, so "Delete project" breaks onto 2 lines and that button is taller than "Cancel". white-space: nowrap keeps the label on one line, and the flex row gives that button the width it needs. It works in every browser.

Comment REPO and I'll send you the demo.

#css #webdesign #frontend #uidesign #buttons""",
}
