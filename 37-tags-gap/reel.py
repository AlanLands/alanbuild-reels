# Post 37: flex gap on a wrapping tag list (mode "vars", one number: gap 0 -> 8px).
# Every set below was measured in Chrome with the kit font at gap 0, 4 and 8px: the tags keep the same two rows (4+2 or 3+3) and the card stays 256px high (min-height; the footer is pinned to the bottom).
# Set 1 (the big one) is symmetric: the break between tag 2 and 3 and between tag 5 and 6 is at the card's centre (190px), so the resting divider cuts no tag.
# The card is 380px wide with 44px side padding (tag area 292px): the divider's second rest (85% of the width) then falls after the word in the last tag, not through it.
# The footer makes the card 256px high, so the divider's knob (at half the height, y 128) sits on the corner where four tags meet, not on a word.
# (title, sub, 6 tags, indexes that are selected, dark colour, light colour)
SETS = [("Pick your topics", "Choose 3 or more.", ["CSS", "Layout", "Color", "Icons", "Design", "Motion"], (0, 2, 5), "", ""),
        ("What do you cook?", "Choose 3 or more.", ["Pasta", "Grill", "Sushi", "Pizza", "Baking", "Salads"], (1, 3, 4), "#9a3412", "#fed7aa"),
        ("Music you like", "Choose 3 or more.", ["Jazz", "Blues", "House", "Pop", "Indie", "Rock"], (0, 2, 5), "#1e3a8a", "#cfe0ff"),
        ("Your sports", "Choose 3 or more.", ["Golf", "Hiking", "Swim", "Yoga", "Cycling", "Rowing"], (1, 3, 4), "#115e59", "#99f6e4"),
        ("Skills to learn", "Choose 3 or more.", ["Data", "Hiring", "Legal", "Sales", "Coding", "Writing"], (0, 3, 5), "#5b21b6", "#ddd6fe"),
        ("Where do you go?", "Choose 3 or more.", ["Beach", "Museums", "Islands", "Camping", "Skiing", "Lakes"], (0, 2, 4), "#9f1239", "#fecdd3"),
        ("What do you read?", "Choose 3 or more.", ["Fiction", "History", "Crime", "Poetry", "Comics", "Essays"], (1, 3, 5), "#854d0e", "#fde68a"),
        ("Films you watch", "Choose 3 or more.", ["Drama", "Comedy", "Horror", "Action", "Anime", "Docs"], (0, 2, 4), "#1e293b", "#e2e8f0"),
        ("Your hobbies", "Choose 3 or more.", ["Photos", "Garden", "Chess", "Pottery", "Coding", "Puzzles"], (1, 2, 5), "", "")]
def PICK(s):
    st = f' style="--tc:{s[4]};--tl:{s[5]}"' if s[4] else ""
    return (f'<div class="pick"{st}><h4>{s[0]}</h4><p>{s[1]}</p><div class="tags">'
            + "".join(f'<span class="tag{" on" if i in s[3] else ""}">{t}</span>' for i, t in enumerate(s[2])) + f'</div><div class="foot"><span>{len(s[3])} of {len(s[2])} selected</span><b>Next</b></div></div>')
R = {
    "n": 37, "slug": "tags-gap",
    "title": "Your tags|are !touching.!",
    "labels": ["!0px! gap", "+8px+ gap"],
    "problem": ["!0px! gap", "They stick together."],
    "fix": ["Add +8px+ gap."],
    "result": "+Space+ between|every tag.",
    "wall_title": "Works on|+every tag list.+",
    "vars": [{"id": "g", "name": "Gap", "from": 0, "to": 8, "unit": "px"}],
    "w": 380, "h": 256,
    "css": """
.pick { display: flex; flex-direction: column; width: 380px; min-height: 256px; padding: 24px 44px; border-radius: 22px; background: #fff; box-shadow: 0 8px 24px rgb(0 0 0 / 8%); text-align: center; }
.pick h4 { font-size: 20px; line-height: 26px; font-weight: 800; letter-spacing: -0.02em; }
.pick p { margin-top: 2px; font-size: 14px; line-height: 20px; font-weight: 550; color: #6b6f66; }
.tags { display: flex; flex-wrap: wrap; justify-content: center; margin-top: 16px; gap: calc(var(--g) * 1px); }
.tag { padding: 0 14px; border-radius: 10px; background: var(--tl, #a6ef6f); color: var(--tc, #1f4d12); font-size: 14px; line-height: 40px; font-weight: 700; white-space: nowrap; }
.tag.on { background: var(--tc, #1f4d12); color: #fff; }
.foot { display: flex; align-items: center; justify-content: space-between; margin-top: auto; }
.foot span { font-size: 13px; line-height: 30px; font-weight: 600; color: #6b6f66; }
.foot b { padding: 0 14px; border-radius: 999px; background: #14140f; color: #fff; font-size: 13px; line-height: 30px; font-weight: 700; }
""",
    "html": PICK(SETS[0]),
    # scale 1.3: the whole first row (265px at gap 0, 289px at gap 8) stays inside the IG text box x 135-945, the card title below y 420 and both rows above the mask (y 826)
    "focus": {"at": (190, 128), "land": (540, 692), "scale": 1.3},
    "wall": [PICK(s) for s in SETS],
    "code": {"sel": ".tags", "lines": ["gap: [[8px]];"], "chips": ["8px apart", "rows too", "flex or grid"]},
    "check": {"sel": ".tags", "prop": "row-gap,column-gap"},
    "script": [
        "Your tags are touching. {fix}One line of CSS fixes it.",
        "The gap between them {p}is 0 pixels. {s}They stick together.",
        "Set the gap {v1}to {/v1}8 pixels. It adds space between tags and between rows.",
        "{now}Now every tag {ok}has its own space.",
        "It works on every tag list.",
        "It's {hl}one line of {save}CSS. Save it.",
        "Comment repo, and I'll send you the demo.",
    ],
    "music": "assets/music/sunny-afro-house-groove-at-120-bpm-marim.mp3",
    "note": "gap needs a flex or grid parent (here display: flex with flex-wrap: wrap); on plain inline tags it does nothing. 8px suits small tags, bigger tags can take 12px. Flex gap works in Chrome 84+, Firefox 63+ and Safari 14.1+.",
    "caption": """Your tags are touching. 1 line of CSS fixes it. Do the tags on your site stick together too?

A flex row that wraps has 0px between its items, so these 6 tags touch side to side and row to row. gap: 8px puts 8px between the tags and between the rows. It needs a flex or grid parent and works in Chrome 84+, Firefox 63+ and Safari 14.1+.

Comment REPO and I'll send you the demo.

#css #webdesign #frontend #uidesign #flexbox""",
}
