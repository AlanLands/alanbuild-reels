# Post 60: paragraph max-width 95ch -> 60ch (mode "vars", one number, step 5) + reflow (the text gets narrower and taller).
# Measured in Chrome with the kit font: 1ch = 5.75 px at 9 px, content box 548 px, so 95ch (546 px) really fits.
# Card height: 233 px at 95ch, 278 px at 60ch (one wall card 263). At 60ch each line holds about 80 letters, at 95ch about 125 (1ch = width of the 0, wider than most letters).
ARTS = [("Design", "Why short lines win", "MT", "Mia Torres", 5, "When a line of text runs across the whole page, your eyes have to travel a long way back to find the start of the next one. Many readers land on the wrong line and read it twice, or skip one. Keep body text narrow and the jump back is short, so people read faster, make fewer mistakes and stay on the page until the last paragraph."),
        ("Food", "Bread without kneading", "LB", "Leo Brandt", 4, "Mix flour, water, salt and a pinch of yeast in a large bowl and leave it on the counter overnight. In the morning the dough is full of bubbles. Fold it twice, shape it into a ball and let it rest for an hour. Bake it in a hot pot with the lid on for thirty minutes, then take the lid off and bake it until the crust is dark brown."),
        ("Travel", "A weekend in the hills", "NK", "Nora Kim", 6, "We left the city on Friday night and woke up above the clouds. For two days we walked the old shepherd paths, ate at the one small inn in the valley and sat by the fire with no phone signal at all. Here is the full route with every stop we made, what we packed, what we should have left at home and where to park the car."),
        ("Money", "A budget you will keep", "SO", "Sam Okafor", 3, "Write down everything that comes in and everything that goes out for one month, without changing anything. At the end of the month look at the list and pick one thing to cut, not ten. A small change that you actually keep is worth far more than a big plan that you give up on in the second week. Then do the same again next month."),
        ("Garden", "Tomatoes on a balcony", "IC", "Ivy Chen", 4, "You need one large pot, six hours of sun and a long stick to tie the plant to. Water it every morning before work, pick off the small side shoots that grow between the stem and the leaves, and feed it once a week when the first flowers open. In about ten weeks you will pick your first red tomato, and then a few more every day."),
        ("Work", "Fewer meetings, more focus", "TR", "Tom Reyes", 5, "Our team cut the weekly meetings from six to two. Updates now go into one shared note that everyone reads on Monday morning, and questions go under the note instead of into a call. We kept one planning meeting and one demo on Friday. After three months nobody has asked for the old meetings back, and we ship more than before."),
        ("Books", "Read one book a month", "AN", "Ana Novak", 3, "Keep the book where you can see it, on the table and not on the shelf. Read ten pages with your morning coffee and ten pages before you go to sleep. That is twenty pages a day, which adds up to one normal book a month without finding any extra time. Pick books you want to read, not the ones you think you should read."),
        ("Code", "Name things clearly", "BH", "Ben Hale", 4, "A good name tells you what a thing does before you read a single line of its code. Spend the extra minute on it when you write it. Call a list of users users, not data, and a function that sends an email sendEmail, not handle. The next person who opens the file, which is often you six months later, will understand it at once."),
        ("Health", "Walk after lunch", "ZP", "Zoe Park", 2, "A short walk after lunch does more than another cup of coffee. Ten minutes outside is enough to wake you up for the afternoon, and it helps your body deal with the meal. Leave your phone at your desk, walk around the block at a normal pace and come back. Most people who try it for a week keep doing it, because they feel the difference."),
]
P2 = ["You do not need a new layout for this. Give the paragraph a maximum width in ch units, and let the headline, the byline and the rest of the card stay exactly as they are now.",
      "If you want a softer crumb, use a little less water. If you want a darker crust, leave the pot in the oven for five more minutes. The bread keeps for three days in a cloth bag.",
      "The walk is about eighteen kilometres on the first day and twelve on the second. The paths are easy to follow, but bring a paper map, because the signs stop after the second bridge.",
      "Keep the list in one place, a notebook or one note on your phone, and look at it every Sunday. After three months you will know where your money goes, and the next cut will be easy.",
      "Pick a variety that stays small, such as a cherry tomato, and use a pot of at least twenty litres. Move it closer to the wall when the nights get cold, and it will keep giving fruit.",
      "The note has three parts: what we did last week, what we will do this week and what is blocking us. It takes ten minutes to write and five to read, and it is there when you need it.",
      "If a book does not grab you after fifty pages, put it down and start the next one. You will read more in a year when you stop forcing yourself through books you do not enjoy.",
      "Short names are fine for short things, like i in a small loop. The bigger the scope, the longer and clearer the name should be. When you cannot find a good name, the code is doing too much.",
      "If you cannot leave the office, walk up and down the stairs a few times. It is not about the steps you count. It is about moving for a few minutes after you have been sitting all morning."]
