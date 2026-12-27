# 51 · Your text on a photo is unreadable.

The demo for the reel: open [`text-on-photo.html`](text-on-photo.html) in any browser. Press **Before** / **After**, or move the slider.

```css
.shade {
  background: linear-gradient(
    transparent, rgb(0 0 0 / 65%));
}
```

65% black at the bottom suits light photos; on dark photos 40% is often enough. Keep the gradient only under the text so the top of the photo stays bright.

`reel.py` is the config the reel was built from (the builder is in [`kit/`](../kit)).
