# Sunday 29 November 2026 — The World in One Day

[![rank](https://make.fun/bounty/news-image-20261129/rank/akbare12/news-29-b7.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/bounty/news-image-20261129/reward/akbare12/news-29-b7.svg)](https://make.fun/bounty/news-image-20261129)
[![bounty](https://make.fun/bounty/news-image-20261129/badge/akbare12/news-29-b7.svg)](https://make.fun/bounty/news-image-20261129)

One image that sums up Sunday 29 November 2026: 43 stories across 12
regions, 13 of them drawn as picture cards with mini-scenes, the other 30
as one-line briefs with their sources.

## The day at a glance

- **Spain swings right** — PP + UPN + Vox take 186 of 350 seats; Sánchez concedes after 8 years in power.
- **Hormuz** — Iran's Guards say 3 tankers hit mines (claim, not verified: the US says the main lanes are clear).
- **Crete** — 2,027 migrant arrivals in one day, the most this year.
- **Kyiv** — Zelensky offers a ceasefire on the current front line.
- **Shenzhou-23** lands with Pakistan's first astronaut after 189 days in orbit.
- **Bern** — Swiss voters ease limits on arms exports, 54.3% yes.

## Layout

A navy KPI strip of six big numbers sits directly under the masthead, above
a dense three-card hero row (Spain wide, Hormuz, Crete). Cards 4–13 follow
in two rows of five. The world map sits bottom-right beside the red-bordered
DATE CHECK, which keeps Saturday 28 November stories and Monday 30 November's
Duterte trial out of the day's news. Every card carries a badge — OFFICIAL,
CONFIRMED, REPORTED or CLAIM — and one-sided numbers are labelled CLAIM.

## How it runs

`draw.py` (Pillow, build time only) renders `entry.png` at 1024×1024.
`main.py` is standard library only and copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png`, so it runs in the grader's stdlib-only
sandbox with no network. The render is deterministic: running `draw.py`
twice produces byte-identical output.

Verified locally: `entry.png` is 1024×1024, under 1 MiB, and `main.py`
was checked from a different working directory with `MAKEFUN_OUTPUT_DIR`
pointing at an empty folder, plus a stdlib-only venv without Pillow.

## License

MIT — see LICENSE.
