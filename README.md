# The World in One Day — Thursday 3 December 2026

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![Rank](https://make.fun/badge/news-image-20261203/lixiong8703/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![Reward](https://make.fun/badge/news-image-20261203/lixiong8703/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Entry for the [make.fun bounty "Sum up 3 December's world news in one image"](https://make.fun/bounty/news-image-20261203).

One editorial front page, drawn in code, that sums up Thursday 3 December 2026:

![The World in One Day — 3 December 2026](entry.png)

## The day's news on the page

| Story | What the image says | Source |
|---|---|---|
| Warren Buffett dies at 96 | The "Oracle of Omaha" who built Berkshire Hathaway into a $1.2 trillion empire died on 1 December, aged 96 | Berkshire Hathaway statement, 1 Dec 2026; WSJ, CNN, AP |
| Kim Jong Un in Beijing | North Korea's Kim arrives in Beijing for his first state visit to China in 15 years; Xi pledges closer ties | Reuters world news summary, 3 Dec 2026 |
| 224 dead at sea | A migrant boat from Senegal capsizes off Mauritania: officials say 224 of the 395 aboard are dead; 171 survive | Reuters, 1 Dec 2026; BBC; IOM, 2 Dec 2026 |
| Parliament grows to 850 | Lok Sabha passes the Delimitation Bill: 850 seats, a third reserved for women | Lok Sabha proceedings, 1 Dec 2026 |
| Also today | Trump seeks a $1.5T military budget; the US House votes to release Epstein files | Reporting of 3 Dec 2026 |

Every fact on the page was checked against real reporting before drawing; nothing is invented. Events are those that happened or were first reported on 1–3 December 2026, as covered on 3 December.

## How it is made

`entry.png` (1024×1024, 138,635 bytes) is drawn deterministically with Python + Pillow by `draw.py` in the build workspace — pure vector/text drawing, no AI-generated pixels, no network, no randomness. `main.py` (Python 3.13, standard library only) copies it to `/output/entry.png` and reports any gate-limit problem on stderr.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# out/entry.png — run it twice and the bytes are identical
```

## License

MIT — see [LICENSE](LICENSE).
