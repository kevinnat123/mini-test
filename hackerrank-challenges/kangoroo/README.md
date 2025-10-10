# 🦘 Kangaroo

[HackerRank - Kangaroo](https://www.hackerrank.com/challenges/kangaroo/problem?isFullScreen=true)

This folder contains a Python solution for the **"Kangaroo"** problem from HackerRank’s _Algorithms > Implementation_ category.

## 📌 Description

![Kangoroo Illustration](image.png)

Two kangaroos are jumping along a number line.

- Kangaroo 1 starts at position `x1` and jumps `v1` meters per jump.
- Kangaroo 2 starts at position `x2` and jumps `v2` meters per jump.

The goal is to determine **if both kangaroos will land at the same position after the same number of jumps**.

You must print `"YES"` if they meet, or `"NO"` if they will never land on the same location.

### Example:

```python
from Kangaroo import kangaroo

print(kangaroo(0, 3, 4, 2))  # Output: YES
print(kangaroo(0, 2, 5, 3))  # Output: NO
```

## 🧠 Approach

Each kangaroo's position after `n` jumps can be expressed as:

```
Kangaroo 1 → x1 + n * v1
Kangaroo 2 → x2 + n * v2
```

They meet when:

```
x1 + nv1 = x2 + nv2
```

## 💡 Notes

- All solutions are written in **Python 3**.
- This problem is **publicly available** on HackerRank.
- This repository is intended for **educational and learning purposes**.
