# 60 · Your lines are too long.

The demo for the reel: open [`measure.html`](measure.html) in any browser. Press **Before** / **After**, or move the slider.

```css
p {
  max-width: 60ch;
}
```

1ch is the width of the 0 character, and most letters are narrower, so 60ch holds about 80 letters of this text. Values around 60ch to 70ch are a common choice for body text; headlines and short labels do not need it.

`reel.py` is the config the reel was built from (the builder is in [`kit/`](../kit)).
