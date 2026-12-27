# 49 · Your labels float between fields.

The demo for the reel: open [`labels-float.html`](labels-float.html) in any browser. Press **Before** / **After**, or move the slider.

```css
label {
  margin-bottom: 4px;
}
```

Keep the space under a label much smaller than the space between fields: about 4px under the label, 16px or more between fields. If both are about the same, the label looks like it could belong to either input.

`reel.py` is the config the reel was built from (the builder is in [`kit/`](../kit)).
