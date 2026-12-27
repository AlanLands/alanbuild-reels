# Post 47 (mode "vars", one number): the input's min-height 28px -> 44px (44px = the usual tap target size).
# The slot around the row has a fixed height, so the card's size stays the same before and after.
F = [("Get the newsletter", "Email", "you@mail.com", "Join", "One email every Friday.", "", ""),
     ("Find a recipe", "Search", "Pasta, soup, salad", "Go", "Over 2,000 recipes.", " c2", ""),
     ("Have a code?", "Discount code", "SPRING20", "Apply", "One code per order.", " c3", " lm"),
     ("Track your order", "Order number", "AB-48213", "Track", "Find it in your email.", "", " bk"),
     ("Check delivery", "Zip code", "10115", "Check", "We ship in 2 days.", " c4", ""),
     ("Join the waitlist", "Phone", "+1 555 0142", "Join", "We text you once.", " c2", " bk"),
     ("Invite a friend", "Their email", "sam@mail.com", "Send", "You both get $10.", " c3", ""),
     ("Book a table", "Name", "Ana Novak", "Next", "Takes 1 minute.", "", " lm"),
     ("Log in", "Username", "mia.torres", "Next", "No password needed.", " c4", " bk")]
FORM = lambda f: (f'<div class="fm"><i class="ic{f[5]}"></i><label class="lb">{f[1]}</label>'
                  f'<div class="sl"><input class="in" value="{f[2]}"></div><div class="sl"><button class="go{f[6]}">{f[3]}</button></div><p class="nt">{f[4]}</p></div>')
R = {
    "n": 47, "slug": "input-height",
    "title": "Your inputs are|!too small to tap.!",
    "labels": ["!28px! tall", "+44px+ tall"],
    "problem": ["!28px! tall", "Too small to tap."],
    "fix": ["+44px+ tall."],
    "result": "+Easy+ to tap|with a thumb.",
    "wall_title": "Works on|+every input.+",
    "vars": [{"id": "ih", "name": "Height", "from": 28, "to": 44, "unit": "px", "step": 2}],
    "w": 260, "h": 204, "zoom": 2.1,
    "css": """
.fm { width: 260px; padding: 18px 20px 12px; border-radius: 22px; background: #fff; box-shadow: 0 8px 24px rgb(0 0 0 / 8%); }
.ic { position: relative; display: block; width: 26px; height: 26px; border-radius: 8px; background: var(--acc2); }
.ic::after { content: ""; position: absolute; inset: 7px; border-radius: 50%; border: 3.5px solid var(--acc); }
.c2 { background: #ffd9b8; } .c3 { background: #cfe0ff; } .c4 { background: #ffd0e0; }
.lb { display: block; margin-top: 10px; font-size: 16px; line-height: 20px; font-weight: 750; letter-spacing: -0.01em; color: #14140f; }
.sl { display: flex; align-items: center; height: 50px; }
.in { width: 100%; min-height: calc(var(--ih) * 1px); padding: 0 12px; border: 1.5px solid #b9bcb3; border-radius: 10px;
  background: #fff; color: #14140f; font-family: inherit; font-size: 14px; line-height: 18px; box-sizing: border-box; }
.go { width: 100%; min-height: calc(var(--ih) * 1px); padding: 0 16px; border: 0; border-radius: 10px; background: var(--acc); color: #fff;
  font-family: inherit; font-size: 14px; line-height: 18px; font-weight: 700; box-sizing: border-box; }
.nt { font-size: 12px; line-height: 18px; color: #6b6f66; white-space: nowrap; }
.go.lm { background: #a6ef6f; color: #14140f; } .go.bk { background: #14140f; }
""",
    "html": FORM(F[0]),
    "focus": {"at": (130, 124), "land": (540, 700), "scale": 1.3},
    "wall": [FORM(f) for f in F],
    "code": {"sel": "input, button", "lines": ["min-height: [[44px]];"], "chips": ["tap target"]},
    "check": {"sel": ".in", "prop": "min-height", "box": True},
    "script": [
        "Your inputs are too small to tap. {fix}One line of CSS fixes it.",
        "This input is {p}28 pixels tall. {s}A thumb misses it.",
        "Set min height {v1}to 44 pixels. {/v1}Then a thumb hits it every time.",
        "{now}Now the field is {ok}easy to tap.",
        "It works on every input.",
        "It's {hl}one line of {save}CSS. Save it.",
        "Comment repo, and I'll send you the demo.",
    ],
    "music": "assets/music/breezy-bossa-pop-groove-at-108-bpm-nylon.mp3",
    "note": "44px is a common minimum touch target in mobile design guidelines; WCAG 2.2 asks for at least 24px. min-height lets the field grow if the text is bigger, unlike a fixed height.",
    "caption": """Your inputs are too small to tap. 1 line of CSS fixes it. How tall are the fields on your forms?

This input is 28px tall, so a thumb easily misses it on a phone. min-height: 44px gives it a common touch target size, and the field can still grow with bigger text.

Comment REPO and I'll send you the demo.

#css #webdesign #frontend #uidesign #forms""",
}
