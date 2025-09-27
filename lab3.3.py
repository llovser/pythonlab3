z = str(input("Введіть речення: "))

words = z.split()
result = []

for w in words:
    if w.lower() != "привіт":
        result.append(w)

print("Слова без 'привіт':", " ".join(result))
