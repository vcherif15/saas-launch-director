# Starter tests: one 5 s film per template

Each folder is a complete runnable film, not a sketch: three scenes that
carry the template's signature (opening, proof, turn or name), demo
product, demo data, coded bed in the template's mood, effects named on
their layers. They pass `mo.py check` and render through the full gates.

```
python3 engine/mo.py check  starters/07-workly/film.py
python3 engine/mo.py sheet  starters/07-workly/film.py
python3 engine/mo.py render starters/07-workly/film.py --scale 0.5 --name starter
```

Start a real film by copying the folder, then change the words, palette
and pictures. Keep the slot timings, subject sizes and carry-overs until
the gates pass; then stretch the slots to the template's full length
(`references/templates/NN-*.md`) and add the remaining scenes.

| Starter | Signature shown in 5 s |
|---|---|
| 01-langease | place hook, shrink-to-card reveal, composer proof |
| 02-wmp | tiny claims, giant name, module screen on the beat |
| 03-period | typed line, still wave around the dot, dot becomes name |
| 04-numtera | pain cards in three planes, stop, approve once |
| 05-skedul | giant question word, ask, plan rows land |
| 06-apple-christmas-3d | call with corner props, three beat swaps, name |
| 07-workly | message pile-up, question, folder carried in |
| 08-peko | giant word shrinks, chip sprawl, dot opens the name |

Pictures and props are the example's licensed assets (see
`examples/chatgpt63/assets/LICENCES.json`); replace them with the
product's own before anything ships.
