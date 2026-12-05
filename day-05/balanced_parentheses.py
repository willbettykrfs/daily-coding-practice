"""Day 5: balanced parentheses check (括号匹配检查)

用栈判断一个字符串里的括号是否全部正确配对闭合。
支持圆括号 ()、方括号 []、花括号 {} 三种。
"""

PAIRS = {")": "(", "]": "[", "}": "{"}
OPENING = set(PAIRS.values())


def is_balanced(text: str) -> bool:
    """如果 text 里的括号全部正确配对闭合，返回 True，否则返回 False。

    忽略非括号字符；空字符串视为已配对。
    遇到右括号时，栈顶必须是与之配对的左括号，否则不配对。
    结束时栈必须为空，否则有多余的左括号未闭合。
    """
    stack: list[str] = []
    for char in text:
        if char in OPENING:
            stack.append(char)
        elif char in PAIRS:
            if not stack or stack.pop() != PAIRS[char]:
                return False
    return not stack


if __name__ == "__main__":
    # 自测
    assert is_balanced("") is True
    assert is_balanced("()") is True
    assert is_balanced("([])") is True
    assert is_balanced("{[()]}") is True
    assert is_balanced("a + (b * [c - {d}])") is True
    assert is_balanced("(") is False
    assert is_balanced(")") is False
    assert is_balanced("([)]") is False
    assert is_balanced("{[}") is False
    assert is_balanced("((())") is False
    assert is_balanced("())") is False
    assert is_balanced("hello") is True
    print("All tests passed.")
    print(is_balanced("{[()]}"), is_balanced("([)]"))
