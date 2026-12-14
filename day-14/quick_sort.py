"""Day 14: 快速排序（quick sort）。

选一个基准值（pivot），把比它小的放左边、比它大的放右边，
再递归排左右两边。平均时间复杂度 O(n log n)。
"""


def quick_sort(values: list) -> list:
    """返回排序后的新列表，不修改原列表。"""
    if len(values) <= 1:
        return list(values)
    pivot = values[len(values) // 2]
    left = [v for v in values if v < pivot]
    middle = [v for v in values if v == pivot]
    right = [v for v in values if v > pivot]
    return quick_sort(left) + middle + quick_sort(right)


assert quick_sort([]) == []
assert quick_sort([1]) == [1]
assert quick_sort([3, 1, 2]) == [1, 2, 3]
assert quick_sort([5, 2, 9, 1, 7, 2, 8]) == [1, 2, 2, 5, 7, 8, 9]
assert quick_sort([4, 3, 2, 1]) == [1, 2, 3, 4]
assert quick_sort([-3, 0, -1, 2]) == [-3, -1, 0, 2]

original = [3, 1, 2]
assert quick_sort(original) == [1, 2, 3]
assert original == [3, 1, 2]  # 原列表不被修改

if __name__ == "__main__":
    print(quick_sort([5, 2, 9, 1, 7, 2, 8]))
