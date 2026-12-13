# Day 13: binary tree traversal

Build a binary search tree by inserting values one at a time
(smaller values go left, larger values go right, duplicates are
ignored), then traverse it three ways:

- **In-order** (left, root, right) — yields the values in sorted order.
- **Pre-order** (root, left, right) — useful for copying a tree.
- **Post-order** (left, right, root) — useful for deleting a tree.

Each traversal is a short recursion that returns a list, which makes
the results easy to check with `assert` self-tests.

## Run

```bash
python3 day-13/binary_tree_traversal.py
```
