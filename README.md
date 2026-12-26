# AlanBuild reels

The source code of the [@alan.build](https://www.instagram.com/alan.build/) Instagram reels. Every reel is an HTML page
that [HyperFrames](https://hyperframes.heygen.com) renders frame by frame into a 1080×1920 MP4. There's no video editor:
the motion is a paused [GSAP](https://gsap.com) timeline, the look is plain CSS, and the sound is a mixed track of
real recorded sounds.

**Daily reels, 27 onward ("Your X is wrong. 1 line of CSS fixes it."):** every folder from [`27-hover-scale/`](27-hover-scale) on has one demo page named after the folder, for example [`27-hover-scale/hover-scale.html`](27-hover-scale/hover-scale.html). Download it and open it in any browser. These reels are built from one config file each by the builder in [`kit/`](kit).

| Folder | Reel | Length |
|---|---|---|
| [`intro/`](intro) | "A new beginning": word roller, liquid-glass profile card, finger tap on Follow, end card | 11.4 s |
| [`02-this-reel-is-html/`](02-this-reel-is-html) | "This reel is 264 lines of HTML": the intro's own code scrolling next to the intro | 13.7 s |
| [`03-what-is-a-skill/`](03-what-is-a-skill) | "What's a skill?": 10 simulated viewers test a reel, the 71-line skill file behind it, voiceover | 17 s |
| [`05-logo-16px/`](05-logo-16px) | "This logo had to work at 16 pixels": 3 rounds of concepts, each shrunk to a real 16 px raster | 15.6 s |
| [`07-typing-cursor/`](07-typing-cursor) | "Typing effect. Zero JavaScript.": border cursor, blink, `steps()` typing in 5 lines of CSS | 13.2 s |
| [`09-easing/`](09-easing) | "Same move. Only 1 feels expensive.": `linear` vs `ease-out` vs `cubic-bezier(.16, 1, .3, 1)`, same distance, same 0.8 s | 14.0 s |
| [`10-glass-tabs/`](10-glass-tabs) | "Liquid glass tabs. 8 lines + 1 lens.": a liquid-glass pill with real refraction (SVG displacement map in `backdrop-filter`) gliding between four tabs, the rule built one line at a time | 15.3 s |
| [`11-glass-switch/`](11-glass-switch) | "Liquid glass switch. 5 lines + 1 lens.": a toggle whose knob, while held, grows, goes clear and bends what is behind it (SVG displacement map in `backdrop-filter`); copyable demo in `switch.html` | 16.0 s |
| [`13-login-rating/`](13-login-rating) | "This login screen is a 2/10. Watch.": a made-up app's login screen redesigned live (dark background, full logo, even spacing, one row of links, a plant); the finished screen with a before switch is in `login.html` | 22.0 s |
| [`15-glass-sliders/`](15-glass-sliders) | "6 glass sliders. Free.": six liquid-glass slider thumbs (clear, neon, bouncy, frosted, deep lens, tiny), 4 lines of CSS each plus one shared SVG lens; all six, draggable, in `sliders.html` | 12.6 s |
| [`16-glass-dashboard/`](16-glass-dashboard) | "Glass card. 3 lines of CSS + 1 lens.": a stat card that goes clear, gets a shiny edge and bends what is behind it (SVG displacement map in `backdrop-filter`); copyable demo in `dashboard.html`, lens maps for other sizes with `mkmap.py` | 19.4 s |
| [`17-view-transition/`](17-view-transition) | "Page transition. 2 lines of CSS.": cross-document View Transitions: `@view-transition { navigation: auto; }` fades between pages, one shared `view-transition-name` morphs the image; the working two-page demo (no JavaScript) is in `demo/`, the reel itself re-creates the browser's 0.25 s transition with GSAP | 18.3 s |
| [`21-nine-glass-buttons/`](21-nine-glass-buttons) | "Glass buttons you can make with Claude": nine glass buttons in one HTML file, `buttons.html` | 30.7 s |
| [`22-blur-vs-glass/`](22-blur-vs-glass) | "Left: CSS blur. Right: real glass.": the same card with `backdrop-filter: blur()` vs an SVG lens, slider and 5 backgrounds in `compare.html` | 22.9 s |
| [`23-glass-components/`](23-glass-components) | "8 liquid glass components": button, switch, slider, tabs, card, search bar, toast and dock, each plain HTML + CSS with an SVG lens; click them in `components.html` (Chrome or Edge) | 33.2 s |
| [`24-nested-corners/`](24-nested-corners) | "Your corners are wrong. 1 line of CSS fixes them.": inner radius = outer radius - padding, `border-radius: calc(var(--r) - var(--p))`; sliders for radius and padding in `corners.html` | 35.3 s |
| [`25-play-button/`](25-play-button) | "Your play button is off-centre. 1 line of CSS fixes it.": a triangle balances 1/3 of the way in, so `translate: calc(100% / 6)` centres it; size slider and live corner distances in `play.html` | 38.9 s |
| [`26-card-shadow/`](26-card-shadow) | "Your card shadow is too dark. 1 line of CSS fixes it.": 25% black with a 4px blur leaves a hard, dark edge; `box-shadow: 0 8px 24px rgb(0 0 0 / 8%)` lifts the card; before / after buttons, sliders for the black, the blur and the offset, and a dark-page switch in `shadow.html` | 22.0 s |
| [`27-hover-scale/`](27-hover-scale) | "Your hover grows too much. 1 line of CSS fixes it.": `.card:hover { transform: scale(1.02); }`; before / after demo in `hover-scale.html` | 23.3 s |
| [`28-button-padding/`](28-button-padding) | "Your button is too cramped. 1 line of CSS fixes it.": `.btn { padding: 12px 24px; }`; before / after demo in `button-padding.html` | 22.3 s |
| [`29-headline-balance/`](29-headline-balance) | "Your headline has one lonely word. 1 line of CSS fixes it.": `h1, h2, h3 { text-wrap: balance; }`; before / after demo in `headline-balance.html` | 23.6 s |
| [`30-pill-egg/`](30-pill-egg) | "Your pill button is an egg. 1 line of CSS fixes it.": `.btn { border-radius: 999px; }`; before / after demo in `pill-egg.html` | 23.7 s |
| [`31-line-height/`](31-line-height) | "Your text is hard to read. 1 line of CSS fixes it.": `p { line-height: 1.6; }`; before / after demo in `line-height.html` | 22.5 s |

## Render one

You need Node 18+ and Chrome or Chromium (HyperFrames drives a headless browser).

```bash
cd intro
npm run render          # writes an MP4 (npx downloads the pinned hyperframes CLI on first run)
npm run dev             # live preview in the browser while you edit
npm run check           # lint, layout and contrast checks
```

## How a reel is built

- **`index.html` is the whole film.** Each scene is a `div` with `class="clip"`, `data-start` and `data-duration`
  in seconds.
- **One paused GSAP timeline drives all the motion.** It's registered on `window.__timelines["main"]`, and
  HyperFrames seeks it frame by frame, so every render comes out identical.
- **The ideas the reels point at:**
  - **Liquid glass** is the `.lq` class (lines 36-45 of `intro/index.html`): a frosted
    `backdrop-filter`, a bright rim, inset highlights, and a sheen that moves on a `--sx` custom property.
  - **The word roller** is a 6-line `forEach` (lines 201-206) that steps a stack of words onto the beat.
  - **The finger tap** is 4 lines (248-251): the hand slides in, presses, lifts and leaves.
- **Sound** is one pre-mixed `assets/soundtrack.wav` under an `<audio>` tag, every effect placed on the frame
  where its action happens and the music cut at bar lines so its drop lands on the reveal.

## The skill from post 03

[`skills/hook-master/SKILL.md`](skills/hook-master/SKILL.md) is the 71-line agent skill shown in post 03. It has your AI
coding agent watch a finished reel once, then send 10 simulated viewer personas (doomscroller, busy parent, designer,
editor, skeptic, sound-off viewer…) to decide second by second whether they'd skip, and write a report with ranked fixes.
Drop the folder into your agent's skills directory (for Claude Code: `.claude/skills/`). It expects a `watch` skill
that extracts frames and a transcript. It's a simulation, not real analytics.

## Fonts

The published reels use San Francisco, but Apple's licence doesn't allow redistributing it. This repo uses **Inter**
and **JetBrains Mono** instead. Both are open-source and bundled with HyperFrames, so the renders here look slightly
different from the posted reels. The line counts quoted in the reels still match (the SF `@font-face` lines became
one-line comments).

## Credits and licence

- **Code:** MIT (see [`LICENSE`](LICENSE)).
- **Music and sound effects:** `intro/` uses real recordings from Freesound.org (CC0 / CC BY, listed in its
  `CREDITS.md`; CC BY sounds need that credit if you reuse them). `02-this-reel-is-html/` uses music and effects
  generated with ElevenLabs (see its `CREDITS.md`).
  `03-what-is-a-skill/` uses an ElevenLabs voice, music and effects (see its `CREDITS.md`).
- **Brand:** the AlanBuild name and the AB logo aren't licensed for reuse.

Made with code + AI by AlanBuild. Follow [@alan.build](https://www.instagram.com/alan.build/) for the next build.
