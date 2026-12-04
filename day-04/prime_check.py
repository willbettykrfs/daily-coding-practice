"""Day 4: 素数判断 (prime number check)

判断一个整数是否为素数（质数），并列出区间内的所有素数。
"""


def is_prime(n: int) -> bool:
    """如果 n 是素数返回 True，否则返回 False。

    素数是大于 1 且只有 1 和自身两个正因数的整数。
    只需试除到 sqrt(n) 即可：若 n 有大于 sqrt(n) 的因数，
    则必有小于 sqrt(n) 的配对因数。
    """
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def primes_up_to(limit: int) -> list[int]:
    """返回 [2, limit] 区间内的所有素数。"""
    return [n for n in range(2, limit + 1) if is_prime(n)]


if __name__ == "__main__":
    # 自测
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(97) is True
    assert is_prime(0) is False
    assert is_prime(1) is False
    assert is_prime(-7) is False
    assert is_prime(4) is False
    assert is_prime(100) is False
    assert is_prime(9) is False
    assert primes_up_to(10) == [2, 3, 5, 7]
    assert primes_up_to(1) == []
    print("All tests passed.")
    print(primes_up_to(30))
    print(is_prime(97), is_prime(100))
