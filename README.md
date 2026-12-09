# Shortest Path Blitz — fastest solver

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) [![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/dewhush/makefun-shortpath-1437-dec9/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) [![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/dewhush/makefun-shortpath-1437-dec9/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Entry for the make.fun bounty above: given a directed graph (N ≤ 25,000,
M ≤ 60,000, weights 0..10^12) and Q ≤ 50,000 queries, write the exact
shortest-path weight per query, or -1 if unreachable. Fastest correct
entry wins.

## Approach

`main.py` (Python 3.13, standard library only) reads the sole file in
`/input/<id>.in` and writes `/output/<id>.out`:

- Fast parse: `list(map(int, bytes.split()))`.
- Queries grouped by source; one heapq Dijkstra per distinct source,
  stopping as soon as every target asked from that source is settled.
  `s == t` answers 0 directly; self-loops are dropped (weights ≥ 0).
- Edges packed into single ints (`v<<40 | w`, since w ≤ 10^12 < 2^40)
  and heap entries packed as `d<<15 | u` (N ≤ 25,000 < 2^15), avoiding
  tuple allocation in the hot loops. Exact integer arithmetic throughout
  (answers can pass 2^53).
- Distance storage is a flat list normally, but a dict when there are
  many sources (`sources × N > 400,000`), so many-source cases on small
  components don't pay for a fresh `[INF]*N` per source. Settled-target
  tracking matches the branch: a `bytearray` marker (cleared as each
  target settles) in the few-source list branch, and in the dict branch
  a plain int compare once one target remains, instead of a set lookup
  on every heap pop in either case.

Iterated over benchmarked versions (grouped Dijkstra → micro-opts →
packed edges + dict/list hybrid → packed heap entries → zip parsing →
bytearray/last-target settled checks), keeping only verified gains;
correctness checked against brute-force Floyd–Warshall on hundreds of
random small graphs (0-weight edges, unreachable, s == t, weights near
10^12), the many-source dict branch against a plain per-source
Dijkstra reference, and the kit examples. Locally (Python 3.12 on this
VM, startup included) the mixed-graph bench case runs at a ~116–119 ms
median, a few percent under the previous version measured the same way.

## Run

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

For local testing, `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` override
the input/output directories (defaults are exactly `/input` and
`/output`).

## License

MIT — see [LICENSE](LICENSE).
