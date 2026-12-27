# 38 · Your text is too black.

The demo for the reel: open [`text-black.html`](text-black.html) in any browser. Press **Before** / **After**, or move the slider.

```css
.note {
  color: hsl(0 0% 15%);
}
```

Black on white has a contrast of 21:1. hsl(0 0% 15%) on white is about 15:1, still far above the 7:1 that WCAG AAA asks for. Do not go much lighter for body text.

`reel.py` is the config the reel was built from (the builder is in [`kit/`](../kit)).
