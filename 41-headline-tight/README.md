# 41 · Your big headline looks loose.

The demo for the reel: open [`headline-tight.html`](headline-tight.html) in any browser. Press **Before** / **After**, or move the slider.

```css
h1, h2 {
  letter-spacing: -0.03em;
}
```

-0.03em is a good start for big bold headlines (about 32px and up), not a law: check it with your own font. Leave body text at the default spacing. letter-spacing works in every browser.

`reel.py` is the config the reel was built from (the builder is in [`kit/`](../kit)).
