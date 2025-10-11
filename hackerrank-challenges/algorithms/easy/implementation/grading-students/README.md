# 🎓 Grading System

[HackerRank - Grading](https://www.hackerrank.com/challenges/grading/problem?isFullScreen=true)

This folder contains a simple Python function to automatically **adjust student grades** based on a specific grading policy.

## 📌 Description

The function takes a **list of integers** (each representing a student’s score from 0 to 100) and applies the following grading rules:

1. If a score is **less than 38**, it remains unchanged (as it's a failing grade).
2. If the difference between the **grade** and **the next multiple of 5** is less than 3, round grade up to the next multiple of 5
3. If the difference is **3 or more**, the score stays the same.

This grading system is commonly used to give students the benefit of the doubt when they're close to the next grading threshold.

✅ **Example:**

```python
from GradingStudents import gradingStudents

grades = [29, 54, 42, 89]
adjusted = gradingStudents(grades)
print(adjusted)  # Output: [29, 55, 42, 90]
```

## 🧠 Approach

1. Find the remainder using modulus.
2. If the remainder is less than or equal to 3 or the score is less than 38, leave it as is.
3. Otherwise, round the score.

## 💡 Notes

- All solutions are written in **Python 3**.
- This problem is **publicly available** on HackerRank.
- This repository is intended for **educational and learning purposes**.
