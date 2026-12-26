# 29 · Your headline has one lonely word.

The demo for the reel: open [`headline-balance.html`](headline-balance.html) in any browser. Press **Before** / **After**.

```css
h1, h2, h3 {
  text-wrap: balance;
}
```

Works in Chrome and Edge 114+, Firefox 121+ and Safari 17.5+; older browsers ignore the line and wrap as before. Chrome balances at most 6 lines (Firefox 10), so use it on headlines, not on paragraphs.

`reel.py` is the config the reel was built from (the builder is in [`kit/`](../kit)).
