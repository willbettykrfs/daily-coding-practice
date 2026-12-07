"""Day 7: 词频统计（word frequency）。

用字典统计一段文本里每个单词出现的次数，并找出最常见的单词。
单词统一转小写，标点符号按分隔符处理。
"""

import re
from collections import Counter


def count_words(text: str) -> dict[str, int]:
    """返回 text 里每个单词的出现次数（字典，键为小写单词）。"""
    words = re.findall(r"[a-z0-9]+", text.lower())
    return dict(Counter(words))


def most_common(text: str, n: int = 3) -> list[tuple[str, int]]:
    """返回 text 里出现次数最多的前 n 个单词，按次数从多到少排列。"""
    counts = count_words(text)
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:n]


assert count_words("") == {}
assert count_words("Hello hello HELLO") == {"hello": 3}
assert count_words("one two, two three three three.") == {
    "one": 1,
    "two": 2,
    "three": 3,
}
assert most_common("a b a c b a", 2) == [("a", 3), ("b", 2)]
assert most_common("x y z", 5) == [("x", 1), ("y", 1), ("z", 1)]

if __name__ == "__main__":
    sample = "the cat sat on the mat, the cat slept"
    print(count_words(sample))
    print(most_common(sample, 2))
