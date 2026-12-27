# Post 44: text-underline-offset 0 -> 4px on a thick link underline. Mode "vars" (one number).
# At 0 the 3px line sits on the baseline: it touches every letter and is chopped into bits around g, y and p (skip-ink).
LINKS = [("Docs", "Read the", "typography guide", "before you ship.", "#2f55d4"),
         ("Pricing", "See our", "pricing page", "for every plan.", "#1d4ed8"),
         ("Tools", "Open the", "spacing playground", "and try it.", "#0f766e"),
         ("Events", "Join the", "design group", "on Friday.", "#be185d"),
         ("Recipe", "Get the", "shopping list", "for this soup.", "#b45309"),
         ("Testing", "Check the", "happy path", "before you deploy.", "#7c3aed"),
         ("Billing", "Pick a", "yearly plan", "and pay less.", "#15803d"),
         ("Help", "Ask in the", "support group", "any day.", "#c2410c")]
LK = lambda l: (f'<div class="lk"><span class="tg">{l[0]}</span>'
                f'<p>{l[1]} <a{f" style=\"color:{l[4]}\"" if l[4] else ""}>{l[2]}</a> {l[3]}</p></div>')
R = {
    "n": 44, "slug": "underline-offset",
    "title": "Your underline|!cuts the letters.!",
    "labels": ["!0px! offset", "+4px+ offset"],
    "problem": ["!0px! offset", "Line hits g, y, p."],
    "fix": ["+4px+ down."],
    "result": "+Clean+ line.|Easy to read.",
    "wall_title": "Works on|+every link.+",
    "vars": [{"id": "uo", "name": "Offset", "from": 0, "to": 4, "unit": "px"}],
    "w": 340, "h": 152,   # measured in Chrome with the kit font: 152 px at 0 and at 4px
    "css": """
.lk { width: 340px; padding: 20px 26px 24px; border-radius: 22px; background: #fff; box-shadow: 0 8px 24px rgb(0 0 0 / 8%); }
.tg { display: block; width: fit-content; padding: 0 10px; border-radius: 999px; background: var(--acc2); color: var(--acc); font-size: 12px; line-height: 22px; font-weight: 700; }
.lk p { margin-top: 10px; font-size: 28px; line-height: 38px; font-weight: 650; letter-spacing: -0.02em; color: #22251f; }
.lk a { color: var(--acc); text-decoration: underline; text-decoration-thickness: 3px; text-underline-offset: calc(var(--uo) * 1px); }
""",
    "html": LK(LINKS[0]),
    "focus": {"at": (158, 82), "land": (540, 640), "scale": 1.18},   # 1.18: both text lines stay inside x 135-945 and above the mask
    "wall": [LK(l) for l in LINKS],
    "code": {"sel": "a", "lines": ["text-underline-offset: [[4px]];"], "chips": ["4px down", "clear of text"]},
    "check": {"sel": "a", "prop": "text-underline-offset"},
    "script": [
        "Your underline cuts the letters. {fix}One line of CSS fixes it.",
        "The offset is {p}0 pixels. {s}The line hits g, y and p.",
        "Move the underline {v1}down to {/v1}4 pixels. It moves clear of the letters.",
        "{now}Now the link is {ok}easy to read.",
        "It works on every link.",
        "It's {hl}one line of {save}CSS. Save it.",
        "Comment repo, and I'll send you the demo.",
    ],
    "music": "assets/music/sunny-electro-pop-groove-at-122-bpm-boun.mp3",
    "note": "The thicker the underline, the more offset it needs: about 4px for a 3px line at this size; you can also use em (0.15em) so it scales with the font. Works in Chrome and Edge 87+, Firefox 70+ and Safari 12.1+.",
    "caption": """Your underline cuts the letters. 1 line of CSS fixes it. How far below the text do your links sit?

With text-underline-offset at 0, a 3px underline sits right on the baseline. It touches every letter and breaks around g, y and p. Set text-underline-offset: 4px and the line moves below the letters. Works in Chrome, Edge, Firefox and Safari.

Comment REPO and I'll send you the demo.

#css #webdesign #frontend #uidesign #typography""",
}