COL = [("", ""), ("#fdecc8;color:#7a4a00", "#c2410c"), ("#dbe7ff;color:#1e3a8a", "#1d4ed8"), ("#d9f2d0;color:#1f4d12", "#2f6b1a"),
       ("#ffe0e6;color:#9f1239", "#be185d"), ("#e4e4ea;color:#27272a", "#334155"), ("#fdecc8;color:#7a4a00", "#b45309"), ("#dbe7ff;color:#1e3a8a", "#0f766e"), ("#d9f2d0;color:#1f4d12", "#4d7c0f")]
def ART(i):
    a = ARTS[i]; t, av = COL[i]
    return (f'<div class="art"><div class="mt"><span class="tg"{f" style=\"background:{t}\"" if t else ""}>{a[0]}</span><span>{a[4]} min read</span></div>'
            f'<h3>{a[1]}</h3><div class="by"><i class="avt"{f" style=\"background:{av}\"" if av else ""}>{a[2]}</i><span>{a[3]}</span></div><p>{a[5]}</p><p>{P2[i]}</p></div>')
R = {
    "n": 60, "slug": "measure",
    "title": "Your lines are|!too long.!",
    "labels": ["!95ch! wide", "+60ch+ wide"],
    "problem": ["!95ch! wide", "Eyes lose the line."],
    "fix": ["+Shorter+ lines."],
    "result": "Lines are|+easy to follow.+",
    "wall_title": "Works on|+every article.+",
    "vars": [{"id": "m", "name": "Width", "from": 95, "to": 60, "unit": "ch", "step": 5}],
    "reflow": True,
    "w": 580, "h": 278,
    "css": """
.art { width: 580px; padding: 22px 16px 24px; border-radius: 22px; background: #fff; box-shadow: 0 8px 24px rgb(0 0 0 / 8%); }
.mt { display: flex; align-items: center; justify-content: center; gap: 10px; font-size: 12px; line-height: 22px; font-weight: 550; color: #6b6f66; }
.tg { padding: 0 10px; border-radius: 999px; background: var(--acc2); color: var(--acc); font-size: 12px; line-height: 22px; font-weight: 700; }
.art h3 { margin-top: 8px; text-align: center; font-size: 26px; line-height: 30px; font-weight: 800; letter-spacing: -0.025em; color: #15171a; white-space: nowrap; }
.by { display: flex; align-items: center; justify-content: center; gap: 8px; margin-top: 8px; font-size: 12px; line-height: 18px; font-weight: 600; color: #3d4148; }
.avt { flex: none; width: 22px; height: 22px; border-radius: 50%; background: var(--acc); color: #fff; font-size: 9px; line-height: 22px; font-weight: 750; font-style: normal; text-align: center; }
.art p { max-width: calc(var(--m) * 1ch); margin: 14px auto 0; font-size: 9px; line-height: 15px; font-weight: 450; color: #3d4148; }
.art p + p { margin-top: 8px; }
""",
    "html": ART(0),
    "focus": {"at": (290, 139), "land": (540, 655), "scale": 0.88},   # under 1.3 on purpose: the whole 548 px paragraph is the detail and must stay inside x 135-945 (the kit adds a 1.2 push)
    "wall": [ART(i) for i in range(len(ARTS))],
    "code": {"sel": "p", "lines": ["max-width: [[60ch]];"], "chips": ["short lines", "body text"]},
    "check": {"sel": "p", "prop": "max-width", "box": True},
    "script": [
        "Your lines are too long. {fix}One line of CSS fixes it.",
        "This paragraph is {p}95 characters wide. {s}Your eyes lose the next line.",
        "Set max width {v1}down to {/v1}60 characters. Shorter lines are easier to follow.",
        "{now}Now every line is {ok}easy to follow.",
        "It works on every article.",
        "It's {hl}one line of {save}CSS. Save it.",
        "Comment repo, and I'll send you the demo.",
    ],
    "music": "assets/music/breezy-uk-garage-groove-at-130-bpm-shuff.mp3",
    "note": "1ch is the width of the 0 character, and most letters are narrower, so 60ch holds about 80 letters of this text. Values around 60ch to 70ch are a common choice for body text; headlines and short labels do not need it.",
    "caption": """Your lines are too long. 1 line of CSS fixes it. How many characters fit on one line of your text?

At 95ch wide this paragraph holds about 125 letters a line, so your eyes lose their place on the way back to the next line. max-width: 60ch cuts that to about 80. 1ch is the width of the 0 character, so it works with any font size.

Comment REPO and I'll send you the demo.

#css #webdesign #frontend #uidesign #typography""",
}
