# 25 · Play button

Open `play.html` in any browser. Tick the fix (or click the play button), move the size slider, and read the three numbers under it.

A play triangle whose box is centred in a round button looks pushed to the left. In a 192px button with a 72px wide triangle the box has 60px on each side, but the tip is 60px from the circle's edge and the two back corners only 41px. A triangle balances one third of the way in from its flat side, and the box's centre is one half of the way in. The difference is one sixth of the width, so the fix is one line:

```css
.play { display: grid; place-items: center; border-radius: 50%; }
.play svg { translate: calc(100% / 6); }   /* move the triangle right by 1/6 of its width */
```

After it, all three corners are 48px from the edge.

- `100%` in `translate` is the element's own box. Crop the SVG to the triangle (`viewBox="0 0 72 83"`), or the move is too big: the same triangle in a 120px wide box moves 20px instead of 12px. The second checkbox in the demo shows this.
- Other directions: `translate: calc(100% / -6)` for a triangle that points left, `translate: 0 calc(100% / 6)` for one that points down.
- One sixth is exact for a sharp triangle. Rounded corners need a little less: for an equilateral triangle with corner radius `r`, cropped to its rounded shape, it is `calc((100% - 2 * r) / 6)`. This one is worked out on paper, the demo does not show it.
- `build.py` is the script that wrote the reel (and copies `play.src.html` to `play.html`); it expects the reel's project folder, so read it rather than running it here.
