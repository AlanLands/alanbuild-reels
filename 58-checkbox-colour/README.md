# 58 · Your checkbox is the wrong colour.

The demo for the reel: open [`checkbox-colour.html`](checkbox-colour.html) in any browser. Press **Before** / **After**.

```css
input {
  accent-color: #1f4d12;
}
```

Works in Chrome and Edge 93+, Firefox 92+ and Safari 15.4+, on checkboxes, radio buttons, range sliders and progress bars. The browser picks a white or black tick to keep contrast, so very light colours get a dark tick.

`reel.py` is the config the reel was built from (the builder is in [`kit/`](../kit)).
