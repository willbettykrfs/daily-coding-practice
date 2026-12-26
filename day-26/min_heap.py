"""Day 26: min-heap (priority queue) implemented from scratch."""


class MinHeap:
    """A binary min-heap: the smallest item is always at the top."""

    def __init__(self):
        self._items = []

    def __len__(self):
        return len(self._items)

    def push(self, value):
        self._items.append(value)
        self._bubble_up(len(self._items) - 1)

    def pop(self):
        if not self._items:
            raise IndexError("pop from empty heap")
        smallest = self._items[0]
        last = self._items.pop()
        if self._items:
            self._items[0] = last
            self._bubble_down(0)
        return smallest

    def peek(self):
        if not self._items:
            raise IndexError("peek from empty heap")
        return self._items[0]

    def _bubble_up(self, index):
        while index > 0:
            parent = (index - 1) // 2
            if self._items[index] >= self._items[parent]:
                break
            self._items[index], self._items[parent] = (
                self._items[parent],
                self._items[index],
            )
            index = parent

    def _bubble_down(self, index):
        size = len(self._items)
        while True:
            smallest = index
            left = 2 * index + 1
            right = 2 * index + 2
            if left < size and self._items[left] < self._items[smallest]:
                smallest = left
            if right < size and self._items[right] < self._items[smallest]:
                smallest = right
            if smallest == index:
                break
            self._items[index], self._items[smallest] = (
                self._items[smallest],
                self._items[index],
            )
            index = smallest


if __name__ == "__main__":
    heap = MinHeap()
    for value in [5, 1, 4, 1, 5, 9, 2, 6]:
        heap.push(value)

    assert len(heap) == 8
    assert heap.peek() == 1

    drained = [heap.pop() for _ in range(len(heap))]
    assert drained == [1, 1, 2, 4, 5, 5, 6, 9]
    assert len(heap) == 0

    print("min-heap self-tests passed:", drained)
