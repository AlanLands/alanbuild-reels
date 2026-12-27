# 54 · Your price and label don't sit together.

The demo for the reel: open [`price-baseline.html`](price-baseline.html) in any browser. Press **Before** / **After**.

```css
.price {
  align-items: baseline;
}
```

align-items: baseline lines up the text baselines of the items in a flex row; it works in every current browser. If one item has no text (an icon), it uses the item's bottom edge, so give icons their own alignment.

`reel.py` is the config the reel was built from (the builder is in [`kit/`](../kit)).
