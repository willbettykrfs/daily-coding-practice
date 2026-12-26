# Day 26: min-heap

A binary min-heap (priority queue) built from scratch on a list:

- `push(value)` appends at the end, then bubbles the value up until
  every parent is no larger than its children.
- `pop()` removes and returns the smallest value, moves the last
  element to the root, and bubbles it down.
- `peek()` returns the smallest value without removing it.

Both `push` and `pop` run in O(log n) time.

## Run

```bash
python3 day-26/min_heap.py
```

The script runs a few `assert` self-tests and prints the result.
