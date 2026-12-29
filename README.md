# saas-launch-director

A motion design skill for SaaS launch videos. An agent reads `SKILL.md`,
picks one of eight measured templates (or mixes them, or builds from
scratch), writes the film as code, and renders it with the included
engine: real depth planes, camera, motion blur, footage in 3D, coded
effects and music bed, and gates that measure the result and can fail it.

## Install

Copy this folder into your agent's skills directory. Needs ffmpeg and:

```
pip install -r requirements.txt
```

Linux also needs libEGL. Fonts, props, example footage and the starter
test films are binary and ship in the release ZIP; fetch them in place:

```
bash fetch_binaries.sh
```

## Use

Tell the agent the product, the one true sentence, and the length.
It stops at three gates for your approval: 5 s teaser, full preview, pack.

Start from a template by copying a starter:

```
python3 engine/mo.py check  starters/07-workly/film.py
python3 engine/mo.py sheet  starters/07-workly/film.py
python3 engine/mo.py render starters/07-workly/film.py --scale 0.5 --name starter
python3 engine/mo.py pack   examples/chatgpt63/film.py
```

## Contents

- `SKILL.md` the work order, `STATUS.md` what is proven and what is not
- `engine/` renderer, shots, sound, media fetch, gates, AE pack
- `references/` synthesis, UI rules, gates, eight template sheets
- `starters/` one runnable 5 s film per template, all gates passing
- `examples/chatgpt63/` a complete 29.7 s test film, 23/23 gates
- `fonts/`, `props/` type and material objects the films use

Example footage credits are in `examples/chatgpt63/assets/LICENCES.json`.
