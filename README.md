# Minimum Spanning Tree Blitz — Fastest Solver

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/competitions/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rsronihasan5/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/competitions/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rsronihasan5/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/competitions/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the [Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/competitions/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) bounty on [make.fun](https://make.fun).

## Solver

`main.py` reads one weighted undirected graph and writes the exact total
weight of its minimum spanning tree, or `-1` when the graph is disconnected.

- **Algorithm:** Kruskal's algorithm with union-find (path halving, union by
  size, early exit once `n - 1` edges are taken).
- **Parsing:** the whole input is read as bytes and converted with
  `map(int, data.split())`; edges are built with `zip` over one iterator
  and sorted by weight only via `operator.itemgetter(2)` — no per-edge
  Python loop in the hot path.
- **Exactness:** pure Python integers throughout. Weights reach `2**62 - 1`
  and totals can pass `2**63`, so floats are never used. Loops, repeated
  edges, zero weights and disconnected graphs (including an isolated vertex
  or a single vertex with no edges) are all handled.

## How to run

The grader runs it once per test case with Python 3.13, standard library
only, no network:

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

Locally, place a case at `/input/<id>.in`, run `python3 main.py`, and read
the answer from `/output/<id>.out`.

## Performance (local, Python 3.12, wall incl. interpreter start)

| Case | Time |
| --- | --- |
| Practice test (17,600 vertices / 50,600 edges) | ~0.16 s (cap 1.5 s) |
| Max-size stress (50,000 vertices / 100,000 edges) | ~0.31–0.36 s (cap ~1.28 s) |
| Dense shape (390 vertices / 77,865 edges) | ~0.17 s |
| Repeated weights 1/2/3 (27,720 vertices / 87,120 edges) | ~0.17 s |

All 7 public examples pass byte-exact, 300 random graphs match an
independent Prim implementation, and the solver passes the uid-65534 gate
(fresh and populated output directories, byte-identical outputs).

## License

MIT — see [LICENSE](LICENSE).
