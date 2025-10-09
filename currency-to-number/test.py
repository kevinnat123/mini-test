from CurrencyToNumber import text_to_number

test_case = [
    "Seratus dua puluh lima ribu empat ratus lima belas",
    "Empat puluh tujuh juta sembilan ratus sembilan puluh enam ribu sebelas",
    "Tujuh puluh ribu lima puluh sembilan",
    "Satu juta seratus sebelas ribu sebelas",
    "Sepuluh juta",
    "Sembilan belas juta delapan puluh ribu"
]

print(f"{'Number Text':<100}{'Digits':<15}")
divider = ""
for x in range(115):
    divider += "="
print(divider)

for text in test_case:
    print(f"{text:<100}{text_to_number(text)}")