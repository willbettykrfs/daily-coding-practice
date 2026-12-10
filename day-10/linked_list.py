"""Day 10: 链表（linked list）。

实现一个单向链表：每个节点存一个值和指向下一个节点的指针。
支持尾部追加、头部插入、查找、删除和原地反转。
"""


class Node:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


class LinkedList:
    """单向链表。"""

    def __init__(self):
        self.head = None
        self._size = 0

    def append(self, value) -> None:
        """把 value 加到链表末尾。"""
        node = Node(value)
        if self.head is None:
            self.head = node
        else:
            cur = self.head
            while cur.next is not None:
                cur = cur.next
            cur.next = node
        self._size += 1

    def prepend(self, value) -> None:
        """把 value 加到链表开头。"""
        self.head = Node(value, self.head)
        self._size += 1

    def find(self, value) -> bool:
        """链表里是否包含 value。"""
        cur = self.head
        while cur is not None:
            if cur.value == value:
                return True
            cur = cur.next
        return False

    def delete(self, value) -> bool:
        """删除第一个等于 value 的节点；删掉返回 True，没找到返回 False。"""
        cur = self.head
        prev = None
        while cur is not None:
            if cur.value == value:
                if prev is None:
                    self.head = cur.next
                else:
                    prev.next = cur.next
                self._size -= 1
                return True
            prev, cur = cur, cur.next
        return False

    def reverse(self) -> None:
        """原地反转链表。"""
        prev = None
        cur = self.head
        while cur is not None:
            nxt = cur.next
            cur.next = prev
            prev, cur = cur, nxt
        self.head = prev

    def to_list(self) -> list:
        """把链表转成普通列表，方便查看和测试。"""
        out = []
        cur = self.head
        while cur is not None:
            out.append(cur.value)
            cur = cur.next
        return out

    def __len__(self) -> int:
        return self._size


lst = LinkedList()
assert lst.to_list() == [] and len(lst) == 0

lst.append(1)
lst.append(2)
lst.append(3)
assert lst.to_list() == [1, 2, 3]

lst.prepend(0)
assert lst.to_list() == [0, 1, 2, 3]
assert lst.find(2) and not lst.find(99)

assert lst.delete(2) is True
assert lst.to_list() == [0, 1, 3]
assert lst.delete(99) is False
assert lst.delete(0) is True
assert lst.to_list() == [1, 3]

lst.reverse()
assert lst.to_list() == [3, 1]

if __name__ == "__main__":
    demo = LinkedList()
    for n in [10, 20, 30]:
        demo.append(n)
    print(demo.to_list())
    demo.reverse()
    print(demo.to_list())
