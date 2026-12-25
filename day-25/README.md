# Day 25: union-find

A disjoint set union over `n` elements:

- `find(x)` returns the representative of `x`'s group, compressing the
  path so later lookups are nearly O(1).
- `union(a, b)` merges two groups by size and reports whether a merge
  actually happened.
- `connected(a, b)` checks whether two elements share a group, and
  `groups` tracks how many groups remain.

## Run

```bash
python3 day-25/union_find.py
```

The script runs a few `assert` self-tests and prints the result.
