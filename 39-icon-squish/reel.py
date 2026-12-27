# Post 39: flex-shrink: 0 on an avatar in a chat row (mode "swap" + "reflow": the text column is 28px narrower after, so the divider never rests across it).
# Measured in Chrome with the kit font: every avatar is set to 56 x 56 and renders 23-32px wide before (the width of its initials; the first one 27.93px), 56px after. The demo uses the system font: there the first one is 27.05px on a Mac.
PPL = [("MT", "Mia Torres", "Can you send me the new landing page before the call tomorrow morning?", ""),
       ("LB", "Leo Brandt", "I fixed the header and the buttons last night, take a look when you can.", "background:#a6ef6f;color:#1f4d12"),
       ("NK", "Nora Kim", "The client wants the logo bigger again. Do you have time to talk at 3?", "background:#c2410c"),
       ("SO", "Sam Okafor", "Dark mode is done. I still need the new icons for the settings page.", "background:#1d4ed8"),
       ("UC", "Uma Chen", "Which green do we use for the buttons, the dark one or the lime one?", "background:#be185d"),
       ("TR", "Tom Reyes", "The checkout page breaks on small phones. I sent you two screenshots.", "background:#0f766e"),
       ("AN", "Ana Novak", "Lunch at 12? I found a new place around the corner from the office.", "background:#fdecc8;color:#7a4a00"),
       ("BH", "Ben Hale", "Your pull request looks good. I left two small comments on the spacing.", "background:#7c3aed"),
       ("ZP", "Zoe Park", "Do we have the photos for the product page yet? The launch is on Friday.", "background:#4d7c0f"),
       ("DM", "Dan Moreno", "The font files are in the shared folder now. Tell me if one is missing.", "background:#334155"),
       ("KH", "Kai Hughes", "Thanks for the quick fix. The cards look much better with the new shadow.", "background:#dbe7ff;color:#1e3a8a"),
       ("GW", "Gus Wagner", "Meeting moved to 4 pm. Can you bring the sketches for the pricing page?", "background:#b45309")]
ROW = lambda p: (f'<div class="chatrow"><div class="avatar"{f" style=\"{p[3]}\"" if p[3] else ""}>{p[0]}</div>'
                 f'<div class="said"><b>{p[1]}</b><span>{p[2]}</span></div></div>')
INBOX = lambda k: '<div class="inbox">' + "".join(ROW(PPL[(k + j) % 12]) for j in (0, 5, 7)) + '</div>'
R = {
    "n": 39, "slug": "icon-squish",
    "title": "Your avatar gets|!squished.!",
    "labels": ["!oval!", "+round+"],
    "problem": ["!28px! wide", "It should be 56px."],
    "fix": ["+flex-shrink: 0+"],
    "result": "+A real circle.+|56px wide.",
    "wall_title": "Works on|+every avatar.+",
    "swap": {"name": "flex-shrink", "from": "1", "to": "0"},
    "w": 250, "h": 228, "zoom": 2.4, "reflow": True,   # 2.4 (not the automatic 2.6) keeps the card clear of the title and the chips during the push-in
    "css": """
.inbox { width: 250px; padding: 16px; border-radius: 22px; background: #fff; box-shadow: 0 8px 24px rgb(0 0 0 / 8%); display: flex; flex-direction: column; gap: 14px; }
.chatrow { display: flex; align-items: center; gap: 12px; }
.avatar { width: 56px; height: 56px; border-radius: 50%; background: #1f4d12; color: #fff; font-size: 18px; line-height: 56px; font-weight: 750; letter-spacing: -0.01em; text-align: center; }
.said { min-width: 0; }
.said b { display: block; font-size: 16px; line-height: 22px; font-weight: 750; letter-spacing: -0.02em; white-space: nowrap; }
.said span { display: block; font-size: 14px; line-height: 20px; font-weight: 500; color: #6b6f66; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.fx .avatar { flex-shrink: 0; }
""",
    "html": '<div class="inbox">' + "".join(ROW(p) for p in PPL[:3]) + '</div>',
    # scale 1.45 keeps the whole first row (avatar to the end of the message) at x 160-919, 25px inside the IG text box; Y 726 hides the second row behind the mask
    "focus": {"at": (16, 44), "land": (160, 726), "scale": 1.45},
    "wall": [INBOX(k) for k in range(12)],
    "code": {"sel": ".avatar", "lines": ["flex-shrink: [[0]];"], "chips": ["stays 56px", "stays round"]},
    "check": {"sel": ".avatar", "prop": "flex-shrink", "box": True},
    "script": [
        "Your avatar gets squished. {fix}One line of CSS fixes it.",
        "The long message squeezes it {p}to 28 pixels. {s}It should be 56.",
        "Set flex-shrink {v1}to 0 {/v1}on the avatar. Then only the text can shrink.",
        "{now}Now the avatar {ok}is a real circle.",
        "It works on every avatar.",
        "It's {hl}one line of {save}CSS. Save it.",
        "Comment repo, and I'll send you the demo.",
    ],
    "music": "assets/music/sunny-neo-soul-groove-at-92-bpm-rhodes-c.mp3",
    "note": "Use flex-shrink: 0 on anything with a fixed size in a flex row (avatars, icons, checkboxes), not on the text, which is the part that should shrink. Without it the avatar shrinks to the width of its initials, so the exact width depends on the font: 28px in the reel, about 27px with the Mac system font. Works in every current browser.",
    "caption": """Your avatar gets squished. 1 line of CSS fixes it. Are the avatars in your chat list round or oval?

In a flex row every item may shrink, because flex-shrink is 1 by default. Next to a long message, an avatar set to 56px wide ends up 28px wide. flex-shrink: 0 on the avatar keeps its width, and only the text gets shorter. It works in every current browser.

Comment REPO and I'll send you the demo.

#css #webdesign #frontend #uidesign #flexbox""",
}
