# 24 · Nested corners

Open `corners.html` in any browser. Move the two sliders, tick the fix, and read the gap under the card.

When a card and the thing inside it use the same radius, the gap between them is uneven: with a 32px radius and 12px padding it is 12px on the sides and 17px in the corner. The fix is one line:

```css
.card { --r: 32px; --p: 12px; padding: var(--p); border-radius: var(--r); }
.card > * { border-radius: calc(var(--r) - var(--p)); }   /* inner = outer - padding */
```

Both corners then share one centre, so the gap is 12px all the way round.

- When the padding is bigger than the radius, `calc()` goes below zero and the browser uses 0 (sharp corners). Keep a small radius with `max(8px, calc(var(--r) - var(--p)))`.
- A border on the card counts too: subtract its width as well.
- A radius is never bigger than half the element's short side, so a very short child can still look off.
- `build.py` is the script that wrote the reel (and copies `corners.src.html` to `corners.html`); it expects the reel's project folder, so read it rather than running it here.
