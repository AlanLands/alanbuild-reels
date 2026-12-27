# Post 49: label margin-bottom 14px -> 4px (mode "vars", one number, "reflow": the form gets 30px shorter).
# The gap between fields stays 16px, so at 14px each label sits almost halfway between two inputs; at 4px it sticks to its own input.
# Form height: 18 + 3 x (16 + mb + 34) + 2 x 16 + 18 = 260px at 14px, 230px at 4px. (No title: it pushed the close-up into the IG top bar.)
# (form name, unused on screen; accent, 3 x (label, value, placeholder?))
FORMS = [("Create account", "", [("Full name", "Mia Torres", 0), ("Email", "mia@mail.test", 0), ("Password", "At least 8 characters", 1)]),
         ("Checkout", "#1d4ed8", [("Card number", "4242 4242 4242 4242", 0), ("Expiry date", "MM / YY", 1), ("Security code", "3 digits", 1)]),
         ("Shipping", "#be185d", [("Street", "12 Elm Road", 0), ("City", "Springfield", 0), ("Postcode", "10115", 0)]),
         ("Contact us", "#0f766e", [("Name", "Leo Brandt", 0), ("Email", "leo@mail.test", 0), ("Subject", "What is it about?", 1)]),
         ("Your profile", "#b45309", [("Username", "nora.kim", 0), ("Website", "https://", 1), ("Location", "Lisbon", 0)]),
         ("Book a table", "#7c3aed", [("Date", "Fri, 14 May", 0), ("Guests", "2 people", 0), ("Phone", "Your number", 1)]),
         ("Billing", "#334155", [("Company", "Northfield Ltd", 0), ("VAT number", "Optional", 1), ("Country", "Germany", 0)]),
         ("New event", "#c2410c", [("Event name", "Team lunch", 0), ("Place", "Main office", 0), ("Start time", "12:30", 0)]),
         ("Sign in", "#4d7c0f", [("Email", "sam@mail.test", 0), ("Password", "••••••••", 0), ("Code", "6 digits", 1)])]
def FORM(f):
    st = f' style="--ac:{f[1]}"' if f[1] else ""
    flds = "".join(f'<div class="fld"><label class="lb">{l}</label><div class="in{" ph" if p else ""}{" on" if i == 0 else ""}">{v}</div></div>'
                   for i, (l, v, p) in enumerate(f[2]))
    return f'<div class="hold"><div class="form"{st}>{flds}</div></div>'
R = {
    "n": 49, "slug": "labels-float",
    "title": "Your labels float|!between fields.!",
    "labels": ["!14px! below", "+4px+ below"],
    "problem": ["!14px! vs 16px", "Which input is it?"],
    "fix": ["+4px+ margin."],
    "result": "+Clear+ which label|goes where.",
    "wall_title": "Works on|+every form.+",
    "vars": [{"id": "lm", "name": "Margin", "from": 14, "to": 4, "unit": "px", "step": 2}],
    "w": 340, "h": 260, "reflow": True,
    # .hold keeps the place of the tall (14px) form, so the form shrinks from its middle and the wall does not jump.
    "css": """
.hold { width: 340px; height: 260px; display: flex; align-items: center; }
.form { width: 340px; padding: 18px 20px; border-radius: 20px; background: #fff; box-shadow: 0 8px 24px rgb(0 0 0 / 10%); }
.fld + .fld { margin-top: 16px; }
.lb { display: block; margin-bottom: calc(var(--lm) * 1px); font-size: 13px; line-height: 16px; font-weight: 650; color: #2c2f36; white-space: nowrap; }
.in { height: 34px; padding: 0 12px; border: 1.5px solid #d4d8df; border-radius: 9px; background: #f8f9fb; font-size: 14px; line-height: 31px; font-weight: 500; color: #15171a; white-space: nowrap; overflow: hidden; }
.in.ph { color: #8a909b; }
.in.on { border-color: var(--ac, var(--acc)); background: #fff; box-shadow: 0 0 0 3px color-mix(in srgb, var(--ac, var(--acc)) 18%, transparent); }
""",
    "html": FORM(FORMS[0]),
    # the second label between input 1 (ends y 82 at 14px) and input 2 (starts y 128)
    "focus": {"at": (60, 106), "land": (330, 690), "scale": 1.3},
    "wall": [FORM(f) for f in FORMS],
    "code": {"sel": "label", "lines": ["margin-bottom: [[4px]];"], "chips": ["label to input", "16px between"]},
    "check": {"sel": ".lb", "prop": "margin-bottom", "box": True},
    "script": [
        "Your labels float between fields. {fix}One line of CSS fixes it.",
        "Each label is {p}14 pixels from its input, {s}16 from the field above.",
        "Take the margin bottom {v1}down to {/v1}4 pixels. Each label sticks to its input.",
        "{now}Now you can see {ok}which label goes where.",
        "It works on every form.",
        "It's {hl}one line of {save}CSS. Save it.",
        "Comment repo, and I'll send you the demo.",
    ],
    "music": "assets/music/breezy-tropical-house-groove-at-110-bpm.mp3",
    "note": "Keep the space under a label much smaller than the space between fields: about 4px under the label, 16px or more between fields. If both are about the same, the label looks like it could belong to either input.",
    "caption": """Your form labels float between fields. 1 line of CSS fixes it. Can you tell which input each label belongs to?

Here each label is 14px above its input but only 16px below the field before it, so it floats in the middle. margin-bottom: 4px on the label puts it right on its input. The 16px between fields stays.

Comment REPO and I'll send you the demo.

#css #webdesign #frontend #uidesign #forms""",
}
