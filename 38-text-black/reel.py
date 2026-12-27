# Post 38: text in pure black (hsl lightness 0%) on a white card; 15% lightness is softer. Mode "vars" (one number), no reflow (only the colour changes).
# Every note was measured in Chrome with the kit font: heading 2 lines, paragraph 3 lines, card 245 px high.
NOTES = [("To do", "Sat", "Things to pack for the weekend trip", "Tent, two sleeping bags and the small stove. Check the gas and fill the water bottles on Friday night.", ""),
         ("Recipe", "Sun", "Bake the bread without kneading", "Mix flour, water, salt and a pinch of yeast. Leave the bowl out overnight and bake it in a hot pot.", "#fdecc8;color:#7a4a00"),
         ("Idea", "Mon", "Build a shelf above the oak desk", "One oak board, two black brackets and four screws. Hang it at eye level so the books stay in reach.", "#dbe7ff;color:#1e3a8a"),
         ("Garden", "Tue", "Water the tomato plants at seven", "Every morning before the sun is on the balcony. Pick off the side shoots and tie up the stems.", ""),
         ("Work", "Wed", "Call the printer on Monday morning", "Ask for 200 cards on thick paper with a matte finish. We need them at the office before the fair.", "#e4e4ea;color:#27272a"),
         ("Books", "Thu", "Read ten pages every single day", "Keep the book next to the coffee machine. Ten pages each morning adds up to one book a month.", "#ffe0e6;color:#9f1239"),
         ("Home", "Fri", "Fix the loose kitchen drawer rail", "The left rail is loose again. Buy four short screws and a tube of wood glue on the way home.", "#fdecc8;color:#7a4a00"),
         ("Trip", "Sat", "Book the train tickets for June", "Two seats by the window, leaving at 8 in the morning. Book them this week while the price is low.", "#dbe7ff;color:#1e3a8a"),
         ("Money", "Sun", "Cancel the old gym plan in March", "The contract ends in March. Send the letter this month or it runs for one more year.", "")]
NOTE = lambda p: (f'<div class="note"><div class="top"><span class="tg"{f" style=\"background:{p[4]}\"" if p[4] else ""}>{p[0]}</span><span class="dt">{p[1]}</span></div>'
                  f'<h3>{p[2]}</h3><p>{p[3]}</p></div>')
R = {
    "n": 38, "slug": "text-black",
    "title": "Your text is|!too black.!",
    "labels": ["!0%! lightness", "+15%+ lightness"],
    "problem": ["!0%! lightness", "Harsh on white."],
    "fix": ["+Less+ black."],
    "result": "+Softer+|on the eyes.",
    "wall_title": "Works on|+every note.+",
    "vars": [{"id": "lt", "name": "Lightness", "from": 0, "to": 15, "unit": "%", "step": 5}],
    "w": 340, "h": 245,
    "css": """
.note { width: 340px; padding: 22px 24px 24px; border-radius: 22px; background: #fff; box-shadow: 0 8px 24px rgb(0 0 0 / 8%); color: hsl(0 0% calc(var(--lt) * 1%)); }
.top { display: flex; align-items: center; gap: 10px; }
.tg { padding: 0 10px; border-radius: 999px; background: #a6ef6f; color: #1f4d12; font-size: 12px; line-height: 22px; font-weight: 700; }
.dt { font-size: 13px; line-height: 22px; font-weight: 550; color: #8a8e85; }
.note h3 { margin-top: 12px; font-size: 36px; line-height: 40px; font-weight: 800; letter-spacing: -0.03em; }
.note p { margin-top: 10px; font-size: 17px; line-height: 25px; font-weight: 500; color: inherit; text-align: left; }
""",
    "html": NOTE(NOTES[0]),
    # scale 1.2: the tag and the 2-line heading fill the IG text box (x 135-945); the heading ends at y 826, so the paragraph is behind the mask
    "focus": {"at": (170, 96), "land": (540, 726), "scale": 1.2},
    "wall": [NOTE(p) for p in NOTES],
    "code": {"sel": ".note", "lines": ["color: hsl(0 0% [[15%]]);"], "chips": ["dark grey", "not black"]},
    "check": {"sel": ".note", "prop": "color"},
    "script": [
        "Your text is too black. {fix}One line of CSS fixes it.",
        "The lightness is {p}0%. {s}Pure black looks harsh on white.",
        "Take the lightness {v1}up to {/v1}15%. The black turns into dark grey.",
        "{now}Now the text is {ok}softer on the eyes.",
        "It works on every note.",
        "It's {hl}one line of {save}CSS. Save it.",
        "Comment repo, and I'll send you the demo.",
    ],
    "music": "assets/music/sunny-deep-house-groove-at-126-bpm-warm.mp3",
    "note": "Black on white has a contrast of 21:1. hsl(0 0% 15%) on white is about 15:1, still far above the 7:1 that WCAG AAA asks for. Do not go much lighter for body text.",
    "caption": """Your text is too black. 1 line of CSS fixes it. Is the text on your site pure black?

Pure black text on a white card has a contrast of 21:1, and that looks harsh. color: hsl(0 0% 15%) turns it into a dark grey with a contrast of about 15:1, still well above the 7:1 that WCAG AAA asks for.

Comment REPO and I'll send you the demo.

#css #webdesign #frontend #uidesign #typography""",
}
