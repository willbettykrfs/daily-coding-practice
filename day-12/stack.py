"""Day 12: stack

A simple LIFO stack backed by a list, with push/pop/peek and a
reverse_string helper built on top of it.
"""


class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek at empty stack")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def __len__(self):
        return len(self._items)


def reverse_string(text):
    stack = Stack()
    for ch in text:
        stack.push(ch)
    chars = []
    while not stack.is_empty():
        chars.append(stack.pop())
    return "".join(chars)


if __name__ == "__main__":
    s = Stack()
    assert s.is_empty()
    s.push(1)
    s.push(2)
    s.push(3)
    assert len(s) == 3
    assert s.peek() == 3
    assert s.pop() == 3
    assert s.pop() == 2
    assert s.pop() == 1
    assert s.is_empty()
    assert reverse_string("hello") == "olleh"
    assert reverse_string("") == ""
    assert reverse_string("abc") == "cba"
    print("All tests passed.")
    print(reverse_string("daily coding"))
