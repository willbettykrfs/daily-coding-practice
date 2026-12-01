"""Day 1: 回文判断（palindrome check）。

判断一个字符串忽略大小写、空格和标点后，正读反读是否相同。
"""


def is_palindrome(s: str) -> bool:
    cleaned = "".join(ch.lower() for ch in s if ch.isalnum())
    return cleaned == cleaned[::-1]


assert is_palindrome("racecar") is True
assert is_palindrome("RaceCar") is True
assert is_palindrome("A man, a plan, a canal: Panama") is True
assert is_palindrome("hello") is False
assert is_palindrome("") is True
assert is_palindrome("a") is True

if __name__ == "__main__":
    for sample in ["racecar", "A man, a plan, a canal: Panama", "hello"]:
        print(f"{sample!r} -> {is_palindrome(sample)}")
