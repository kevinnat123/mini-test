# 🍎🍊 Fruit Fall Counter

[HackerRank - Apple and Orange](https://www.hackerrank.com/challenges/apple-and-orange/problem?isFullScreen=true)

This Python script calculates how many apples and oranges fall **within** a specific range (representing a house) based on their distances from their respective trees.

## 📌 Description

![illustration](image.png)

You are given:

- `s`: Start position of the house
- `t`: End position of the house
- `a`: Position of the apple tree
- `b`: Position of the orange tree
- `apples`: List of integers representing how far each apple falls from the apple tree
- `oranges`: List of integers representing how far each orange falls from the orange tree

The goal is to find out **how many apples** and **how many oranges** fall **within the range of the house** `[s, t]`.

### ✅ How it Works

1. **Calculate the landing position** of each fruit by adding the distance it falls to the position of its tree.
2. **Count how many** of those landing positions are within the range `[s, t]`.

## 🧪 Example

```python
from AppleAndOrange import countApplesAndOranges

s = 7
t = 11
a = 5
b = 15
apples = [-2, 2, 1]
oranges = [5, -6]

count = count_fruits(s, t, a, b, apples, oranges)
print(count) # Output: [1, 1]

```

### 🍏 Explanation:

- **Apple positions:**  
  `[5 + (-2), 5 + 2, 5 + 1]` → `[3, 7, 6]`  
  ✅ Only one apple lands in the house range `[7, 11]` → `7`

- **Orange positions:**  
  `[15 + 5, 15 + (-6)]` → `[20, 9]`  
  ✅ Only one orange lands in the house range `[7, 11]` → `9`

## 🧠 Approach

1. Determine the landing position of each fruit by add it with tree's position.
2. Check whether each fruit lands on the house.
3. Count the number of fruits that land on the house.

## 💡 Notes

- All solutions are written in **Python 3**.
- This problem is **publicly available** on HackerRank.
- This repository is intended for **educational and learning purposes**.
