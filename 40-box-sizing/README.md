# 40 · Your input sticks out of its card.

The demo for the reel: open [`box-sizing.html`](box-sizing.html) in any browser. Press **Before** / **After**.

```css
input {
  box-sizing: border-box;
}
```

Works in every browser. Most projects set it once for everything: *, *::before, *::after { box-sizing: border-box; }. If a fixed width was sized with content-box on purpose, it gets smaller by its padding and border, so check those after you add the line.

`reel.py` is the config the reel was built from (the builder is in [`kit/`](../kit)).
