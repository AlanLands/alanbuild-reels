# 34 · There is a gap under your image.

The demo for the reel: open [`image-gap.html`](image-gap.html) in any browser. Press **Before** / **After**.

```css
img {
  display: block;
}
```

An inline image sits on the text baseline, and the space under the baseline shows as a gap. Its size depends on the font, the font size and the line height: 6px here (16px text, line height 1.5). vertical-align: bottom also closes it; an image that is a flex or grid item never has it.

`reel.py` is the config the reel was built from (the builder is in [`kit/`](../kit)).
