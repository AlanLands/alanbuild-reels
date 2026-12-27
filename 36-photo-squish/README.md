# 36 · Your photo is squished.

The demo for the reel: open [`photo-squish.html`](photo-squish.html) in any browser. Press **Before** / **After**.

```css
.profile img {
  object-fit: cover;
}
```

cover crops what does not fit, here the left and right ends of the photo. If it cuts off something important, move the crop with object-position, or use contain to show the whole photo with empty bands. Works in all current browsers; Internet Explorer never supported it.

`reel.py` is the config the reel was built from (the builder is in [`kit/`](../kit)).
