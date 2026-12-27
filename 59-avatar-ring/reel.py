# Post 59: white ring between overlapping avatars (mode "vars", one number).
# Each stack uses 5 close shades of one colour, the way teams pick brand colours: with no ring the edges vanish.
TEAMS = [
    ("Design team", "5 on this project", "+8", ["MT", "LB", "NK", "SO", "IC"], ["#2563eb", "#1d4ed8", "#3b82f6", "#1e40af", "#2b6cf0"]),
    ("Launch crew", "5 on this sprint", "+3", ["AN", "BH", "ZP", "TR", "KD"], ["#7c3aed", "#6d28d9", "#8b5cf6", "#5b21b6", "#7e44f0"]),
    ("Support desk", "5 online now", "+12", ["RJ", "EM", "HS", "OV", "PL"], ["#0f766e", "#0d9488", "#115e59", "#14b8a6", "#0f8a80"]),
    ("Sales east", "5 in this deal", "+4", ["CW", "DF", "GU", "JA", "LM"], ["#dc2626", "#b91c1c", "#ef4444", "#991b1b", "#e03a3a"]),
    ("Brand review", "5 invited", "+6", ["NB", "QS", "VT", "WX", "YO"], ["#ea580c", "#c2410c", "#f97316", "#9a3412", "#e86a1e"]),
    ("Mobile app", "5 on this build", "+9", ["SK", "TL", "UP", "VR", "WE"], ["#db2777", "#be185d", "#ec4899", "#9d174d", "#e0458f"]),
    ("Data guild", "5 in this room", "+2", ["AF", "BG", "CH", "DI", "EJ"], ["#4d7c0f", "#3f6212", "#65a30d", "#365314", "#5a8f12"]),
    ("Ops on call", "5 this week", "+5", ["FK", "GL", "HM", "IN", "JO"], ["#334155", "#1e293b", "#475569", "#0f172a", "#3d4b60"]),
    ("Web guild", "5 in this thread", "+7", ["KP", "LQ", "MR", "NS", "OT"], ["#0369a1", "#075985", "#0284c7", "#0c4a6e", "#0b77b0"]),
]
# 5 close shades of the base colour (lightness steps of a few %), so the circles really run into each other without a ring
def SHADES(h):
    r, g, b = (int(h[i:i + 2], 16) for i in (1, 3, 5))
    f = lambda k: "#" + "".join(f"{max(0, min(255, round(c * k))):02x}" for c in (r, g, b))
    return [f(k) for k in (1.0, 0.9, 1.08, 0.94, 1.03)]
TEAM = lambda t: (f'<div class="team"><b class="tn">{t[0]}</b><span class="ts">{t[1]} · {t[2]} more</span>'
                  f'<div class="stack">' + "".join(f'<i class="avatar" style="background:{c}">{i}</i>' for i, c in zip(t[3], SHADES(t[4][0])))
                  + '</div><div class="foot"><span>Last edit 2 h ago</span><em class="inv">Invite</em></div></div>')
R = {
    "n": 59, "slug": "avatar-ring",
    "title": "Your avatars|!blend together.!",
    "labels": ["!0px! ring", "+3px+ ring"],
    "problem": ["!0px! ring", "Edges disappear."],
    "fix": ["+3px+ white ring."],
    "result": "+Every+ avatar|stands out.",
    "wall_title": "Works on|+every stack.+",
    "vars": [{"id": "rg", "name": "Ring", "from": 0, "to": 3, "unit": "px"}],
    "w": 290, "h": 212, "zoom": 2.1,   # 2.1 so the close-up (scale 1.3) keeps the title line and all 5 avatars inside the IG text box
    "css": """
.team { width: 290px; padding: 20px; border-radius: 22px; background: #fff; box-shadow: 0 8px 24px rgb(0 0 0 / 8%); box-sizing: border-box; }
.tn { display: block; font-size: 18px; line-height: 24px; font-weight: 750; letter-spacing: -0.02em; color: #14171a; white-space: nowrap; }
.ts { display: block; font-size: 13px; line-height: 18px; font-weight: 550; color: #6b6f66; white-space: nowrap; }
.stack { display: flex; height: 66px; margin-top: 14px; }
.avatar { flex: none; width: 66px; height: 66px; margin-left: -20px; border-radius: 50%; color: #fff; font-size: 19px; line-height: 66px; font-weight: 750; font-style: normal; text-align: center; letter-spacing: -0.01em; box-shadow: 0 0 0 calc(var(--rg) * 1px) #fff; }
.avatar:first-child { margin-left: 0; }
.foot { display: flex; align-items: center; justify-content: space-between; height: 34px; margin-top: 16px; font-size: 13px; line-height: 18px; font-weight: 550; color: #6b6f66; }
.inv { padding: 0 16px; border-radius: 999px; background: var(--acc); color: #fff; font-size: 14px; line-height: 34px; font-weight: 700; font-style: normal; }
""",
    "html": TEAM(TEAMS[0]),
    "focus": {"at": (76, 109), "land": (330, 720), "scale": 1.3},
    "wall": [TEAM(t) for t in TEAMS],
    "code": {"sel": ".avatar", "lines": ["box-shadow: 0 0 0 [[3px]] #fff;"], "chips": ["3px ring", "same as page"]},
    "check": {"sel": ".avatar", "prop": "box-shadow"},
    "script": [
        "Your avatars blend together. {fix}One line of CSS fixes it.",
        "Each avatar has {p}0 pixels of ring. {s}The edges disappear.",
        "Set a white box-shadow ring {v1}from 0 to {/v1}3 pixels. Each circle gets a clean edge.",
        "{now}Now you can {ok}count every person.",
        "It works on every avatar stack.",
        "It's {hl}one line of {save}CSS. Save it.",
        "Comment repo, and I'll send you the demo.",
    ],
    "music": "assets/music/breezy-neo-soul-groove-at-96-bpm-rhodes.mp3",
    "note": "Use the colour of the surface behind the stack for the ring (white on a white card), so it reads as a gap, not a border. box-shadow does not change the layout, so the stack keeps its size.",
    "caption": """Your avatars blend together. 1 line of CSS fixes it. Can you count the people in your avatar stack?

Overlapping avatars in close colours with no ring lose their edges, so 5 people look like one blob. A box-shadow with a 3px white spread draws a ring in the card colour and cuts a clean edge around each one.

Comment REPO and I'll send you the demo.

#css #webdesign #frontend #uidesign #avatars""",
}
