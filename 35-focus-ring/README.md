# 35 · Your focus ring is stuck to the button.

The demo for the reel: open [`focus-ring.html`](focus-ring.html) in any browser. Press **Before** / **After**, or move the slider.

```css
button:focus-visible {
  outline-offset: 3px;
}
```

3px is a good start: 2px to 4px all work. The gap shows what is behind the button, so the ring still needs contrast with that background, and a parent with overflow: hidden can cut the ring off. outline-offset works in every current browser; before Safari 16.4 the ring has square corners.

`reel.py` is the config the reel was built from (the builder is in [`kit/`](../kit)).
