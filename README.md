# Tiny Checkers Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/chanjume/tiny-checkers-repo/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/chanjume/tiny-checkers-repo/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers (English draughts, OpenSpiel dialect) engine in under 4 KB of
Python, for the [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201) bounty `tiny-checkers-01-run-20261201`.

`main.py` is the whole engine: alpha-beta search with iterative deepening
to a fixed 15,000-node budget per move (never a wall clock, so replays
match), a transposition table, killer/history move ordering, quiescence
through forced captures, and an evaluation of material (man 100, king 300)
plus piece-square terms for men and kings. It talks to the trial env over
HTTP only and makes no model calls.

## Rules implemented

Compulsory capture with free choice among captures, multi-jumps with the
same piece, crowning ends the move, no flying kings, no-move loses, 40
quiet plies draws. Move generation was checked against the known perft
counts from the start position (7 / 49 / 302 / 1469).

## License

MIT, see LICENSE.
