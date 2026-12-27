# 47 · Your inputs are too small to tap.

The demo for the reel: open [`input-height.html`](input-height.html) in any browser. Press **Before** / **After**, or move the slider.

```css
input, button {
  min-height: 44px;
}
```

44px is a common minimum touch target in mobile design guidelines; WCAG 2.2 asks for at least 24px. min-height lets the field grow if the text is bigger, unlike a fixed height.

`reel.py` is the config the reel was built from (the builder is in [`kit/`](../kit)).
