# 55 · Your grid is suffocating.

The demo for the reel: open [`grid-gap.html`](grid-gap.html) in any browser. Press **Before** / **After**, or move the slider.

```css
.grid {
  gap: 16px;
}
```

gap sets the space between rows and columns of a grid (or flex) container, never on the outer edge. 16px suits photo tiles this size; small thumbnails can take 8px. Grid gap works in every current browser.

`reel.py` is the config the reel was built from (the builder is in [`kit/`](../kit)).
