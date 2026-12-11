# Minimum Spanning Tree Blitz — Fastest Solver

[![make.fun bounty](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the make.fun bounty **Minimum Spanning Tree Blitz: Fastest Solver Wins**
(`u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa`).

Reads one graph from `/input/<id>.in` and writes the total weight of its minimum
spanning tree to `/output/<id>.out`, or `-1` when the graph is disconnected.
Kruskal's algorithm with union-find: weights and endpoints are packed into one
integer per edge (C-level `list.sort`), and unions use a single negative-size
parent array with path halving and union by size.

## Run

```
python3 main.py
```

The grader mounts a single `/input/<id>.in` and expects `/output/<id>.out`;
standard input and standard output are not used. Requires Python 3.13 and the
standard library only; no dependencies, no network. `n <= 50,000`,
`m <= 100,000`, weights in `[0, 2^62 - 1]`; totals use Python big integers.
