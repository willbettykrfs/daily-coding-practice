# Day 1：回文判断

主题：判断一个字符串是否是回文。

做法：先把字符串里不是字母或数字的字符去掉，并统一转成小写，再把处理后的字符串和它的反转比较，相等就是回文。

运行方法：

```bash
python3 day-01/palindrome_check.py
```

文件里的 `assert` 会自测几个例子，包括 `racecar`、`A man, a plan, a canal: Panama` 和 `hello`。
