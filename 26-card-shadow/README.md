# 26 · Card shadow

Open `shadow.html` in any browser. Click **Before** and **After**, or drag the three sliders, and read the line under them.

A card shadow at 25% black with a 4px blur leaves a hard, dark edge under the card. Less black and more blur makes the card look lifted off the page. It is one line:

```css
.card { box-shadow: 0 8px 24px rgb(0 0 0 / 8%); }   /* 8px down, 24px blur, 8% black */
```

- Smaller and bigger things keep the 8% and change the size: `0 2px 6px rgb(0 0 0 / 8%)` for a button, `0 16px 48px rgb(0 0 0 / 8%)` for a pop-up. The demo shows all three.
- On a dark page a black shadow does not show. Make the card lighter than the page instead (`#2b2b31` on `#111113` in the demo). The two checkboxes show this.
- 8% is a good start, not a law: a coloured or busy page can need a little more. Use the sliders to find it.
- `build.py` is the script that wrote the reel (and copies `shadow.src.html` to `shadow.html`); it expects the reel's project folder, so read it rather than running it here.
