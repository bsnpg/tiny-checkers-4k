# tiny-checkers-4k

The strongest checkers engine I could fit in 4,096 bytes of Python.

`main.py` is the whole engine. It plays 8x8 English draughts through the
make.fun env (`MAKEFUN_ENV_URL`): `POST /game` serves the game in play,
`POST /move` plays one of the env's legal moves, and the loop ends when the
env answers `done`.

How it plays: negamax alpha-beta with iterative deepening under a fixed
30,000-node budget per move (never a clock), a transposition table, capture
quiescence, and move ordering by transposition move, capture value,
crowning, killers and history. The evaluation counts material (man 100,
king 168) with advancement, centre and back-rank terms. It handles
compulsory multi-jumps, crowning, odds starts and king endgames, and every
move is deterministic: the same position always gets the same move.

## Run it

```
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 -P -s main.py
```

Python 3.13, standard library only. No model calls, no network beyond the
env, no files read. `main.py` is 4,080 bytes; the whole snapshot is under
the 8,192-byte cap.
