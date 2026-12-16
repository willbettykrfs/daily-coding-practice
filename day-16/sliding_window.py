"""Day 16: sliding window - maximum sum of a fixed-size subarray.

Given a list of numbers and a window size k, find the largest sum of any
k consecutive elements. Instead of re-summing each window from scratch
(O(n*k)), slide the window one step at a time: add the element entering
on the right and subtract the element leaving on the left, so each step
is O(1) and the whole scan is O(n).
"""


def max_window_sum(nums: list[int], k: int) -> int:
    """Return the maximum sum of any k consecutive elements in nums."""
    if k <= 0:
        raise ValueError("window size k must be positive")
    if k > len(nums):
        raise ValueError("window size k cannot exceed the list length")

    window_sum = sum(nums[:k])
    best = window_sum
    for i in range(k, len(nums)):
        window_sum += nums[i] - nums[i - k]
        if window_sum > best:
            best = window_sum
    return best


def longest_unique_substring(s: str) -> int:
    """Return the length of the longest substring without repeated chars.

    A variable-size sliding window: expand the right edge, and whenever a
    character repeats inside the window, jump the left edge past its
    previous occurrence.
    """
    last_seen: dict[str, int] = {}
    left = 0
    best = 0
    for right, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1
        last_seen[ch] = right
        best = max(best, right - left + 1)
    return best


if __name__ == "__main__":
    # Fixed-size window: best 3 consecutive elements of [2,1,5,1,3,2] is 5+1+3.
    assert max_window_sum([2, 1, 5, 1, 3, 2], 3) == 9
    assert max_window_sum([1, 2, 3, 4], 4) == 10
    assert max_window_sum([-1, -2, -3], 2) == -3
    assert max_window_sum([5], 1) == 5

    # Variable-size window: longest substring without repeats.
    assert longest_unique_substring("abcabcbb") == 3  # "abc"
    assert longest_unique_substring("bbbbb") == 1     # "b"
    assert longest_unique_substring("pwwkew") == 3    # "wke"
    assert longest_unique_substring("") == 0

    print("max_window_sum([2, 1, 5, 1, 3, 2], 3) =", max_window_sum([2, 1, 5, 1, 3, 2], 3))
    print('longest_unique_substring("abcabcbb") =', longest_unique_substring("abcabcbb"))
    print("All tests passed.")
