# Day 8：递归

主题：用递归实现阶乘和斐波那契数列。

做法：递归需要两样东西，一是基准情形（`factorial` 的 `n <= 1` 返回 1，`fibonacci` 的 `n <= 1` 返回 n），二是一步步向基准情形靠近的递归调用（`n * factorial(n - 1)`、`fibonacci(n - 1) + fibonacci(n - 2)`）。斐波那契用 `functools.lru_cache` 做记忆化，否则朴素递归会把大量子问题重复算很多遍。

运行方法：

```bash
python3 day-08/recursion.py
```

文件里的 `assert` 会自测阶乘的边界（0、1）和大值，以及斐波那契数列的前 8 项和第 20 项。
