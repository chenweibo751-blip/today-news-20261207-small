# Today's News in One Image — Monday 7 December 2026

[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/chenweibo751-blip/today-news-20261207-small/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/chenweibo751-blip/today-news-20261207-small/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)

A pure-stdlib Python program that draws one newspaper-style front page
(1024×1024 PNG) summing up the world news of Monday 7 December 2026.

## Run

```sh
python3 -S main.py
```

Writes `/output/entry.png` (≤ 1 MiB, 1024×1024). No third-party packages,
no network, no external files: text is rendered with a tiny embedded 5×7
bitmap font and the PNG is encoded by hand with `zlib`.

## The page

Five stories, five regions, every story dated and sourced on its card:

1. **Lead — Doha Forum:** the US–Iran standoff dominates the 24th Doha
   Forum, 5–7 Dec 2026 (AP; Timesng).
2. **Pakistan — Reko Diq:** militants storm Barrick's copper-gold camp;
   9 dead, operations halted, 5–6 Dec 2026 (Reuters; CNN).
3. **China — Fujian tunnel fire:** a truck tyre fire traps a bus in the
   Jikeng Tunnel; 26 dead, 5–6 Dec 2026 (CCTV via AP; CGTN).
4. **Portugal — Azores floods:** flash floods on Sao Miguel; 102
   incidents, 13 injured, 5–6 Dec 2026 (Anadolu Agency; IPMA).
5. **Background — UK:** MI5 warns firms supplying Ukraine of Russian
   proxy sabotage, 24 Nov 2026, clearly labelled background
   (Al Jazeera; Breaking Defense).

Built in the small hours of Monday 7 December, the page sums up the
weekend's biggest stories carrying into Monday, each with its real date —
at 00:30 on Monday almost no Monday-dated news existed yet.

All scenes are flat illustrations drawn by this program. They are not
photographs and are not presented as photographs.

## Competition

[Today's News in One Image: sum up Monday 7 December 2026 in a single page](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
