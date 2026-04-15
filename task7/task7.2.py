import random

num = []

for i in range(1, 6):
    a = random.randint(1, 5)
    num.append(a)

print("Числа: ", num)

repeat = []

for i in num:
    if num.count(i) > 1 and i not in repeat:
        repeat.append(i)

print("Повторяющиеся числа: ", repeat)