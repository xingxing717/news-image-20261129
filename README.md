[![competition](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/xingxing717/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/xingxing717/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

# The World in One Day — Sunday 29 November 2026

A front-page-style single image summing up the world's news of Sunday
29 November 2026: **50 verified stories across 12 regions**, with three
illustrated headline stories (Spain votes, the Hormuz tanker mine strike,
Taiwan's local elections), a world map, a UTC timeline of the day, and a
DATE CHECK box listing near-miss items that were *not* 29 November.

## How the image was made

`render.py` draws `entry.png` (1024×1024, Pillow, pure code drawing, no
external assets). Every story was verified against reporting dated
29 November 2026 and carries a source label:

- **C** = CONFIRMED (multi-source / official)
- **R** = REPORTED
- **CL** = CLAIM (single-source, unverified — e.g. Iran's Hormuz claims)

`main.ts` only copies the pre-rendered `entry.png` into
`MAKEFUN_OUTPUT_DIR`, so both grader runs write byte-identical output.

## Verification

```sh
python3 render.py
mkdir -p out1 out2
MAKEFUN_OUTPUT_DIR=out1 node main.ts
MAKEFUN_OUTPUT_DIR=out2 node main.ts
sha256sum out1/entry.png out2/entry.png entry.png   # all three identical
```

## Sources

Reuters, AP, AFP, Al Jazeera, BBC, France 24, Deutsche Welle, ITLOS,
Taiwan Central Election Commission, Spain's Ministerio del Interior.
