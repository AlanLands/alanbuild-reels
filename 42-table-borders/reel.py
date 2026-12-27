# Post 42: border-collapse on a table (mode "swap" + "reflow"). Measured in Chrome with the kit font: the card is 250 x 198 in both states,
# before = every cell has its own 1px border with the browser's default 2px border-spacing, after = neighbours share one 1px border.
# Text is centred, so it stays in the same place (within 0.4px) when the borders collapse: only the lines change.
# reflow: a divider resting at x 540 runs through the middle column's text (Price, $0, $12, $29) and the handle covers it, so it rests beside the card.
TABLES = [(("Plan", "Price", "Seats"), (("Free", "$0", "1"), ("Team", "$12", "10"), ("Pro", "$29", "50")), ""),
          (("Name", "Role", "Days"), (("Mia", "Design", "12"), ("Leo", "Code", "8"), ("Nora", "Sales", "5")), "--hb:#fdecc8;--hc:#7a4a00"),
          (("Item", "Qty", "Total"), (("Lamp", "2", "$118"), ("Chair", "1", "$140"), ("Vase", "3", "$66")), "--hb:#dbe7ff;--hc:#1e3a8a"),
          (("Day", "Open", "Close"), (("Mon", "9:00", "17:00"), ("Sat", "10:00", "14:00"), ("Sun", "11:00", "13:00")), "--hb:#ffe0e6;--hc:#9f1239"),
          (("Size", "Chest", "Waist"), (("S", "88", "74"), ("M", "96", "82"), ("L", "104", "90")), "--hb:#e4e4ea;--hc:#27272a"),
          (("Team", "Won", "Lost"), (("Red", "7", "2"), ("Blue", "5", "4"), ("Gold", "3", "6")), ""),
          (("Task", "Owner", "Due"), (("Logo", "Ivy", "Mon"), ("Copy", "Sam", "Wed"), ("Tests", "Ben", "Fri")), "--hb:#fdecc8;--hc:#7a4a00"),
          (("City", "High", "Low"), (("Oslo", "4°", "-2°"), ("Rome", "15°", "7°"), ("Cairo", "24°", "13°")), "--hb:#dbe7ff;--hc:#1e3a8a"),
          (("Month", "Sales", "Goal"), (("Jan", "$4k", "$5k"), ("Feb", "$6k", "$5k"), ("Mar", "$7k", "$6k")), "--hb:#ffe0e6;--hc:#9f1239")]
TABLE = lambda t: (f'<div class="card"><table class="tbl"{f" style=\"{t[2]}\"" if t[2] else ""}><tr>' + "".join(f"<th>{c}</th>" for c in t[0]) + "</tr>"
                   + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in t[1]) + "</table></div>")
R = {
    "n": 42, "slug": "table-borders",
    "title": "Your table has|!double borders.!",
    "labels": ["!separate!", "+collapse+"],
    "problem": ["!2 borders!", "With a 2px gap."],
    "fix": ["Set +collapse+."],
    "result": "+One+ border|between cells.",
    "wall_title": "Works on|+every table.+",
    "swap": {"name": "border-collapse", "from": "separate", "to": "collapse"},
    "w": 250, "h": 198, "zoom": 3, "reflow": True,   # 250 x 3 = 750: leaves a gap between the card and the resting divider
    "css": """
.card { width: 250px; padding: 12px; border-radius: 16px; background: #fff; box-shadow: 0 8px 24px rgb(0 0 0 / 8%); }
.tbl { width: 100%; height: 174px; table-layout: fixed; font-size: 15px; line-height: 20px; text-align: center; }
.tbl th, .tbl td { border: 1px solid var(--hc, #1f4d12); padding: 0 8px; vertical-align: middle; white-space: nowrap; }
.tbl th { background: var(--hb, #a6ef6f); color: var(--hc, #1f4d12); font-weight: 750; }
.tbl td { font-weight: 550; }
.fx .tbl { border-collapse: collapse; }
""",
    "html": TABLE(TABLES[0]),
    # the crossing of the first two columns under the header row; scale 2.1 keeps "Plan / Price" and "Free / $0" inside the IG text box and above the mask
    "focus": {"at": (88, 56), "land": (540, 632), "scale": 2.1},
    "wall": [TABLE(t) for t in TABLES],
    "code": {"sel": "table", "lines": ["border-collapse: [[collapse]];"], "chips": ["single lines"]},
    "check": {"sel": ".tbl", "prop": "border-collapse"},
    "script": [
        "Your table has double borders. {fix}One line of CSS fixes it.",
        "Every cell draws {p}its own border. {s}See the 2 pixel gap?",
        "Set border-collapse {v1}to collapse. {/v1}Cells that touch now share one border.",
        "{now}Now there is {ok}one border between cells.",
        "It works on every table.",
        "It's {hl}one line of {save}CSS. Save it.",
        "Comment repo, and I'll send you the demo.",
    ],
    "music": "assets/music/sunny-jazz-funk-groove-at-106-bpm-clean.mp3",
    "note": "Works in every browser. With collapse, border-spacing is ignored and border-radius on the table no longer rounds its border; if you need rounded corners, keep separate and set border-spacing: 0.",
    "caption": """Your table has double borders. 1 line of CSS fixes it. Do your tables still show 2 lines between cells?

By default every cell draws its own 1px border and the browser leaves 2px between cells, so you see two lines. border-collapse: collapse makes cells that touch share one border. It works in every browser. One limit: with collapse, border-radius on the table no longer rounds its border.

Comment REPO and I'll send you the demo.

#css #webdesign #frontend #uidesign #htmltable""",
}
