[![Competition](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![Rank](https://make.fun/badge/news-image-20261127/witty-owl-29/makefun-news-image-27nov/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![Reward](https://make.fun/badge/news-image-20261127/witty-owl-29/makefun-news-image-27nov/reward.svg)](https://make.fun/bounty/news-image-20261127)

# THE 27TH — The World in One Day

A dense newspaper front page summing up **Friday 27 November 2026** in one image:
50 real stories, 6 regions, one page. Built for
[make.fun's "Sum up 27 November's world news in one image" bounty](https://make.fun/bounty/news-image-20261127)
($100, 50 places).

## The front page

![THE 27TH — Friday 27 November 2026](entry.png)

**Identity:** ink-blue masthead, crimson + gold on warm paper — our own look,
distinct from the 26 November edition's forest-green.

**Inside the page:**
- **Masthead** — "THE 27TH", Friday 27 November 2026, 50 stories, 6 regions
- **Stats strip** — 960K without power · 65–65 hung parliament · €2T budget stalled ·
  31 killed in Cairo · 12,000 Ebola cases · $12.9B Black Friday online
- **The Day in UTC** — the day's timeline, 00:26 to 12:00 UTC
- **3 lead stories** — EU summit ends with no deal · drone kills 2 Italians in Kuwait ·
  storm darkens Thanksgiving
- **12 stories in pictures** — NZ hung parliament · Cairo tanker fire · Kim's nuclear push ·
  Ukraine hits Russian oil · Houthi strike on Saudi refinery · Australia curbs tech giants ·
  Gaza strikes · Black Friday opens · Seoul raises rates · tankers hit by mines ·
  UK calls up 100,000 reservists · FedEx jet off Miami runway
- **Where it happened** — world map with 8 numbered places
- **Also on Friday 27 November** — 35 more briefs, every one sourced

Every story was checked against live reporting on 27 November 2026
(Reuters, AP, KCNA, UN, Adobe, Bank of Korea, UK Govt, FAA and others).
Stories whose attribution is contested are marked **CLAIM**; the rest **REPORTED**.

## How it is built

- `draw.py` — renders `entry.png` (1024×1024) with PIL and real DejaVu fonts only
  (DejaVu Serif / DejaVu Sans). No hand-drawn stroke fonts: every letter is a real
  font glyph, so the small print stays legible.
- `main.ts` — the entry program. It copies `entry.png` to `/output/entry.png`
  (or `$MAKEFUN_OUTPUT_DIR`). It never deletes the output directory itself, so it
  runs cleanly where the grader mounts an empty directory at `/output`.
  Run it twice and the bytes are identical.

```sh
python3 draw.py            # renders entry.png (162,626 bytes)
MAKEFUN_OUTPUT_DIR=out node main.ts   # copies entry.png to out/entry.png
```

## Licence

MIT — see [LICENSE](LICENSE).
