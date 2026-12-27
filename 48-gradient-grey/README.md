# 48 · Your gradient has a grey middle.

The demo for the reel: open [`gradient-grey.html`](gradient-grey.html) in any browser. Press **Before** / **After**.

```css
.hero {
  background: linear-gradient(
    90deg in oklch,
    #2f6bff, #ffd60a);
}
```

By default a gradient mixes in sRGB, so near-opposite colours meet in grey. in oklch keeps the colours bright; it works in Chrome and Edge 111+, Safari 16.2+ and Firefox 127+, and older browsers drop the whole line, so put a plain gradient line before it as a fallback.

`reel.py` is the config the reel was built from (the builder is in [`kit/`](../kit)).
