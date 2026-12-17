"""Day 17: two pointers.

Find two numbers in a sorted list that add up to a target.
One pointer starts at the left end, the other at the right end.
If the sum is too small, move the left pointer right; if too
large, move the right pointer left. Each step discards one
candidate, so the scan is O(n) with O(1) extra space.
"""


def two_sum_sorted(numbers, target):
    """Return (i, j) indices of two numbers summing to target, or None."""
    left, right = 0, len(numbers) - 1
    while left < right:
        total = numbers[left] + numbers[right]
        if total == target:
            return (left, right)
        if total < target:
            left += 1
        else:
            right -= 1
    return None


if __name__ == "__main__":
    assert two_sum_sorted([1, 2, 4, 7, 11], 9) == (1, 3)
    assert two_sum_sorted([1, 2, 4, 7, 11], 12) == (0, 4)
    assert two_sum_sorted([1, 2, 4, 7, 11], 100) is None
    assert two_sum_sorted([], 0) is None
    assert two_sum_sorted([5], 5) is None
    assert two_sum_sorted([-3, 0, 3], 0) == (0, 2)
    print("two_sum_sorted([1, 2, 4, 7, 11], 9) =", two_sum_sorted([1, 2, 4, 7, 11], 9))
    print("All tests passed.")
