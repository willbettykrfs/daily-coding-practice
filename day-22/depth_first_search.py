"""Day 22: depth-first search (DFS) on a small undirected graph."""


def depth_first_search(graph, start):
    """Return nodes reachable from start, visiting neighbours in listed order."""
    visited = set()
    order = []

    def visit(node):
        visited.add(node)
        order.append(node)
        for neighbour in graph.get(node, []):
            if neighbour not in visited:
                visit(neighbour)

    if start in graph:
        visit(start)
    return order


def has_path(graph, start, target):
    """Return True when target is reachable from start via DFS."""
    return target in depth_first_search(graph, start)


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D"],
        "C": ["A", "E"],
        "D": ["B"],
        "E": ["C"],
        "F": [],
    }

    assert depth_first_search(graph, "A") == ["A", "B", "D", "C", "E"]
    assert depth_first_search(graph, "F") == ["F"]
    assert depth_first_search(graph, "Z") == []
    assert has_path(graph, "A", "E") is True
    assert has_path(graph, "A", "F") is False

    print("DFS from A:", depth_first_search(graph, "A"))
    print("All tests passed.")
