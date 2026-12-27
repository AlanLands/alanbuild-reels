# 57 · Your paragraph ends with one word.

The demo for the reel: open [`paragraph-pretty.html`](paragraph-pretty.html) in any browser. Press **Before** / **After**.

```css
p {
  text-wrap: pretty;
}
```

Works in Chrome and Edge 117+ and Safari 26; Firefox ignores the line and wraps as before. Use it on paragraphs and short text: it only changes the last few lines, so it costs almost nothing.

`reel.py` is the config the reel was built from (the builder is in [`kit/`](../kit)).
