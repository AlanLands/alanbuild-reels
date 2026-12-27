# 50 · Your small caps are cramped.

The demo for the reel: open [`caps-tracking.html`](caps-tracking.html) in any browser. Press **Before** / **After**, or move the slider.

```css
.label {
  letter-spacing: 0.08em;
}
```

Small uppercase labels (about 10-13px) need extra letter spacing, 0.05em to 0.1em; use em so it grows with the font. Do not add it to normal lowercase text or big headlines: those usually need 0 or less. Works in every browser.

`reel.py` is the config the reel was built from (the builder is in [`kit/`](../kit)).
