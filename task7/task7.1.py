import random

num = []

for i in range(1, 6):
    a = random.randint(1, 5)
    num.append(a)

num_man = int(input("Введите ваше число: "))

if num_man in num:
    print("Числа: ", num, "Поздравляю, Вы угадали число!")
else:
    print("Числа: ", num, "Нет такого числа!")