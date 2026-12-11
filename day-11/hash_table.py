"""Day 11: 哈希表（hash table）。

实现一个简单的哈希表：键先用内置 hash() 算出哈希值，
再对桶数取模定位到桶；同一个桶里的键用链表（这里用列表）
存起来，解决哈希冲突。负载因子超过 0.75 时扩容一倍并重新散列。
"""


class HashTable:
    """字符串/可哈希键到值的映射，链地址法解决冲突。"""

    def __init__(self, capacity: int = 8):
        self._buckets: list[list[tuple]] = [[] for _ in range(capacity)]
        self._size = 0

    def _index(self, key) -> int:
        return hash(key) % len(self._buckets)

    def put(self, key, value) -> None:
        """存入或更新 key 对应的 value。"""
        bucket = self._buckets[self._index(key)]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self._size += 1
        if self._size / len(self._buckets) > 0.75:
            self._resize()

    def get(self, key, default=None):
        """返回 key 对应的 value；不存在时返回 default。"""
        for k, v in self._buckets[self._index(key)]:
            if k == key:
                return v
        return default

    def delete(self, key) -> bool:
        """删除 key；删掉返回 True，没找到返回 False。"""
        bucket = self._buckets[self._index(key)]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                del bucket[i]
                self._size -= 1
                return True
        return False

    def __contains__(self, key) -> bool:
        return any(k == key for k, _ in self._buckets[self._index(key)])

    def __len__(self) -> int:
        return self._size

    def _resize(self) -> None:
        old = self._buckets
        self._buckets = [[] for _ in range(len(old) * 2)]
        self._size = 0
        for bucket in old:
            for k, v in bucket:
                self.put(k, v)


ht = HashTable()
assert len(ht) == 0
assert ht.get("missing") is None
assert ht.get("missing", "default") == "default"

ht.put("apple", 3)
ht.put("banana", 5)
ht.put("cherry", 7)
assert len(ht) == 3
assert ht.get("apple") == 3
assert "banana" in ht and "grape" not in ht

# 更新已有键不增加长度
ht.put("apple", 10)
assert ht.get("apple") == 10 and len(ht) == 3

# 删除
assert ht.delete("banana") is True
assert ht.get("banana") is None and len(ht) == 2
assert ht.delete("banana") is False

# 插入足够多的键，触发扩容，旧数据不能丢
for i in range(30):
    ht.put(f"key{i}", i)
assert len(ht) == 32
assert ht.get("apple") == 10
assert ht.get("key29") == 29

if __name__ == "__main__":
    demo = HashTable()
    for word in ["red", "green", "blue", "red"]:
        demo.put(word, demo.get(word, 0) + 1)
    print({word: demo.get(word) for word in ["red", "green", "blue"]})
