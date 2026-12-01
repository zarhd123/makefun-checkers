# makefun-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/zarhd123/makefun-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/zarhd123/makefun-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A deterministic checkers engine (8x8 English draughts) in at most 4,096 bytes of Python 3.13, standard library only. It plays the house ladder through the env at `MAKEFUN_ENV_URL`. Built for the make.fun bounty "The strongest checkers engine in 4 KB of Python" (tiny-checkers-01-run-20261201).

## Run it

```sh
MAKEFUN_ENV_URL=<house env URL> python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref={referral_code}&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>

## Format

`main.py` (4,088 bytes) is the engine itself as golfed readable Python — short names, no comments, no blank lines — under the 4,096-byte cap, with no loader and no compression. The readable development source (`main-readable.py`, 5,663 bytes, in the build workspace) is the same program before golfing; the golfed file was verified behaviour-identical to it (0 fails across the verification set).

Engine: alpha-beta search with iterative deepening under a fixed node budget (never a clock, so replays are deterministic), a transposition table, killer moves and a history table, capture-first move ordering with capture extension, and a material + piece-square evaluation.

Python 3.13, standard library only. The engine reads a position, writes its move. Search is bounded by a fixed node budget (12,000 nodes, 24,000 with fewer than 13 pieces on the board), never a clock, so two runs on the same position play identically. Draw rules: 40 quiet plies, 400-ply game cap; transposition table capped at 200,000 entries.

## Tests

Training Elo 774 (24 games vs a depth-2 opponent: 8 wins, 11 draws, 5 losses). Evaluation identical to the house engine on 822 positions. Golf verification: 0 fails — the golfed file plays identically to the readable source.
