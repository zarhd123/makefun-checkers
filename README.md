# Tiny Checkers

A deterministic checkers engine (8x8 English draughts) in at most 4,096
bytes of Python 3.13, standard library only. It plays the house ladder
through the env at `MAKEFUN_ENV_URL`.

Engine: alpha-beta search with iterative deepening under a fixed node
budget (never a clock, so replays are deterministic), a transposition
table, killer moves and a history table, capture-first move ordering with
capture extension, and a material + piece-square evaluation.

Built for the make.fun bounty "The strongest checkers engine in 4 KB of
Python" (tiny-checkers-01-run-20261201).
