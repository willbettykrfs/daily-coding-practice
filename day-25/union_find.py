"""Day 25: union-find (disjoint set union).

Tracks which elements belong to the same group. Path compression in
find() and union by size keep both operations nearly O(1) amortized.
"""


class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n
        self.groups = n

    def find(self, x):
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        # Path compression: point every node on the way at the root.
        while self.parent[x] != root:
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        self.groups -= 1
        return True

    def connected(self, a, b):
        return self.find(a) == self.find(b)


if __name__ == "__main__":
    uf = UnionFind(6)
    assert uf.groups == 6
    assert uf.union(0, 1)
    assert uf.union(1, 2)
    assert uf.union(3, 4)
    assert not uf.union(0, 2)  # already in the same group
    assert uf.connected(0, 2)
    assert not uf.connected(2, 3)
    assert uf.groups == 3
    assert uf.union(2, 3)
    assert uf.connected(0, 4)
    assert uf.groups == 2
    print("union-find self-tests passed; groups left:", uf.groups)
