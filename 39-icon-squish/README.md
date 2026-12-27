# 39 · Your avatar gets squished.

The demo for the reel: open [`icon-squish.html`](icon-squish.html) in any browser. Press **Before** / **After**.

```css
.avatar {
  flex-shrink: 0;
}
```

Use flex-shrink: 0 on anything with a fixed size in a flex row (avatars, icons, checkboxes), not on the text, which is the part that should shrink. Without it the avatar shrinks to the width of its initials, so the exact width depends on the font: 28px in the reel, about 27px with the Mac system font. Works in every current browser.

`reel.py` is the config the reel was built from (the builder is in [`kit/`](../kit)).
