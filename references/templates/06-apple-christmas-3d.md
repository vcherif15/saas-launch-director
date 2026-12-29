# 06-apple-christmas-3d · Orbiting Gift Shelf
**Use** for product-led or assistant launches that need premium space: the depth, camera and material system. **Not** as a feature explainer.
**Inputs** one ask, 3 outputs as real crops or renders, 3 props in contrasting materials (`tools/props.py`), one claim where one character flips, mark, track at 75/150 BPM.
**Length** 15 to 18 s.

| Slot | s | Purpose | Carries out |
|---|---|---|---|
| call | 2-2.4 | object + ask, tokens orbit | tokens |
| tunnel | 2.8-3.4 | through the tokens, the ask types | prompt |
| studio | 0.6-0.9 | whip out, props drop in | props |
| swap 1-3 | 1.6 each | outputs swap on the beat, card changes side | props stay |
| claim | 1.6-1.9 | fold to white, one glyph flips | glyph |
| shelf | 2-2.4 | everything lines up on one floor, pull back | floor line |
| name | 1.3-1.8 | iris to the mark, hold 1.2 max | end |

**Composition** neutral 85-90% of pixels, objects carry all colour. Subject 35-55%; near props 25-35% of height, cropped by corners; card on the diagonal opposite the largest prop. Shelf 85% wide with 45% headroom: the too-big moment. Mark 8%.
**Depth** near props z 700-950, blur 6-10; subject z 0-150; card z 260; ground neutral, light upper left. Contact shadow on the floor. Parallax near 1.5-2x.
**Camera** call pushes 28:34 over 2.3 s; tunnel dollies and rolls to 15 degrees; swaps orbit 20-30 degrees per 1.6 s; shelf pulls back then holds 0.9 s, still drifting 3 px.
**Transitions** through, whip (left 0.25), match on props, fall, up, iris. Swaps are not cuts.
**Type and UI** ask 90 px; claim 96. Two UI pieces only: ask and result card. No pointer.
**Sound** 75 BPM, front-loaded then settling. `swell` on the call, `pop` cluster on tokens, bed alone in the tunnel, one landing per swap by material (`wood`, `cloth`, `glass`), `tick` on the glyph, `chord` on the mark.
**Gates** neutral pixels >= 80%; 2+ props with z >= 600 in studio slots; swaps every 2 beats +- 80 ms; card text matches the object on screen (check by eye, the reference failed it).
**Do not copy** Apple products, cards, hand and phone, festive props, the wording.
