"""Day 3: binary search（二分查找）

在已排序的列表中查找目标值，返回它的下标；找不到返回 -1。
时间复杂度 O(log n)，空间复杂度 O(1)（迭代实现）。
"""


def binary_search(sorted_list, target):
    """Return the index of target in sorted_list, or -1 if absent."""
    left, right = 0, len(sorted_list) - 1
    while left <= right:
        mid = (left + right) // 2
        if sorted_list[mid] == target:
            return mid
        if sorted_list[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


if __name__ == "__main__":
    # 自测
    assert binary_search([1, 3, 5, 7, 9, 11], 7) == 3
    assert binary_search([1, 3, 5, 7, 9, 11], 1) == 0
    assert binary_search([1, 3, 5, 7, 9, 11], 11) == 5
    assert binary_search([1, 3, 5, 7, 9, 11], 4) == -1
    assert binary_search([1, 3, 5, 7, 9, 11], 12) == -1
    assert binary_search([], 5) == -1
    assert binary_search([42], 42) == 0
    assert binary_search([42], 7) == -1
    assert binary_search([2, 4, 6, 8, 10], 10) == 4
    print("All tests passed.")
