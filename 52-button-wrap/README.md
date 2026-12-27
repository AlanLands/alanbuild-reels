# 52 · Your button text breaks in two.

The demo for the reel: open [`button-wrap.html`](button-wrap.html) in any browser. Press **Before** / **After**.

```css
.btn {
  white-space: nowrap;
}
```

nowrap keeps a short label on one line, so use it on buttons, tags and tabs, not on long text. In a flex row the button then takes the width it needs and its neighbour gets narrower; if the row is too narrow for both, let the buttons stack instead. Works in every browser.

`reel.py` is the config the reel was built from (the builder is in [`kit/`](../kit)).
