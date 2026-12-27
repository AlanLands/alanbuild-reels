# kit: the builder behind reels 27 onward

From reel 27 on, every reel has the same shape: one real component, a before/after divider, a close-up of the problem,
the fix, a wall of variants, the line of CSS, and the ask. So the reels are no longer written by hand. Each reel is one
config file, `reel.py` in its folder, and `kit.py` turns it into:

- `index.html`: the reel itself (a HyperFrames composition with one paused GSAP timeline), and
- `<slug>.html`: the demo page in the reel's folder (Before / After buttons, a slider for each number, the line of CSS).

From reel 32 on, `styles.py` picks one of 4 looks for each reel (studio, dark, pair, blueprint) and one of 6 colour sets,
so two reels in a row never look the same. The camera also cuts more: a second close-up, a second angle on the wall.

`reel.css` is the stylesheet of the reel's frame (titles, labels, chips, caption pill, code card).

## What a `reel.py` holds

- `css` + `html`: the component, real CSS at 1x. The reel shows it enlarged with CSS `zoom`.
- `vars` (one or two numbers that really change, as CSS custom properties) or `swap` (one keyword or rule that changes).
- `script`: the 7 voice lines. Markers such as `{fix}` or `{v1}` stand before the word where a picture change happens,
  so the pictures follow the voice.
- `code`: the line of CSS shown on the code card, and `check`: the computed property the demo's self-test compares
  before and after (open the demo with `?selftest` to see it).

## What is not in this repo

The voice take, the music, the sound effects and the San Francisco font are not here (they are not mine to share), and
neither are the QA scripts. So `kit.py` shows how a reel is put together, but it will not run end to end from this repo alone.
