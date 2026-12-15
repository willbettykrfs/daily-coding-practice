# Day 15：异位词判断

主题：判断两个字符串是不是异位词（字母组成相同、顺序不同，如 listen / silent）。

做法：先把两个字符串转成小写并去掉空格，长度不同直接返回 False；再用 `Counter` 统计每个字符的出现次数，两边计数一致就是异位词。这样 "Dormitory" 和 "dirty room" 也能判为异位词。时间复杂度 O(n)。

运行方法：

```bash
python3 day-15/anagram_check.py
```

文件里的 `assert` 会自测大小写、空格、重复字母、长度不同和空字符串等情况。
