# 32 · Your borders are too loud.

The demo for the reel: open [`border-loud.html`](border-loud.html) in any browser. Press **Before** / **After**, or move the slider.

```css
.setting {
  border: 1px solid rgb(0 0 0 / 10%);
}
```

10% black is for borders that only group things on a white or light page. A border people need to find a control, like a text input, needs 3:1 contrast, and on a dark page use white at 10-15% instead.

`reel.py` is the config the reel was built from (the builder is in [`kit/`](../kit)).
