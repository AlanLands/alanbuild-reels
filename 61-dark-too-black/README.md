# 61 · Your dark mode is too black.

The demo for the reel: open [`dark-too-black.html`](dark-too-black.html) in any browser. Press **Before** / **After**, or move the slider.

```css
.app {
  background: hsl(0 0% 8%);
}
```

8% light is close to the #121212 that Material Design uses for dark themes. Keep cards lighter than the page (here 15%) so they still stand out. hsl() works in every current browser.

`reel.py` is the config the reel was built from (the builder is in [`kit/`](../kit)).
