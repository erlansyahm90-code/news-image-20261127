# Friday 27 November 2026 — One Day of World News, One Picture

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/erlansyahm90-code/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/erlansyahm90-code/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

Entry for the make.fun bounty **Sum up 27 November's world news in one image**:
https://make.fun/bounty/news-image-20261127

## The poster

A one-page digest for **Friday 27 November 2026** — **35 stories in
6 sections**, every one of them verified from the global wires as having
happened or first been reported on that day. A dark masthead spells the
date out in full, a strip of five numbered cards carries the day's
biggest stories, and six bordered panels hold five stories each:

- **THE DAY'S BIG FIVE** — US disables a ship defying the Iran blockade;
  EU summit ends with no budget deal; Black Friday rally (S&P +1.6%);
  China stocks post their best day in two years; NZ coalition one seat
  short of a majority.
- **WORLD** — Hamas chief's son survives an Israeli dawn strike; Russian
  flotilla bound for Libya turns back; 17 villagers killed in Nigeria;
  eight migrants dead off the Canary Islands; capsized tanker to be
  towed from Ibiza.
- **POLITICS** — Trump asks Putin to "pull back"; Zelensky calls the
  Trump–Putin friendship "strange"; Trump backs Iraq's militia crackdown;
  Costa Rica bars the UN rapporteur; Canada's top court upholds Quebec's
  symbols ban.
- **ECONOMY** — China's industrial profits up 20.1%; US chip curbs
  threaten China's AI models; US trade deficit widens to $149.5bn; Brent
  nears $97; Thanksgiving online spending hits a record $8.8bn.
- **TECHNOLOGY** — UK benefits and pensions systems hit by a cyber
  incident; Anthropic shares climb above their IPO price; Tesla files to
  buy gear-maker EMAG; Lagos and Alexandria sinking, satellite images
  show; Singapore in chip talks with the US.
- **CULTURE** — Prosecutors seek 25 years for "poison seller" Kenneth
  Law; Catherine's cancer documentary; marching bands scramble after the
  parade shake-up; Brazil hits back at Macron; Guinea-Bissau delays
  civilian rule to 2028.
- **SPORT** — Man Utd extend Fernandes to 2028; England crush Australia
  in the 3rd T20 at the Gabba; Calvert-Lewin signs a new Leeds deal; Man
  City charges row; sandpapergate probe widened to the 2017–18 Ashes.

## How it is built

`build_image.py` (Pillow, DejaVu fonts) draws the 1024×1024 poster and
writes `entry.png`. `main.py` (stdlib only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`), so both grader runs
write byte-identical output. See `NOTES.md` for the full story list with
sources and verification dates.

## Run

```sh
python3 build_image.py        # renders entry.png (1024x1024, < 1 MiB)
MAKEFUN_OUTPUT_DIR=out python3 main.py
```
