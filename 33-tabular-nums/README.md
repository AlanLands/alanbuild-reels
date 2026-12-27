# 33 · Your prices don't line up.

The demo for the reel: open [`tabular-nums.html`](tabular-nums.html) in any browser. Press **Before** / **After**.

```css
.price {
  font-variant-numeric: tabular-nums;
}
```

Use it on prices, tables, timers and counters, not in running text; it works in every current browser (Baseline since January 2020). It only changes fonts that have narrow digits by default and also tabular ones, like the Apple system font this demo uses on a Mac or iPhone: Arial, Helvetica and Verdana digits are already equal width and Georgia has no tabular digits, so nothing changes there.

`reel.py` is the config the reel was built from (the builder is in [`kit/`](../kit)).
