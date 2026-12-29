# UI in a launch film

Merged from the base skill, mapped to this engine. The interface is
evidence, not decoration. Each UI scene proves one claim with one control.

- Real screenshot or real layers first: `s.pic()` on a true crop.
  Invented dashboard is forbidden. Demo product: label demo, build only
  the screens the film shows, with the product's real words.
  `composer`, `steps`, `window`, `chip` in `engine/shots.py` draw a
  clearly labelled demo when no screenshot exists.
- Crop to the proving control. Button, field, row, toggle. Large, front,
  legible at phone size, resting 28-62% of frame width. Edge-on is a
  failed frame; tilt `ry` 8-14 degrees at most, easing flat while read.
- Pointer is the thread. `pointer()` travels an eased arc (`path()`),
  waits, clicks, and the click causes the next scene. `press()` is the
  button's answer. One pointer action per scene; it leaves after acting
  and returns only for the final button.
- One action per scene. Rows land one by one (`steps` gap 0.24-0.32 s),
  ticks draw after the row lands. A counter counts to a true number only.
- Type in UI is product type. Headline type is film type. Never mix the
  two systems inside one frame.
- Annotate every reference screenshot before use: take type from here,
  spacing from there, mood from that. Unannotated means guessed.
- Crop test before committing: render the crop at final size
  (`mo.py sheet --at T`), read it at arm's length, then build around it.
- Resting frame check is `mo.py check`: subject scale by scene kind,
  text margins inside 5%, collisions, smallest text at least 1.9% of
  frame height. A UI block that fails any of these is not ready to animate.
