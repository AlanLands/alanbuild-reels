# 46 · Gray text on color looks dead.

The demo for the reel: open [`grey-on-colour.html`](grey-on-colour.html) in any browser. Press **Before** / **After**.

```css
.plan .mu {
  color: rgb(255 255 255 / 70%);
}
```

On this green, #8a8a8a has a contrast of about 1.9:1; white at 70% has about 4.1:1. On light or very pale colors use a dark text with opacity instead, and check the contrast for small text.

`reel.py` is the config the reel was built from (the builder is in [`kit/`](../kit)).
