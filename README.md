# Fastest Python 3.13 Maze Shortest-Path Solver — entry

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/gg2025019266-alt/maze-shortest-path-solver/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/gg2025019266-alt/maze-shortest-path-solver/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Reads grid mazes (`#` wall, `.` open, `S` start, `E` exit) from
`MAKEFUN_INPUT_DIR` files (stdin fallback) and writes, per maze, the
length of the shortest 4-directional path from S to E, or -1 when none
exists. Level-synchronous BFS over a flat byte grid with a list queue
and bytearray visited set; O(cells) time and memory.
