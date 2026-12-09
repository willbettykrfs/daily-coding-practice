"""Day 9: 队列（queue）。

用两个栈实现一个队列：一个栈负责入队，另一个栈负责出队。
入队时直接压进 in 栈；出队时如果 out 栈是空的，
就把 in 栈的元素全部倒进 out 栈，这样栈顶就是最先入队的元素。
出队均摊时间复杂度是 O(1)。
"""


class Queue:
    """先进先出（FIFO）队列，底层用两个栈实现。"""

    def __init__(self) -> None:
        self._in: list = []
        self._out: list = []

    def enqueue(self, item) -> None:
        """把 item 加到队尾。"""
        self._in.append(item)

    def dequeue(self):
        """取出并返回队首元素；队列为空时报错。"""
        if self.is_empty():
            raise IndexError("dequeue from an empty queue")
        if not self._out:
            while self._in:
                self._out.append(self._in.pop())
        return self._out.pop()

    def peek(self):
        """返回队首元素但不取出；队列为空时报错。"""
        if self.is_empty():
            raise IndexError("peek from an empty queue")
        if not self._out:
            while self._in:
                self._out.append(self._in.pop())
        return self._out[-1]

    def is_empty(self) -> bool:
        return not self._in and not self._out

    def __len__(self) -> int:
        return len(self._in) + len(self._out)


q = Queue()
assert q.is_empty() and len(q) == 0

q.enqueue(1)
q.enqueue(2)
q.enqueue(3)
assert len(q) == 3 and q.peek() == 1
assert q.dequeue() == 1
assert q.dequeue() == 2
assert q.peek() == 3

# 入队和出队交错进行，顺序仍是先进先出
q.enqueue(4)
q.enqueue(5)
assert q.dequeue() == 3
assert q.dequeue() == 4
assert q.dequeue() == 5
assert q.is_empty()

try:
    q.dequeue()
    raise AssertionError("empty dequeue should raise")
except IndexError:
    pass

if __name__ == "__main__":
    demo = Queue()
    for name in ["alice", "bob", "carol"]:
        demo.enqueue(name)
    while not demo.is_empty():
        print(demo.dequeue())
