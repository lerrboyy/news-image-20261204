# The World in One Day — Friday 4 December 2026

[![Competition](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![Rank](https://make.fun/badge/news-image-20261204/lerrboyy/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![Reward](https://make.fun/badge/news-image-20261204/lerrboyy/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

Entry for the [make.fun bounty "Sum up 4 December's world news in one image"](https://make.fun/bounty/news-image-20261204) — one broadsheet poster summing up Friday 4 December 2026 in a single image.

## The poster

`entry.png` (1024×1024) is a newspaper front page:

- **Lead — Syria:** four Syrian officers, including the naval chief, killed in a Saudi exercise. Damascus blames a Houthi missile; Riyadh calls it an accident.
- **Seven more stories:** Nepal declares 3,915 missing in the August floods dead; 38 killed in Papua unrest; EU summer weather losses hit €112bn; crime gangs run 423 Amazon towns; Sindarov leads Gukesh 5–3 after Game 8 in Geneva; Japan's foreign minister meets Pacific Islands Forum ministers in Suva; Toa Samoa leapfrog England to No. 3 in the world rugby rankings.
- **And also:** the US Senate grills Nvidia chief Huang over chips "smuggled" to China; the UN says the strongest El Niño on record will peak in Dec–Jan; Canada drops its 2030 climate target as a fast-track projects bill passes.

Every story was first reported on 4 December 2026 (overnight window, 3 Dec evening UTC = 4 Dec in Asia-Pacific time zones), verified against BBC, Reuters, AFP, The Guardian, Chess.com and PINA.

## How it is made

`draw.py` draws the poster programmatically with Python/PIL and real fonts — every label is real, short, correctly spelled text; nothing is AI-generated image text. `main.ts` copies `entry.png` to the output directory deterministically (two runs produce byte-identical output) after validating the PNG structure, chunk CRCs, dimensions (1024×1024) and the 1 MiB size cap.

Run it:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).
