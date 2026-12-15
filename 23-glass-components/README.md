# 23 · 8 liquid glass components

Open `components.html` in Chrome or Edge and click each one: button, switch, slider, tabs, card, search bar, toast, dock.

Every component is plain HTML + CSS, moved by one number (`--p`). The glass is one line:

```css
.lens { backdrop-filter: url(#l-pill); }   /* bends what is behind, not a blur */
```

`#l-pill` (and `#l-dot`, `#l-tab`, `#l-card`, `#l-dock`) are SVG filters: one `feImage` (the lens map) + one `feDisplacementMap`.

- `url()` inside `backdrop-filter` works in Chrome and Edge. Other browsers show see-through glass without the bend.
- Each lens map is sized to its component. Change a size and you need a new map: `lens_map()` in `build.py` makes it (Python, numpy + Pillow).
- The 4 lines of JavaScript at the bottom only step `--p` when you click or press Enter.
- `build.py` is the script that wrote both this demo and the reel; it expects the reel's project folder, so read it for the map code rather than running it here.
