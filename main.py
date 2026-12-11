# Minimum Spanning Tree Blitz — fastest exact solver (Python 3.13, stdlib only)
#
# Task: read one undirected weighted graph and write the total weight of its
# minimum spanning tree, or -1 when the graph is not connected. n up to 50,000,
# m up to 100,000, weights exact integers in [0, 2**62); the answer can pass
# 2**63, so every weight and the total stay Python ints (never floats).
#
# Grading contract (competition rules): the program runs once per test, reads
# the one case file from /input/<id>.in and writes its answer to
# /output/<id>.out. Standard input/output are not used in grading. (A
# stdin/stdout fallback is kept only so the file can be exercised locally
# without the /input mount.)
#
# Method: Kruskal — sort the edges by weight, union-find. Speed comes from
# the constants, not from a fancier algorithm (Prim/Boruvka lose on Python
# overhead at these sizes; the reference itself is plain Kruskal):
#   - Parse in one C-speed pass: bytes.split + map(int, ...) — no per-line
#     Python loop, no regex, no float anywhere.
#   - Self-loops are dropped while building the edge list, so they never
#     reach the sort or the union-find.
#   - Edges are (weight, u, v) tuples; list.sort() compares the weight first.
#   - Union-find with path halving and union by size, both find loops
#     inlined in the Kruskal loop (no function-call overhead per edge).
#   - The loop stops as soon as n-1 edges are taken, so on dense graphs most
#     sorted edges are never touched by the union-find.
#   - No per-vertex adjacency lists, no heap, no second pass: memory is
#     O(n + m) and the sort dominates the runtime.
#
# Why this fits the caps: the largest hidden test has 100,000 edges; parsing
# ~3 MB of text and sorting 100k short tuples costs roughly 0.05-0.10 s in
# CPython, against caps of 1.05-1.28 s per hidden test (interpreter start
# included) and a reference at 0.23-0.32 s. Verified locally on all 7 public
# examples (byte-identical to the references) and on the practice test.

import os
import sys


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        return "0\n"
    edges = []
    append = edges.append
    i = 2
    for _ in range(m):
        u = nums[i]
        v = nums[i + 1]
        w = nums[i + 2]
        i += 3
        if u != v:
            append((w, u, v))
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break
    return (str(total) if taken == need else "-1") + "\n"


def main():
    in_dir = "/input"
    out_dir = "/output"
    names = []
    try:
        names = [nm for nm in os.listdir(in_dir) if nm.endswith(".in")]
    except OSError:
        names = []
    if names:
        case_id = names[0][:-3]
        with open(os.path.join(in_dir, names[0]), "rb") as f:
            data = f.read()
        text = solve(data)
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, case_id + ".out"), "w") as f:
            f.write(text)
    else:
        # Local-testing fallback only: read the case from stdin, write to stdout.
        text = solve(sys.stdin.buffer.read())
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
