# The 4 looks of the kit and their colour sets (user 2026-12-27: "Rotate 4 looks", "More motion, more cuts", "New colours each reel").
# Proof for the looks: reports/instagram_research_2026-12-26_styles.md. A reel's look and colours come from its number unless reel.py sets R["style"] / R["palette"].
ORDER = ["studio", "dark", "pair", "blueprint"]
STAGE = "#f1f3f6"   # the light board a component stands on in the two dark looks (components are written for a light surface)

# strong = dark accent (white text on it), bright = light accent (dark text on it), ok = "right" text colour on the page
LIGHT = [
    dict(name="green",  pg="#f4f4ef", hic="#fcfcf9", edge="#bfd0b8", strong="#1f4d12", bright="#a6ef6f", ok="#0e8f45", okbg="#12a150", on="#10120e"),
    dict(name="blue",   pg="#f1f4fa", hic="#fbfcff", edge="#b8c8e6", strong="#173ea6", bright="#a9c8ff", ok="#1b62d8", okbg="#1f6feb", on="#0c1220"),
    dict(name="violet", pg="#f5f2fb", hic="#fdfcff", edge="#cdc0ea", strong="#4a26a8", bright="#cdb8ff", ok="#6a3fd8", okbg="#7447e6", on="#160f2a"),
    dict(name="teal",   pg="#eff7f5", hic="#fbfefd", edge="#b2d6ce", strong="#0b5a53", bright="#8ee6d6", ok="#0c8a7e", okbg="#0f9d8f", on="#071a18"),
    dict(name="ink",    pg="#f4f3ef", hic="#fdfcf8", edge="#cfccc0", strong="#1c1c1a", bright="#ffd84d", ok="#0e8f45", okbg="#12a150", on="#1c1c1a"),
    dict(name="peach",  pg="#fbf4ee", hic="#fffdfa", edge="#ecccb8", strong="#7a3412", bright="#ffc9a3", ok="#0e8f45", okbg="#12a150", on="#2a1206"),
]
DARK = [
    dict(name="blue",   pg="#0f1115", glow="#1b2130", strong="#1d4ed8", bright="#8ab8ff", on="#081226"),
    dict(name="yellow", pg="#121110", glow="#211e15", strong="#3a3320", bright="#f5d90a", on="#14140f"),
    dict(name="green",  pg="#0c120e", glow="#16231b", strong="#15803d", bright="#86efac", on="#06130a"),
    dict(name="violet", pg="#110f17", glow="#1e1a2e", strong="#6d28d9", bright="#c4b5fd", on="#140c2a"),
    dict(name="cyan",   pg="#0b1114", glow="#13222c", strong="#0e7490", bright="#67e8f9", on="#04141a"),
    dict(name="lime",   pg="#0e110c", glow="#1a2314", strong="#3f6212", bright="#a6ef6f", on="#10120e"),
]

def rgba(hexc, a):
    h = hexc.lstrip("#"); return f"rgba({int(h[0:2], 16)},{int(h[2:4], 16)},{int(h[4:6], 16)},{a})"

