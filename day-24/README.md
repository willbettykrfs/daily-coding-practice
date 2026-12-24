# Day 24: dynamic programming

Two small dynamic programming exercises:

- `climb_stairs(n)` — number of ways to climb `n` steps taking 1 or 2
  steps at a time. Ways to reach step `i` equal ways(`i-1`) + ways(`i-2`);
  keeping only the last two values gives O(n) time and O(1) extra space.
- `coin_change(coins, amount)` — fewest coins that make `amount`, or `-1`
  if impossible. `dp[a]` holds the fewest coins for amount `a`, built up
  from smaller amounts, so it beats the greedy choice (e.g. coins
  `[1, 3, 4]`, amount `6` is `3 + 3`, not `4 + 1 + 1`).

## Run

```bash
python3 day-24/dynamic_programming.py
```

The script runs a few `assert` self-tests and prints the results.
