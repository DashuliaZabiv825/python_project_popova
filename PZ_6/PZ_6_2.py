# Даны два списка A и B одинакового размера N. Сформировать новый список C
# того же размера, каждый элемент которого равен максимальному
# из элементов списков A и B.
import random

n = input('Введите размер списков: ')
while type(n) != int:  # обработка исключений
    try:
        n = int(n)
        if n <= 0:
            raise ValueError
    except ValueError:
        print('Неправильно ввели!')
        n = input('Введите размер списков: ')

a = []
b = []
c = []
for i in range(n):
    a.append(random.randint(-50, 50))
    b.append(random.randint(-50, 50))

print('Список A:', a)
print('Список B:', b)

for i in range(n):
    c.append(a[i] if a[i] > b[i] else b[i])

print('Список C:', c)
