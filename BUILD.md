# BUILD.md — Minimum Spanning Tree Blitz

Competition: u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa
Prize pool: $2 (1st $0.63 / 2nd $0.43 / 3rd $0.30, 10 paid places) · 995 entries at scan
Deadline: 2026-12-16T01:00:00Z · Bundle: required · Opened: 2026-12-10T23:32:59Z
Built: 2026-12-11 08:43 CST round, in this session (started after opening)

## Task (from RULES.txt / competition.yaml)

Exact MST total weight of one undirected graph, or -1 when disconnected.
n ≤ 50,000, m ≤ 100,000, weights exact integers in [0, 2^62), answer can pass
2^63. Program is main.py, Python 3.13 stdlib only, reads /input/<id>.in,
writes /output/<id>.out. Time caps: 1.05–1.28 s per hidden test (wall,
interpreter start included), 1 s per small example, 1.5 s practice test.
8 hidden tests, blind rounds (next round 2026-12-12T16:01:59Z), final times
the 30 fastest passing entries in a heat. Repo ≤ 1 MiB, source only.

## Approach

- Kruskal (sort edges by weight, union-find) — the reference itself is plain
  Kruskal; Prim/Boruvka lose on Python overhead at these sizes, so the win
  is in the constants.
- Parse once with bytes.split + map(int, ...) (C speed); no per-line loop,
  no floats anywhere (weights up to 2^62, sums past 2^63).
- Self-loops dropped while building the edge list; edges are (w, u, v)
  tuples, list.sort() compares weight first.
- Union-find with path halving and union by size, both find loops inlined
  in the Kruskal loop (no call overhead per edge).
- Loop stops as soon as n-1 edges are taken; no adjacency lists, no heap,
  no second pass. Memory O(n + m).

## Verification (local, Python 3.12; grading uses 3.13)

- All 7 public examples byte-identical to references: ex1 6, ex2 -1, ex3 7,
  ex4 (one vertex) 0, ex5 (loops/repeated/giant weights) 13844065254536904701,
  ex6 (no edges) -1, p1 practice 16852277187083699135348.
- Practice test: 0.19 s wall including interpreter startup (cap 1.5 s).
- 60 random graphs (n ≤ 60, loops, repeated edges, weights 0/1/2/3 and up
  to 2^62) cross-checked against an independent Prim implementation:
  0 mismatches.
- Max-bound synthetic (50,000 vertices, 100,000 edges, random spanning
  tree + extra edges, weights up to 2^62): 0.29 s wall.

## Stage 2 (next round)

Repo create (browser) as Europeowz/makefun-mst-blitz, push, About (make.fun
site + makefun topic), export usage for this session (agent c63501b0), bundle
with prompt-file ~/makefun/work/makefun-watch-prompt.txt --prompt-origin
scheduled, submit before 2026-12-16T01:00:00Z.
