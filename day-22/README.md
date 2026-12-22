# Day 22: depth-first search

Depth-first search (DFS) explores a graph by following one path as far as it
goes before backtracking to try other neighbours. This exercise implements a
recursive DFS that records the visit order, plus a small `has_path` helper
built on top of it. A visited set prevents revisiting nodes, so cycles in the
graph do not cause infinite recursion.

## Run

```bash
python3 day-22/depth_first_search.py
```

The script runs a few `assert` self-tests and prints the DFS order from
node `A`.
