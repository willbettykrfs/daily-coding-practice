# Day 16: Sliding Window

Two classic sliding-window exercises:

1. `max_window_sum(nums, k)` — the largest sum of any `k` consecutive
   elements. Sum the first window once, then slide it one step at a time:
   add the element entering on the right, subtract the element leaving on
   the left. Each step is O(1), so the whole scan is O(n) instead of the
   O(n·k) of re-summing every window.
2. `longest_unique_substring(s)` — the length of the longest substring
   without repeated characters. A variable-size window expands on the
   right; when a character repeats inside the window, the left edge jumps
   just past its previous occurrence (tracked in a dictionary).

Both functions are checked with `assert` self-tests in the script.

## Run

```bash
python3 day-16/sliding_window.py
```

Expected output:

```text
max_window_sum([2, 1, 5, 1, 3, 2], 3) = 9
longest_unique_substring("abcabcbb") = 3
All tests passed.
```
