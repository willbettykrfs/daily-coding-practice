"""Day 23: merge intervals.

Given a list of [start, end] intervals, merge all overlapping or
touching intervals and return the result sorted by start.
"""


def merge_intervals(intervals):
    if not intervals:
        return []

    ordered = sorted(intervals, key=lambda interval: interval[0])
    merged = [list(ordered[0])]

    for start, end in ordered[1:]:
        last = merged[-1]
        if start <= last[1]:  # overlaps or touches the previous interval
            last[1] = max(last[1], end)
        else:
            merged.append([start, end])

    return merged


if __name__ == "__main__":
    assert merge_intervals([]) == []
    assert merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]) == [
        [1, 6],
        [8, 10],
        [15, 18],
    ]
    assert merge_intervals([[1, 4], [4, 5]]) == [[1, 5]]
    assert merge_intervals([[5, 7], [1, 3], [2, 4]]) == [[1, 4], [5, 7]]
    assert merge_intervals([[1, 10], [2, 3], [4, 5]]) == [[1, 10]]
    print("All merge intervals tests passed.")
