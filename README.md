# news-image-20261128 — One Day, The Whole World

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/Sinmimm/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/Sinmimm/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

One 1024×1024 newspaper front page summing up Saturday 28 November 2026:
**50 stories, 11 regions, 24 fields** — every one happened or was first
reported that Saturday (UTC).

What's on the page:

- Masthead + sub-headline (drones 1,246 · Taiwan split 11–10 · Victoria turns)
- BY REGION strip (11 regions) and BY FIELD strip (24 fields), both tallied
  from the 50 stories
- SATURDAY IN UTC — six timed events, all with verified times
- 4 hero panels + 11 grid panels, each with a drawn flat-vector scene, a
  trust label (OFFICIAL / REPORTED / ON RECORD / CLAIM) and a named source
- THE DAY IN NUMBERS — 7 verified figures (1,246 drones · 10 of 22 DPP
  posts · 50 of 88 Victoria seats · 10 dead in Kunar · 7.7 Flores quake ·
  305.31 Malinin points · $22.4bn Donghae campus)
- ALSO ON SATURDAY — 35 more numbered briefs (16–50)
- WHERE IT HAPPENED — hand-drawn world map with numbered pins 1–15
- DATE CHECK — big stories deliberately left out (wrong date: Spain's vote,
  Nations final, SpaceX USSF-380, OPEC+, Gaza MSF strike, Bundestag budget…)
- Footer: HOW SURE legend + sources. All scenes drawn, no photos.

## Run

```sh
python3 compose_frontpage.py   # draws entry.png (1024x1024, ~220 KB)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py   # copies it to out/
```

Deterministic: stdlib + Pillow only, no network, no clock, no randomness —
repeated runs produce byte-identical PNGs.

## Licence

MIT — see LICENSE.
