# 64-maze-blitz-solver

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/madinzgod/64-maze-blitz-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/madinzgod/64-maze-blitz-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry for make.fun's "64-Maze Blitz: Fastest Python Solver Wins" bounty: `main.py` is a bidirectional breadth-first search over a flat, wall-padded grid that returns the exact fewest 4-directional steps from `S` to `E` (or `-1`) for each of up to 64 mazes — pure Python 3.13, standard library only. Walls are folded into the visited array so each neighbour costs one bytearray lookup, and each round expands the smaller frontier, so open grids meet in the middle and a start or exit shut in a small pocket ends the search as soon as that pocket is exhausted.

## Run it

```sh
python3 main.py < sample.txt
```

In grading, the program reads the batch from `/input/<id>.in` and writes one answer line per maze to `/output/<id>.out`. Locally it also accepts `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` overrides, and falls back to stdin/stdout when `/input` holds no `.in` file.

Measured locally (this machine, Python 3.13): the 40-maze practice test (~212,000 cells) in ~41 ms wall including interpreter start, ~22 ms of solver time — about 2.0x faster than a plain one-sided BFS of the same shape (44 ms). All 3 public examples pass; 480/480 generated mazes (tiny, corridors, dense, open, pockets, serpentine) agree with an independent naive BFS.