def pick(n, style=None, pal=None):
    """look and colour set of reel n: 27-31 keep the first look (already scheduled); from 32 on the 4 looks take turns and the colours move on"""
    k = n - 32
    style = style or (ORDER[k % 4] if k >= 0 else "studio")
    style in ORDER or exit(f"kit: unknown style '{style}' (use one of {ORDER})")
    return theme(style, pal if pal is not None else ((k // 4 + k % 4 + 1) % 6 if k >= 0 else 0))

def theme(style, pal):
    """everything the builder needs to draw one look in one colour set"""
    dark = style in ("dark", "blueprint")
    P = (DARK if dark else LIGHT)[pal % 6]
    if dark:
        C = dict(ink="#f4f5f7", ink2="#9aa0ae", ok=P["bright"], okbg=P["bright"], okink=P["on"], bad="#ff6a5f", badbg="#e5484d", hi=P["bright"], hi_ink=P["on"], btn=P["bright"], btn_ink=P["on"],
                 pill="#1b1d23", pill_ink="#9aa0ae", card="#15171c", card_ink="#e6e8ee", card_edge="rgba(255,255,255,0.14)", chip="#1b1d23", sub="#9aa0ae",
                 blob=rgba(P["bright"], 0.10), shadow="0 0 0 1.5px rgba(255,255,255,0.12)", pg=P["pg"], surface=STAGE)
    else:
        C = dict(ink="#14140f", ink2="#70746b", ok=P["ok"], okbg=P["okbg"], okink="#ffffff", bad="#f0421c", badbg="#f0421c", hi=P["bright"], hi_ink=P["on"], btn=P["strong"], btn_ink="#ffffff",
                 pill="#ffffff", pill_ink="#70746b", card="#10120e", card_ink="#eef2ea", card_edge="rgba(0,0,0,0)", chip="#ffffff", sub=P["strong"],
                 blob=rgba(P["bright"], 0.32), shadow="0 8px 24px rgb(0 0 0 / 8%)", pg=P["pg"], surface=P["pg"])
    T = dict(C, style=style, palette=P["name"], dark=dark, lay="pair" if style in ("pair", "blueprint") else "divider", stage=dark, sel=False, tag=False, vs=False,
             base=80, per=0.47, maxw=800, cy=942, capw=780, caph=600, spoken=C["ink"], bmk=C["btn_ink"] if dark else P["bright"])
    if style == "studio":
        T["bg"] = (f"radial-gradient(90% 44% at 50% 49%, {P['hic']} 0%, {P['pg']} 60%, {rgba(P['pg'], 0)} 100%), "
                   f"linear-gradient(180deg, {P['edge']} 0%, {P['pg']} 23%, {P['pg']} 77%, {P['edge']} 100%)")
        T["css"] = ""
    elif style == "pair":
        T.update(tag=True, base=68, maxw=790, cy=952, caph=590)
        T["bg"] = f"radial-gradient(120% 62% at 50% 46%, {P['hic']} 0%, {P['pg']} 52%, {P['edge']} 128%)"
        T["css"] = """
.tt { top: 480px; height: 156px; }
#t7 { font-size: 66px; line-height: 76px; } .s7 { font-size: 40px; line-height: 70px; }
#tag { position: absolute; left: 135px; width: 810px; top: 426px; height: 44px; display: flex; align-items: center; justify-content: center; gap: 12px; font-family: "SFMono"; font-size: 28px; font-weight: 600; letter-spacing: -0.01em; color: var(--ink2); white-space: nowrap; }
#tag i { width: 12px; height: 12px; border-radius: 50%; background: var(--c-bad); }
.pt { background: rgba(255,255,255,0.62); box-shadow: inset 0 0 0 2px rgba(20,20,15,0.08); }
"""
    elif style == "dark":
        T.update(sel=True, maxw=740, cy=924, capw=730, caph=520)
        T["bg"] = (f"radial-gradient(circle at 50% 50%, rgba(255,255,255,0.12) 1.7px, transparent 2.2px) 0 0 / 40px 40px, "
                   f"radial-gradient(85% 46% at 50% 49%, {P['glow']} 0%, {P['pg']} 78%)")
        T["css"] = """
.tt { align-items: flex-start; text-align: left; }
.tt b.bad, .tt b.ok { display: inline-block; padding: 0 0.16em; border-radius: 0.16em; line-height: 1.1; }
.tt b.bad { color: #fff; background: var(--c-badbg); } .tt b.ok { color: var(--c-hi-ink); background: var(--c-hi); }
#sel { position: absolute; border: 3px solid var(--c-sel); }
#sel i { position: absolute; width: 18px; height: 18px; background: #fff; border: 3px solid var(--c-sel); }
#sel i:nth-child(1) { left: -10px; top: -10px; } #sel i:nth-child(2) { right: -10px; top: -10px; } #sel i:nth-child(3) { left: -10px; bottom: -10px; } #sel i:nth-child(4) { right: -10px; bottom: -10px; }
#sel span { position: absolute; left: 0; right: 0; top: 100%; margin: 14px auto 0; width: max-content; background: var(--c-sel); color: #fff; font-family: "SFMono"; font-size: 26px; line-height: 40px; font-weight: 600; padding: 0 14px; border-radius: 8px; white-space: nowrap; }
"""
    else:   # blueprint
        T.update(tag=True, vs=True, base=66, per=0.62, maxw=790, cy=950, capw=730, caph=520)
        T["bg"] = (f"linear-gradient(rgba(255,255,255,0.05) 1.5px, transparent 1.5px) 0 0 / 90px 90px, linear-gradient(90deg, rgba(255,255,255,0.05) 1.5px, transparent 1.5px) 0 0 / 90px 90px, "
                   f"radial-gradient(70% 38% at 50% 49%, {rgba(P['bright'], 0.20)} 0%, {rgba(P['bright'], 0)} 100%), linear-gradient(#07080a, #07080a)")
        T["pg"] = "#07080a"
        T["css"] = """
.tt { top: 480px; height: 156px; text-transform: uppercase; letter-spacing: -0.02em; }
#t7 { font-size: 66px; line-height: 76px; } .s7 { font-size: 40px; line-height: 70px; text-transform: none; letter-spacing: -0.03em; }
#tag { position: absolute; left: 135px; width: 810px; top: 424px; height: 46px; display: flex; align-items: center; justify-content: center; }
#tag span { height: 46px; padding: 0 20px; border-radius: 999px; border: 2px solid var(--c-ok); color: var(--c-ok); font-family: "SFMono"; font-size: 28px; line-height: 42px; font-weight: 600; letter-spacing: 0.03em; text-transform: uppercase; white-space: nowrap; }
.pt { background: var(--c-stage); }
#vs { position: absolute; left: 502px; width: 76px; height: 76px; border-radius: 50%; background: #07080a; border: 2px solid rgba(255,255,255,0.35); display: grid; place-items: center; font-family: "SFMono"; font-size: 26px; font-weight: 700; color: #f4f5f7; }
"""
    T["vars"] = (f"--ink: {C['ink']}; --ink2: {C['ink2']}; --c-ok: {C['ok']}; --c-okbg: {C['okbg']}; --c-okink: {C['okink']}; --c-bad: {C['bad']}; --c-badbg: {C['badbg']}; "
                 f"--c-hi: {C['hi']}; --c-hi-ink: {C['hi_ink']}; --c-btn: {C['btn']}; --c-btn-ink: {C['btn_ink']}; --c-pill: {C['pill']}; --c-pill-ink: {C['pill_ink']}; --c-sub: {C['sub']}; "
                 f"--c-card: {C['card']}; --c-card-ink: {C['card_ink']}; --c-card-edge: {C['card_edge']}; --c-chip: {C['chip']}; --c-sel: #3b82f6; --c-stage: {STAGE}; "
                 f"--c-shadow: {C['shadow']}; --c-blob: {C['blob']}; ")
    # for the component's own CSS (optional): the reel's accent colours and the surface it stands on
    T["comp"] = f"--acc: {P['strong']}; --acc-ink: #fff; --acc2: {P['bright']}; --acc2-ink: {P['on']}; --pg: {C['surface']}; "
    return T

if __name__ == "__main__":   # self-check: every look x colour set builds, and the rotation gives 4 looks and 6 colour sets
    seen = {(t["style"], t["palette"]) for t in (pick(n) for n in range(32, 127))}
    assert len({s for s, _ in seen}) == 4 and all(len({p for s, p in seen if s == st}) == 6 for st in ORDER), seen
    assert pick(27)["style"] == "studio" and pick(27)["palette"] == "green"
    assert all(pick(n)["style"] != pick(n + 1)["style"] for n in range(32, 126))
    print("styles ok:", len(seen), "look/colour pairs; 32-41 =", [f'{pick(n)["style"]}/{pick(n)["palette"]}' for n in range(32, 42)])
