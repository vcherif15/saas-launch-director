# Status: finished, 2026-12-29

Works: engine (camera, three depth planes, distance blur and shadow,
motion blur, real footage in 3D), sheet, cuts, measured gates, sound
mix, self-test (17 checks fail the bad film as they should), media
fetch with licence ledger and 50 MB cap, After Effects pack.

Test film `examples/chatgpt63/film.py`: 29.7 s, 13 scenes, rendered
1920x1080/30. All 23 gates pass. The three defects named in the previous
status are fixed: scenes 1-2 no longer read alike (warm paper ground and
near prop in scene 2, neighbours gate ok), first tab window and headline
arrive with the cut instead of a near-empty frame, wall cards moved off
the title. Teaser is now the best scene plus one change (14.9-19.9 s:
poster/menu/reel travel, then the 1902 flip), not the first five seconds.
In that excerpt alone the sound-variety gate fails on concentrated key
cues; the full film passes.

Starters: `starters/` holds one runnable 5 s film per template with its
code, sheet and rendered test at half scale. All eight pass all 22 gates
that apply without voice. See `starters/README.md`.

References: base `ui.md` and `gates.md` merged and mapped to this
engine; `synthesis.md` written. Licence ledger now names the files the
example actually uses.

After Effects: `mo.py pack` run. 13 comps, 69 layer PNGs, 2,732 baked
3D keyframes, stems, `build.jsx` parses as JavaScript and every
referenced PNG exists. Still never opened in After Effects itself.

Sound: measured, not listened to. Mix -14.8 LUFS, -1.0 dBTP, voice
8.9 dB above the bed, 61 cues each named on its layer. Voice file
25.1 s, natural pauses 0.39-0.59 s, peak -2.3 dB. Waveform and
spectrogram inspected: dynamics and breaks present, no constant tones.
Voice is synthetic, music is the coded bed, not a licensed track.
Font is Inter Tight, not OpenAI's; the composer is redrawn, not a
screenshot. Those are input limits, stated, not hidden.

Render note: a full render on a small machine took about 16 minutes and
one chunk range had to be re-rendered after the frame cache in /tmp was
reaped mid-render. Pre-warm `video()` caches before long renders, or
render in ranges with `--from/--to`.

Gates: run `mo.py check`, `mo.py sheet`, `mo.py cuts`, `mo.py render`;
limits print beside each measurement, code in `engine/gates.py`.
