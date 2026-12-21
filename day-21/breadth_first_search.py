"""Day 21: breadth-first search (BFS) on a small graph.

BFS explores neighbours level by level using a queue, so the first time
it reaches a node it has found a shortest path (in edges) to that node.
"""

from collections import deque


def bfs_order(graph, start):
    """Return nodes in the order BFS first visits them from ``start``."""
    visited = {start}
    order = []
    queue = deque([start])
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbour in graph.get(node, []):
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)
    return order


def shortest_path(graph, start, goal):
    """Return a shortest path from ``start`` to ``goal``, or None."""
    if start == goal:
        return [start]
    parent = {start: None}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbour in graph.get(node, []):
            if neighbour in parent:
                continue
            parent[neighbour] = node
            if neighbour == goal:
                path = [goal]
                while parent[path[-1]] is not None:
                    path.append(parent[path[-1]])
                return list(reversed(path))
            queue.append(neighbour)
    return None


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["D", "E"],
        "C": ["F"],
        "D": [],
        "E": ["F"],
        "F": [],
        "G": [],  # disconnected
    }

    assert bfs_order(graph, "A") == ["A", "B", "C", "D", "E", "F"]
    assert bfs_order(graph, "F") == ["F"]
    assert shortest_path(graph, "A", "F") == ["A", "C", "F"]
    assert shortest_path(graph, "A", "A") == ["A"]
    assert shortest_path(graph, "A", "G") is None

    print("visit order from A:", bfs_order(graph, "A"))
    print("shortest path A -> F:", shortest_path(graph, "A", "F"))
    print("all tests passed")
