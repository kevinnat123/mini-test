# Text-to-Number Conversion (Indonesian)

This folder contains a Python module that converts numbers written in **Indonesian words** into numeric (integer) format.

## 📌 Description

The main functionality is to take a sentence representing a number in Indonesian
(e.g., `"Satu juta seratus sebelas ribu sebelas"`) and return its numeric equivalent (`1111011`).

This can be useful in:

- Processing user inputs in chatbots or forms
- Digitizing financial or official documents
- Building language-aware tools for Indonesian users

✅ **Example:**

```python
from CurrencyToNumber import text_to_number

result = text_to_number("Satu juta seratus sebelas ribu sebelas")
print(result)  # Output: 1111011
```
