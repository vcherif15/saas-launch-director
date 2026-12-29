# Gates and fix passes

Merged from the base skill. Every gate measures; limits print beside the
measurement. Code: `engine/gates.py`. `mo.py selftest` proves the gates
can fail: a deliberately bad film must fail 17 checks.

## Storyboard gate
- `beats.md` from the reference, or three openings with the generic struck
- one true sentence, thread chain, scene table with durations
- `mo.py sheet` inspected full size, neighbours differ, weakest scene
  replaced, not polished
- `mo.py cuts` inspected, something carries over, no empty run over 3 frames
- `mo.py check` geometry: subject scale by kind, one too-big moment,
  text margins, collisions, smallest text, depth planes and blur spread,
  scenes with a picture, read time, words per line, banned wording,
  scene rhythm, transition variety, something crosses the cut.
  Zero fails, or each fail is a named decision

## Audio gate
- sound preview approved before generation
- material named per scene, every cue named on its layer, air only when
  something travels, one kind at most 40% of cues
- loudness -16 to -13 LUFS, true peak at most -1 dBTP, voice at least
  8 dB above the bed, music rights stated, coded bed labelled coded

## Teaser gate, 5 s
- best scene plus one change of scene, not the first five seconds
- render throughput measured before promising preview time
- send teaser, sheet, brief. Stop. Never self-approve

## Preview gate
- user words applied to the whole film, sheet and cuts again, two rounds
- picture gates on the rendered file: longest freeze, longest empty run,
  navy/purple share, neighbours too alike
- named fix passes done: layout, stagger, camera, crops, depth, sound sync
- one fresh reviewer once, findings fixed or listed honestly

## Pack gate
- preview approved in the user's words
- `mo.py pack` After Effects hand-off: layer PNGs, baked 3D keyframes,
  stems, `build.jsx`, zipped
- ZIP with run instructions, untested list stated, stand-in is not
  After Effects until a human has opened it there
