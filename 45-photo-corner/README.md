# 45 · Your photo pokes out of the corner.

The demo for the reel: open [`photo-corner.html`](photo-corner.html) in any browser. Press **Before** / **After**.

```css
.pcard {
  overflow: hidden;
}
```

overflow: hidden also clips anything else that sticks out of the card, like a dropdown or a badge on the edge. If you need those, round the photo's own top corners instead (border-radius: 24px 24px 0 0). Works in all browsers.

`reel.py` is the config the reel was built from (the builder is in [`kit/`](../kit)).
