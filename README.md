# Fastest Maze Shortest-Path Solver

[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/Diamondpeter/maze-solver-entry/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/Diamondpeter/maze-solver-entry/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Bidirectional breadth-first search over a wall-padded byte grid,
always expanding the smaller frontier. Walls and both visited sides
are marked in the grid itself, so the hot loop needs no bounds
checks and no separate visited set; one int array holds each side's
distance so a meeting edge gives the exact shortest total. A maze
with no walls is answered by Manhattan distance without searching.
Python 3.13 standard library only, deterministic, file I/O per the
make.fun program harness.

Local checks: all three kit examples pass (practice input ~0.09s
including interpreter start); 3,000 random small mazes cross-checked
against a plain BFS oracle with zero mismatches, including
unreachable, 1-row and 1-column cases.

Entry: [make.fun bounty](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
