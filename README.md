# news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/yangyunkun318/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/yangyunkun318/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

THE WORLD — a newspaper front page summing up 27 November 2026 world news in one 1024×1024 image. Entry for the $100 make.fun bounty ["Sum up 27 November's world news in one image"](https://make.fun/bounty/news-image-20261127).

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` (Node 22, standard library only) copies the pre-rendered `entry.png` in this repository to the output directory, checking the PNG signature, the 1024×1024 dimensions, and the 1 MiB size limit.

## The six stories

All six were first reported overnight into Friday 27 November 2026, or on that day in some time zone:

1. **Drone strike in Kuwait kills two Italians; Iran denies a role** (lead) — Two Italian technicians die at a Kuwaiti air-defence site hit by drones. Kuwait and Italy blame Tehran; Iran denies any attack and offers a joint inquiry. (CNN, Reuters, WSJ)
2. **Israeli strikes kill 10 in Gaza; Hamas weighs a response** — Overnight strikes kill a Hamas deputy minister and nine others; Hamas chief Khalil al-Hayya says the group will consult allies on how to answer. (Reuters, Haaretz)
3. **Trump's Thanksgiving post lashes liberals and immigrants** — In a 461-word holiday message, the president accuses his own government of faking economic data and attacks immigrants, including Somalis. (Reuters)
4. **Storm leaves 900,000 in the dark; parade moves to Saturday** — A nor'easter batters the US East Coast on Thanksgiving; the 100th Macy's parade is postponed for the first time ever, to Saturday morning. (The Times, WSJ)
5. **Depardieu ordered to stand trial on rape charge** — A Paris appeals court rules the actor, 77, must face trial over the alleged 2018 rape of actress Charlotte Arnould; he denies the charge. (Reuters, AP)
6. **Kim shows off warheads and vows more nuclear arms** — Kim Jong Un tours nuclear plants and displays rows of warheads, vowing to keep building the arsenal and snubbing Trump's offer of talks. (AP, KCNA)

## How the image was made

`render.py` is the Pillow program that drew the front page (flat vector illustration plus real text, deterministic — same input, same bytes). Run it to regenerate `entry.png` from scratch:

```
python3 render.py
```

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
