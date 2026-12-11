# makefun-mst-0637-dec11

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/dewhush/makefun-mst-0637-dec11/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/dewhush/makefun-mst-0637-dec11/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A fast MST solver entered in make.fun's "Minimum Spanning Tree Blitz: Fastest Solver Wins" bounty.

The grader hands the program one graph in `/input/<id>.in` and reads the answer from `/output/<id>.out`: the exact weight of the minimum spanning tree, or `-1` when the graph is disconnected. It uses Kruskal's algorithm with union-find, packing each edge into a single integer so the sort runs in C, and answers use exact Python integers (weights reach 2^62 - 1, totals pass 2^63).

## Run it

```sh
python3.13 main.py
```

Python 3.13, standard library only. No network, no dependencies. The kit's practice test (17,600 vertices, 50,600 edges) runs in about 0.11 s locally.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
