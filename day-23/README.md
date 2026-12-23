# Day 23: Merge Intervals

Merge all overlapping or touching `[start, end]` intervals.

## Approach

1. Sort the intervals by their start value.
2. Walk through them once, keeping the last merged interval.
3. If the next interval starts at or before the last interval's end,
   extend the last interval; otherwise append it as a new interval.

Sorting dominates the running time, so this is O(n log n) time and
O(n) extra space for the result.

## Run

```bash
python3 day-23/merge_intervals.py
```
