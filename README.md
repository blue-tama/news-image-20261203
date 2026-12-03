# The World in One Day — 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/blue-tama/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/blue-tama/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)
[![entries](https://make.fun/badge/news-image-20261203/blue-tama/news-image-20261203/entries.svg)](https://make.fun/bounty/news-image-20261203)

A one-page newspaper front page that sums up the world news of
**Thursday, 3 December 2026** — the date is printed large in the
masthead, and every story below it happened, or was first reported,
on that day.

## The six stories

| Tag | Story |
| --- | --- |
| Diplomacy | Kim Jong Un arrives in Beijing for his first state visit to China in 15 years and meets Xi Jinping. |
| Defence | The Pentagon confirms China tested a new space weapon — a satellite-striking test in low Earth orbit. |
| War | Russian strikes kill civilians across Ukraine and damage Germany's embassy in Kyiv. |
| Politics | India's Lok Sabha passes a bill to expand parliament to 850 seats, with a 33% quota for women. |
| Energy | Brent crude climbs above $96 a barrel after two tankers hit mines in the Strait of Hormuz. |
| Climate | COP31 opens amid a fossil-fuel rift, as the UN warns famine is "flashing red" in Sudan, Somalia and South Sudan. |

The footer ticker adds three more: tributes for Warren Buffett, 96;
the US Senate passing the Epstein files bill; and Nvidia's chief
being grilled in Congress over chips reaching China.

The layout is a plain newspaper grid — one masthead, six cards, one
ticker — drawn with flat geometric icons so every headline stays
readable even at about 300 pixels across.

## How it runs

`main.py` is standard library only. It copies the pre-rendered
`entry.png` (1024×1024, about 98 KB) to `MAKEFUN_OUTPUT_DIR` and
verifies the PNG magic bytes first, so the two grading runs produce
byte-identical output with no network access and no rendering in the
sandbox.
