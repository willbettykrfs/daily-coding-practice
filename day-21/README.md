# Day 21: breadth-first search

Breadth-first search (BFS) explores a graph level by level using a
queue: visit a node, then enqueue its unvisited neighbours. Because
nodes are reached in order of distance, the first path found to a
node is a shortest path (measured in edges).

This exercise implements:

- `bfs_order(graph, start)` — nodes in first-visit order from `start`
- `shortest_path(graph, start, goal)` — a shortest path, or `None`
  when the goal is unreachable

The graph is a dict mapping each node to a list of neighbours.

## Run

```bash
python3 day-21/breadth_first_search.py
```

The script runs a few `assert` self-tests and prints the visit order
and a shortest path for a small example graph.
