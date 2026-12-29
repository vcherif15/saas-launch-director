# 01-langease · 30-Second Proof Demo
**Use** for one tool whose output fits one screen (convert, transcribe, summarise). **Not** for platforms with several modules, or when no true human or place picture exists (then open with 05's giant word).
**Inputs** person or place clip/photo with rights, 2 real UI crops, one list of true outputs (formats, languages), logo with a shape that can grow, true sentence, voice script of 75 words at most, music licence.
**Length** 28 to 32 s, 8 slots, about 3 s per spoken sentence.

| Slot | s | Purpose | Carries out |
|---|---|---|---|
| hook | 1.5-2.0 | person or place, outcome line word by word | the shot itself |
| reveal | 2.5-3.0 | the shot shrinks to a card in the product, outputs multiply | card row, pull-back |
| promise | 2.8-3.4 | typed line, the one number isolated (only if true) | caret |
| proof A | 6.5-7.8 | real place + UI card, one click | place |
| question | 2.0-2.8 | the only saturated field | colour drops away |
| proof B | 4.5-5.4 | person left, card right, push to card | card |
| range | 3.0-3.7 | list steps, output word swaps | selector |
| name | 2.5-3.0 | selector grows, becomes the mark | hold 1.2 max |

**Composition** centre axis; proof splits 40 person / 35 card. Card rests 35-60% wide (reference went to 78-85: too big). Side margins 11%. Title slots 85% empty. Too-big moment: the hook, person at 90% of height.
**Depth** far: real workplace, `place()` blur 22-28 px, z -1400. Mid: UI card, sharp, lift 140-180. Near: caption chip or card edge, z 450-650. Parallax 0.55 / 1 / 1.4.
**Camera** pull-back 100% to 18-25% card width over 2.4-2.7 s; proof push 78:85 ratio over 3 s (`cam.push` +130); still while the pointer acts.
**Transitions** card (zoom-out reveal), rack to caret, left, iris on the question (0.3 s), up, rack, match on the mark. None twice.
**Type and UI** promise 90-110 px; hook line 80. Entries: rise, type, strike, sweep, never the same twice running. 1-7 words. One proving control per screen, label readable at 1.9% of height. Pointer: arrives, waits 0.15 s, clicks on the spoken verb.
**Sound** light bed 118-124 BPM, low under voice, no drop, lifts at proof A. `card` per output (4, all different), `key` while typing, `air` for the panel, `click` on the control, `thump` on the question, `tick` per range step, `glass` on the mark.
**Gates** proof card 28-62%; hook shot present inside the reveal card (`frame()`); voice words <= 75; one `click` per proof; entries differ between neighbouring lines.
**Do not copy** the man in the red chair, blue gradient field, sparkle, greeting list, "30 seconds" unless true.
