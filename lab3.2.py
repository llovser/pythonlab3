word = str(input("Введіть слово: "))

while len(word) == 0 or word.isdigit():
    word = str(input("Введіть ще раз це має бути слово: "))

count = 0

for i in range(len(word)):
    if word[i] not in word[:i]:
        count += 1

print("Кількість різних символів: ", count)
