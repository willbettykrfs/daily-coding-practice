"""Day 15: 异位词判断（anagram check）。

两个字符串如果字母组成完全相同、只是顺序不同，就是异位词，
例如 "listen" 和 "silent"。做法：先忽略大小写和空格，
再比较每个字符出现的次数是否一致。
"""

from collections import Counter


def _normalize(text: str) -> str:
    return "".join(text.lower().split())


def is_anagram(first: str, second: str) -> bool:
    a, b = _normalize(first), _normalize(second)
    if len(a) != len(b):
        return False
    return Counter(a) == Counter(b)


assert is_anagram("listen", "silent")
assert is_anagram("Dormitory", "dirty room")
assert is_anagram("aab", "aba")
assert not is_anagram("hello", "world")
assert not is_anagram("aab", "abb")
assert not is_anagram("abc", "abcd")
assert is_anagram("", "")

if __name__ == "__main__":
    print(is_anagram("listen", "silent"))
    print(is_anagram("hello", "world"))
