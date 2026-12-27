# 42 · Your table has double borders.

The demo for the reel: open [`table-borders.html`](table-borders.html) in any browser. Press **Before** / **After**.

```css
table {
  border-collapse: collapse;
}
```

Works in every browser. With collapse, border-spacing is ignored and border-radius on the table no longer rounds its border; if you need rounded corners, keep separate and set border-spacing: 0.

`reel.py` is the config the reel was built from (the builder is in [`kit/`](../kit)).
