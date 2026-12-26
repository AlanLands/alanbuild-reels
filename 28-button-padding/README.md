# 28 · Your button is too cramped.

The demo for the reel: open [`button-padding.html`](button-padding.html) in any browser. Press **Before** / **After**, or move the sliders.

```css
.btn {
  padding: 12px 24px;
}
```

12px 24px is a good start for 16px text, not a law. Keep the sides at 2 times the top when you change the size. A full-width button gets its width from the layout, so there the side padding does not show.

`reel.py` is the config the reel was built from (the builder is in [`kit/`](../kit)).
