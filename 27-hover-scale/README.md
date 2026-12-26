# 27 · Your hover grows too much.

The demo for the reel: open [`hover-scale.html`](hover-scale.html) in any browser. Press **Before** / **After**, or move the slider.

```css
.card:hover {
  transform: scale(1.02);
}
```

1.02 to 1.03 is enough when cards sit close together; one big card with space around it can take more. In the demo one card is held in its hover state so you can compare.

`reel.py` is the config the reel was built from (the builder is in [`kit/`](../kit)).
