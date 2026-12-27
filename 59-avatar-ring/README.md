# 59 · Your avatars blend together.

The demo for the reel: open [`avatar-ring.html`](avatar-ring.html) in any browser. Press **Before** / **After**, or move the slider.

```css
.avatar {
  box-shadow: 0 0 0 3px #fff;
}
```

Use the colour of the surface behind the stack for the ring (white on a white card), so it reads as a gap, not a border. box-shadow does not change the layout, so the stack keeps its size.

`reel.py` is the config the reel was built from (the builder is in [`kit/`](../kit)).
