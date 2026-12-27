# 37 · Your tags are touching.

The demo for the reel: open [`tags-gap.html`](tags-gap.html) in any browser. Press **Before** / **After**, or move the slider.

```css
.tags {
  gap: 8px;
}
```

gap needs a flex or grid parent (here display: flex with flex-wrap: wrap); on plain inline tags it does nothing. 8px suits small tags, bigger tags can take 12px. Flex gap works in Chrome 84+, Firefox 63+ and Safari 14.1+.

`reel.py` is the config the reel was built from (the builder is in [`kit/`](../kit)).
