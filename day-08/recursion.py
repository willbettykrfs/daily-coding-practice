"""Day 8: 递归（recursion）。

用递归实现阶乘和斐波那契数列。
递归的关键是：明确基准情形（不用再递归的最小输入），
以及每次调用都向基准情形靠近一步。
"""

from functools import lru_cache


def factorial(n: int) -> int:
    """返回 n!。n 为负数时报错。"""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n <= 1:
        return 1
    return n * factorial(n - 1)


@lru_cache(maxsize=None)
def fibonacci(n: int) -> int:
    """返回第 n 个斐波那契数（从 F(0)=0、F(1)=1 开始）。

    用 lru_cache 做记忆化，否则朴素递归会重复算很多次。
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


assert factorial(0) == 1
assert factorial(1) == 1
assert factorial(5) == 120
assert factorial(10) == 3628800
assert [fibonacci(n) for n in range(8)] == [0, 1, 1, 2, 3, 5, 8, 13]
assert fibonacci(20) == 6765

if __name__ == "__main__":
    print(f"5! = {factorial(5)}")
    print(f"F(10) = {fibonacci(10)}")
    print([fibonacci(n) for n in range(10)])
