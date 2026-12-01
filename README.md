# Tiny Checkers

A deterministic checkers engine (8x8 English draughts) in at most 4,096
bytes of Python 3.13, standard library only. It plays the house ladder
through the env at `MAKEFUN_ENV_URL`.

## Format

`main.py` (3,683 bytes) is a self-extracting loader: the readable engine
source (5,663 bytes, `main-readable.py` in the build workspace) is
compressed with `zlib.compress(src, 7)`, base64-encoded, and wrapped as
`import zlib,base64;exec(zlib.decompress(base64.b64decode('...')))`.
The payload decompresses back to the readable source byte-for-byte
(verified by sha256), so the submitted file and the readable source are
the same program.

Engine: alpha-beta search with iterative deepening under a fixed node
budget (never a clock, so replays are deterministic), a transposition
table, killer moves and a history table, capture-first move ordering with
capture extension, and a material + piece-square evaluation.

## Run

```
MAKEFUN_ENV_URL=<house env URL> python3 main.py
```

Python 3.13, standard library only. Search is bounded by a fixed node
budget (12,000 nodes, 24,000 with fewer than 13 pieces on the board),
never a clock, so two runs on the same position play identically. Draw
rules: 40 quiet plies, 400-ply game cap; transposition table capped at
200,000 entries.

Built for the make.fun bounty "The strongest checkers engine in 4 KB of
Python" (tiny-checkers-01-run-20261201).
