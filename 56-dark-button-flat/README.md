# 56 · Your dark button looks flat.

The demo for the reel: open [`dark-button-flat.html`](dark-button-flat.html) in any browser. Press **Before** / **After**, or move the slider.

```css
.btn {
  box-shadow: inset 0 1px 0
    rgb(255 255 255 / 25%);
}
```

15% to 25% white works on most dark buttons. On a light button a white line does almost nothing: use a slightly darker bottom line instead. Inset box-shadow works in every current browser.

`reel.py` is the config the reel was built from (the builder is in [`kit/`](../kit)).
