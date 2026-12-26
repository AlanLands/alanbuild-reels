# 30 · Your pill button is an egg.

The demo for the reel: open [`pill-egg.html`](pill-egg.html) in any browser. Press **Before** / **After**.

```css
.btn {
  border-radius: 999px;
}
```

999px is more than half the height of any normal button, so the browser cuts it down to exactly half the height. Keep 50% for squares that should be circles, like avatars.

`reel.py` is the config the reel was built from (the builder is in [`kit/`](../kit)).
