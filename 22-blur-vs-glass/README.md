# 22 · Left: CSS blur. Right: real glass.

Open `compare.html` in Chrome or Edge. Drag the slider, switch the background.

The two halves are the same card. One line is different:

```css
.blur { backdrop-filter: blur(9px); }    /* left: smears what is behind */
.lens { backdrop-filter: url(#lens); }   /* right: bends what is behind */
```

`#lens` is an SVG filter: one `feImage` (the lens map) + one `feDisplacementMap`.

- `url()` inside `backdrop-filter` works in Chrome and Edge. Other browsers show the right half as plain see-through.
- The lens map is sized to the card (350 x 220). Change the card size and you need a new map: `lens_map()` in `build.py` makes it (Python, numpy + Pillow).
- `build.py` is the script that wrote both this demo and the reel; it expects the reel's project folder, so read it for the map code rather than running it here.

## Photos
`bg/city.jpg` (cropped) is [Pexels photo 1510610](https://www.pexels.com/photo/dark-alley-1510610/) by Aleksandar Pasaric; `bg/pool.jpg` is [Pexels photo 19364000](https://www.pexels.com/photo/water-in-pool-19364000/) by Jonathan Goncalves. They are under the [Pexels licence](https://www.pexels.com/license/), not this repo's MIT licence.
