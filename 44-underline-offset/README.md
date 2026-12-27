# 44 · Your underline cuts the letters.

The demo for the reel: open [`underline-offset.html`](underline-offset.html) in any browser. Press **Before** / **After**, or move the slider.

```css
a {
  text-underline-offset: 4px;
}
```

The thicker the underline, the more offset it needs: about 4px for a 3px line at this size; you can also use em (0.15em) so it scales with the font. Works in Chrome and Edge 87+, Firefox 70+ and Safari 12.1+.

`reel.py` is the config the reel was built from (the builder is in [`kit/`](../kit)).
