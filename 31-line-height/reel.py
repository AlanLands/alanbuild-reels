# Post 31: body text with line-height 1.2 is hard to read; 1.6 fixes it. Mode "vars" (one number) + reflow (the paragraph gets taller).
ART = [("#1f4d12", "#a6ef6f", "#7cc552", "Why white space matters", "White space is not empty space. It tells the reader where one idea ends and the next one begins. Give your text room and people will read to the last line."),
       ("#1c4f80", "#9fd0f7", "#d5eafc", "A weekend in the hills", "We left the city on Friday night and woke up above the clouds. Two days of long walks, wood fires and no signal. Here is the route, with every stop we made."),
       ("#f2a25c", "#ffe1c7", "#8a4a12", "Bread without kneading", "Mix flour, water, salt and a pinch of yeast. Leave the bowl on the counter overnight. In the morning you fold the dough twice and bake it in a hot pot with the lid on."),
       ("#4b3391", "#b9a6f5", "#e6defc", "Fewer meetings, more focus", "Our team cut the weekly meetings from six to two. Updates now go in one shared note that everyone reads on Monday. Nobody asked for the old meetings back."),
       ("#d9f2d0", "#1f4d12", "#7cc552", "Tomatoes on a balcony", "You need one large pot, six hours of sun and a stick to tie the plant to. Water it every morning, pick off the side shoots, and wait for the first red tomato."),
       ("#f3d250", "#fbeeb0", "#6b5200", "A budget you will keep", "Write down what comes in and what goes out for one month. Then pick one thing to cut, not ten. A small change that you keep is worth more than a big plan."),
       ("#8a2346", "#f7a8c0", "#fcd9e3", "Read one book a month", "Keep the book where you can see it. Read ten pages with your morning coffee and ten before you sleep. That adds up to one book a month without extra time."),
       ("#2c2f29", "#a6ef6f", "#5b5f56", "Name things clearly", "A good name tells you what a thing does before you read the code. Spend the extra minute on it. The next person to open the file will thank you for it.")]
# the cover is drawn in CSS (no readable text above the title: in the close-up everything above the title is outside the IG text box)
CARD = lambda a: (f'<div class="art"><div class="cv" style="--c1:{a[0]};--c2:{a[1]};--c3:{a[2]}"></div>'
                  f'<div class="bd"><h3>{a[3]}</h3><p>{a[4]}</p></div></div>')
R = {
    "n": 31, "slug": "line-height",
    "title": "Your text is|!hard to read.!",
    "labels": ["!1.2! spacing", "+1.6+ spacing"],
    "problem": ["!1.2! spacing", "Lines are too close."],
    "fix": ["+More+ space."],
    "result": "Now it's|+easy to read.+",
    "wall_title": "Works on|+every paragraph.+",
    "vars": [{"id": "lh", "name": "Spacing", "from": 1.2, "to": 1.6, "unit": "", "step": 0.1}],
    "reflow": True,
    "w": 340, "h": 274,   # measured in Chrome: 242 px at line-height 1.2, 274 px at 1.6
    "css": """
.art { width: 340px; border-radius: 22px; background: #fff; box-shadow: 0 8px 24px rgb(0 0 0 / 8%); }
.cv { position: relative; height: 72px; border-radius: 22px 22px 0 0; overflow: hidden; background: var(--c1); }
.cv::before, .cv::after { content: ""; position: absolute; border-radius: 50%; }
.cv::before { left: 6px; top: 28px; width: 116px; height: 116px; background: var(--c2); }
.cv::after { left: 216px; top: -42px; width: 92px; height: 92px; background: var(--c3); }
.bd { padding: 16px 24px 24px; }
.art h3 { font-size: 21px; line-height: 26px; font-weight: 800; letter-spacing: -0.025em; white-space: nowrap; }
.art p { margin-top: 8px; font-size: 16px; line-height: var(--lh); font-weight: 450; color: #3b3f37; text-align: left; }
""",
    "html": CARD(ART[0]),
    "focus": {"at": (170, 218), "land": (540, 754), "scale": 1.18},   # 1.18: the whole paragraph is the detail; bigger would push its lines out of the IG text box
    "wall": [CARD(a) for a in ART],
    "code": {"sel": "p", "lines": ["line-height: [[1.6]];"], "chips": ["no unit", "body text"]},
    "check": {"sel": "p", "prop": "line-height", "box": True},
    "script": [
        "Your text is hard to read. {fix}One line of CSS fixes it.",
        "The line height is {p}1.2. {s}The lines are too close.",
        "Take the line height {v1}up to {/v1}1.6. Each line gets more space.",
        "{now}Now the paragraph is {ok}easy to read.",
        "It works on every paragraph.",
        "It's {hl}one line of {save}CSS. Save it.",
        "Comment repo, and I'll send you the demo.",
    ],
    "music": "assets/music/sunny-city-pop-groove-at-110-bpm-clean-g.mp3",
    "note": "1.5 to 1.6 is right for body text. Headlines need less, about 1.1 to 1.2. Write it without a unit, so it scales with the font size.",
    "caption": """Your text is hard to read. 1 line of CSS fixes it. What line height does your body text use?

The browser default line height is about 1.2, so the lines of a paragraph sit too close. Set line-height: 1.6 on your paragraphs and each line gets more space. Headlines need less, about 1.1 to 1.2.

Comment REPO and I'll send you the demo.

#css #webdesign #frontend #uidesign #typography""",
}
