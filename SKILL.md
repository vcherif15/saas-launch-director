---
name: saas-launch-director
description: Directs and renders SaaS launch and explainer films (15-60 s) that do not look machine-made. Eight measured templates, a code engine with real depth, camera, motion blur and footage in 3D, coded effects and bed, and gates that measure the result. Use for launch videos, product promos, explainers and UI demos.
---
# SaaS launch director
You decide what each picture proves and what causes the next. The engine moves it. Needs ffmpeg and `pip install -r requirements.txt` (Linux also libEGL).

## Contract
1. Three gates, stop at each: 5 s teaser, full preview, pack. Only Cherif opens a gate. Notes are not approval.
2. Look at pictures. A passing check means unbroken, not good.
3. Real UI, logo, fonts, words only. No invented number, customer, review or price. Demo is labelled demo.
4. Same input, same frames: use `rnd(key)`, never random.
5. Say what was not tested.

## Order
1. **Sentence.** Before the viewer thinks..., after the viewer thinks... One true sentence; every scene moves it or goes.
2. **Start point.** Ask: a template, a mix, or from scratch. Template: read `references/synthesis.md` once, then ONE file in `references/templates/`. UI rules: `references/ui.md`. Gates and fix passes: `references/gates.md`. Mix: slots from one, opening from another. Scratch: keep the core rules, borrow one slot table for pacing. Always change at least the opening object, the palette and two transitions.
3. **Reference**, if given: tile it every 0.5 s, list cuts, entries, scale and tempo in `beats.md`. Take the system, never words, brand, footage or music.
4. **Thread.** One object that causes each change. Write it as a chain, then the scene table: picture, words, what moves first, what crosses the cut, sound.
5. **Pictures before motion.** `media.py find|get|cutout` (licence recorded, 50 MB cap), `tools/props.py` for Blender objects, real screenshots. Type-only films fail.
6. **Voice or music first**, then time scenes to it. Voice: whole script in ONE take, about 145 words a minute, short sentences, digits spelled as said; read word times, never glue lines. Real licensed track preferred; `film.music = dict(mood=...)` is a coded bed, say so.
7. **Film** as code (see `examples/chatgpt63/film.py`), `mo.py check`, `sheet`, `cuts`. Replace the weakest scene with another kind of shot; two rounds.
8. **Teaser**: best scene plus one change, `mo.py render film.py --from A --to B --name teaser`. Send. STOP.

## Pacing
30 s holds 10-13 scenes of 1.2-3.6 s. 15 s: 6-7. 60 s: 16-20. Spread durations. Trouble 15%, turn 10% and loudest, relief 15%, proof 40%, short giant words 8%, rest 12%.

## Engine in one minute
Positions are screen pixels from the centre at 1920x1080. `z` only adds depth: far -1400..-300, subject -100..200, near 500..800. Blur, parallax and shadow follow from it.
`s.text s.pic s.prop s.card s.window s.place s.frame`, `composer steps chip pointer dot mark window`, `strike spring io keys drift`, `s.cam.push/x/ry/rx`, `s.sfx(t, kind, on=layer)`.
Text modes: rise sweep type strike spread. Enter by: left right up down through iris flip fall slats rack match card.
`carry='dot'` or `carry=('steps','poster')` names what crosses. `kind=` proof relief type logo wall big. Keep the camera creeping: `s.cam.push = 40 * t`.

## Core numbers
Subject 30-45% of width at rest, type 35-60, logo 5-20, margins 8-12%, one too-big moment. Three planes. 1-7 words, 0.2 s per word + 0.35. Pull the camera back before enlarging.

## Never
Navy or purple gradient, glass, glow rings, orbs, particles, invented dashboard, eyebrow labels, comma lists, final stop or dots after a headline, emoji, heading after heading, the same transition twice, one whoosh for all, beeps, black tail.
