# Post 29: text-wrap: balance on a headline (mode "swap" + "reflow").
# Every headline below was measured in Chrome with the kit font: 3 lines, 1 word on the last line with wrap, 3 even lines with balance.
POSTS = [("CSS", "Five CSS fixes every landing page needs today", "MT", "Mia Torres", 4, "", ""),
         ("Spacing", "Why white space makes a page feel premium", "LB", "Leo Brandt", 3, "#fdecc8;color:#7a4a00", "#c2410c"),
         ("Buttons", "Your buttons need more padding than you think", "NK", "Nora Kim", 2, "#dbe7ff;color:#1e3a8a", "#1d4ed8"),
         ("Color", "Bad contrast makes people leave your site fast", "SO", "Sam Okafor", 5, "#ffe0e6;color:#9f1239", "#be185d"),
         ("Type", "Four quick ways to make text easier to read", "IC", "Ivy Chen", 3, "", "#0f766e"),
         ("Dark mode", "Dark mode needs more than a black page", "TR", "Tom Reyes", 6, "#e4e4ea;color:#27272a", "#334155"),
         ("Layout", "Nine layout mistakes that make a page look cheap", "AN", "Ana Novak", 7, "#fdecc8;color:#7a4a00", "#b45309"),
         ("Shadows", "Good shadows start with less black, not more", "BH", "Ben Hale", 2, "#dbe7ff;color:#1e3a8a", "#7c3aed"),
         ("Copy", "Write button labels people understand at once", "ZP", "Zoe Park", 4, "", "#4d7c0f")]
POST = lambda p: (f'<div class="post"><span class="tag"{f" style=\"background:{p[5]}\"" if p[5] else ""}>{p[0]}</span><h3>{p[1]}</h3>'
                  f'<div class="by"><i class="av"{f" style=\"background:{p[6]}\"" if p[6] else ""}>{p[2]}</i><span>{p[3]} · {p[4]} min read</span></div></div>')
R = {
    "n": 29, "slug": "headline-balance",
    "title": "Your headline has|!one lonely word.!",
    "labels": ["!wrap!", "+balance+"],
    "problem": ["!1 word! alone", "Looks like a mistake."],
    "fix": ["Set +balance+."],
    "result": "+Even+ lines.|No lonely word.",
    "wall_title": "Works on|+every headline.+",
    "swap": {"name": "text-wrap", "from": "wrap", "to": "balance"},
    "w": 330, "h": 214, "zoom": 2.25, "reflow": True,   # 2.25 (not the automatic 2.35) leaves a gap between the card and the resting divider
    "css": """
.post { width: 330px; padding: 20px 24px; border-radius: 22px; background: #fff; box-shadow: 0 8px 24px rgb(0 0 0 / 8%); text-align: center; }
.tag { display: block; width: fit-content; margin: 0 auto; padding: 0 10px; border-radius: 999px; background: #a6ef6f; color: #1f4d12; font-size: 12px; line-height: 22px; font-weight: 700; }
.post h3 { margin-top: 12px; font-size: 28px; line-height: 32px; font-weight: 800; letter-spacing: -0.03em; }
.by { display: flex; align-items: center; justify-content: center; gap: 8px; margin-top: 18px; font-size: 13px; line-height: 18px; font-weight: 550; color: #6b6f66; }
.av { flex: none; width: 26px; height: 26px; border-radius: 50%; background: #1f4d12; color: #fff; font-size: 10px; line-height: 26px; font-weight: 750; font-style: normal; }
.fx .post h3 { text-wrap: balance; }
""",
    "html": POST(POSTS[0]),
    # scale 1.39 (under the usual 1.6): the tag and the whole 3-line headline have to stay inside the IG text box (x 135-945, y from 420) and above the mask (y 826)
    "focus": {"at": (165, 134), "land": (540, 777), "scale": 1.39},
    "wall": [POST(p) for p in POSTS],
    "code": {"sel": "h1, h2, h3", "lines": ["text-wrap: [[balance]];"], "chips": ["even lines"]},
    "check": {"sel": "h3", "prop": "text-wrap"},
    "script": [
        "Your headline has one lonely word. {fix}One line of CSS fixes it.",
        "The last line {p}has 1 word. {s}It looks like a mistake.",
        "Set text-wrap {v1}to balance. {/v1}The browser makes the lines about the same length.",
        "{now}Now the last line {ok}has 3 words.",
        "It works on every headline.",
        "It's {hl}one line of {save}CSS. Save it.",
        "Comment repo, and I'll send you the demo.",
    ],
    "music": "assets/music/sunny-tropical-house-groove-at-112-bpm-m.mp3",
    "note": "Works in Chrome and Edge 114+, Firefox 121+ and Safari 17.5+; older browsers ignore the line and wrap as before. Chrome balances at most 6 lines (Firefox 10), so use it on headlines, not on paragraphs.",
    "caption": """Your headline has one lonely word on the last line. 1 line of CSS fixes it. Do your headlines do this?

With normal wrapping the last line of this headline has 1 word. text-wrap: balance tells the browser to make the lines about the same length, so the last line has 3 words. It works in Chrome and Edge 114+, Firefox 121+ and Safari 17.5+. Older browsers ignore it and wrap as before.

Comment REPO and I'll send you the demo.

#css #webdesign #frontend #uidesign #typography""",
}
