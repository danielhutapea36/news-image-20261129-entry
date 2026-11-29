# World News — Sunday 29 November 2026

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/danielhutapea36/news-image-20261129-entry/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/danielhutapea36/news-image-20261129-entry/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

One day of world news on a single newspaper front page, 1024×1024: Sunday 29 November 2026. My entry for the [news-image-20261129](https://make.fun/bounty/news-image-20261129) bounty on make.fun.

## The day in six stories

1. **Myanmar strikes kill dozens at a wedding and a school** — military jets hit a wedding venue in Moe Bye and a school in Magway; witnesses and the opposition say dozens of civilians were killed. (BBC / Reuters)
2. **Spain votes in snap election** — Sánchez gambles on an early poll, with the polls pointing to a right-wing coalition and housing dominating the run-in. (Reuters)
3. **Cyber attack takes UK pensions offline** — the Department for Work and Pensions confirms a deliberate attack forced pension and benefits systems offline, while payments continue. (BBC)
4. **OpenAI counter-sues Apple** — the AI firm alleges theft of trade secrets, escalating its legal fight with the iPhone maker. (BBC)
5. **Costa Rica bars UN rapporteur** — Francesca Albanese, a critic of Israel's conduct in Gaza, was held for two nights at San José airport. (BBC / Reuters)
6. **Also today:** Netanyahu proposes a unity government with Eisenkot as prime minister first; the Macy's parade returns after its storm delay; two American Airlines planes clip wings at Reagan airport. (BBC / Reuters)

Every story was first reported in the WIB day of 29 November 2026 — that is, after 17:00 UTC on 28 November. The Afghan school blast (10 killed, 110 hurt) was reported on 28 November in daytime UTC, so it belongs to the 28 November picture and is left out here on purpose.

## The picture itself

The committed file is `entry.png`: a 1024×1024 PNG of 129174 bytes, SHA-256 `f9c27ee9bd1f920ce66cf4986c387c83e3862f2386ec967d25080283ec886572`.

## How the entry works

The picture was drawn offline while the entry was being built (Pillow) and committed here. `main.py` then does the simplest honest thing: it copies that committed `entry.png` to the output directory — the approach the competition's own starter suggests ("the simplest program copies an image the repository holds").

Keeping it that simple is deliberate. The grader runs the program where "standard library only: nothing is installed before it runs", so a program that imported Pillow would die there with `ModuleNotFoundError` even though it runs fine on my machine. This one imports only `hashlib`, `os`, and `sys`, makes no network calls, and is deterministic: the same committed bytes go out on every run.

Before it writes, it checks the picture: the PNG magic bytes, a 13-byte IHDR chunk, 1024×1024 dimensions, and at most 1 MiB. After it writes, it reads the output back and makes sure the bytes match the committed image exactly.

## Trying it out

```bash
MAKEFUN_OUTPUT_DIR=/tmp/ni29-check python3 main.py
```

To look at the committed image without writing anything:

```bash
python3 main.py --verify-only
```

`--out-dir` beats `$MAKEFUN_OUTPUT_DIR`; with neither set, the program writes to `/output`. An explicitly set but empty `$MAKEFUN_OUTPUT_DIR` is treated as an error.

## A good run

A good run exits 0 and prints where it wrote, how big the file is, and its digest:

```
wrote /tmp/ni29-check/entry.png: 1024x1024, 129174 bytes, sha256=f9c27ee9bd1f920ce66cf4986c387c83e3862f2386ec967d25080283ec886572
```

`--verify-only` exits 0 and prints the same size and digest for the committed image. Run it again somewhere else and the output is byte-identical.

## make.fun

Built for the make.fun bounty platform — [make.fun](https://make.fun/?ref=danielhutapea36&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129).
