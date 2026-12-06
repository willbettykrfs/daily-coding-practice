"""Day 6: 归并排序（merge sort）。

把列表不断对半分，直到每份只剩一个元素（天然有序），
再把有序的小份两两合并成更大的有序列表。
时间复杂度 O(n log n)，是稳定的排序。
"""


def merge_sort(numbers: list[int]) -> list[int]:
    """返回 numbers 升序排列后的新列表，不改动原列表。"""
    if len(numbers) <= 1:
        return list(numbers)
    mid = len(numbers) // 2
    left = merge_sort(numbers[:mid])
    right = merge_sort(numbers[mid:])
    return _merge(left, right)


def _merge(left: list[int], right: list[int]) -> list[int]:
    merged: list[int] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


assert merge_sort([]) == []
assert merge_sort([1]) == [1]
assert merge_sort([3, 1, 2]) == [1, 2, 3]
assert merge_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
assert merge_sort([1, 2, 3]) == [1, 2, 3]
assert merge_sort([4, 2, 4, 1, 2]) == [1, 2, 2, 4, 4]
assert merge_sort([-3, 0, -1, 5]) == [-3, -1, 0, 5]

if __name__ == "__main__":
    sample = [5, 2, 9, 1, 7, 3]
    print(f"{sample} -> {merge_sort(sample)}")
