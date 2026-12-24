"""Day 24: dynamic programming.

Climbing stairs: each time you can climb 1 or 2 steps.
How many distinct ways are there to reach the top of n steps?

The number of ways to reach step i is ways(i-1) + ways(i-2),
so we build the answer up from small subproblems instead of
recomputing them with plain recursion. Only the last two
values are needed, giving O(n) time and O(1) extra space.
"""


def climb_stairs(n: int) -> int:
    """Return the number of distinct ways to climb n steps."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n <= 1:
        return 1
    prev, curr = 1, 1  # ways to reach step 0 and step 1
    for _ in range(2, n + 1):
        prev, curr = curr, prev + curr
    return curr


def coin_change(coins: list[int], amount: int) -> int:
    """Return the fewest coins needed to make amount, or -1.

    dp[a] is the fewest coins that make amount a; each amount
    is built from smaller amounts already solved.
    """
    unreachable = amount + 1
    dp = [0] + [unreachable] * amount
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a:
                dp[a] = min(dp[a], dp[a - coin] + 1)
    return dp[amount] if dp[amount] != unreachable else -1


if __name__ == "__main__":
    assert climb_stairs(0) == 1
    assert climb_stairs(1) == 1
    assert climb_stairs(2) == 2
    assert climb_stairs(3) == 3
    assert climb_stairs(5) == 8
    assert climb_stairs(10) == 89

    assert coin_change([1, 2, 5], 11) == 3  # 5 + 5 + 1
    assert coin_change([2], 3) == -1
    assert coin_change([1], 0) == 0
    assert coin_change([1, 3, 4], 6) == 2  # 3 + 3, not greedy 4 + 1 + 1

    print("climb_stairs(10) =", climb_stairs(10))
    print("coin_change([1, 2, 5], 11) =", coin_change([1, 2, 5], 11))
    print("All tests passed.")
