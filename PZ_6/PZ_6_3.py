# Даны множества A и B, состоящие соответственно из N1 и N2 точек
# (точки заданы своими координатами x, y). Найти минимальное расстояние
# между точками этих множеств и сами точки, расположенные на этом
# расстоянии (вначале выводится точка из A, затем точка из B).
# Расстояние R = sqrt((x2 - x1)^2 + (y2 - y1)^2).
# Для каждого множества используются два списка: абсциссы и ординаты.
import math
import random

n1 = input('Введите количество точек в A: ')
while type(n1) != int:  # обработка исключений
    try:
        n1 = int(n1)
        if n1 <= 0:
            raise ValueError
    except ValueError:
        print('Неправильно ввели!')
        n1 = input('Введите количество точек в A: ')

n2 = input('Введите количество точек в B: ')
while type(n2) != int:
    try:
        n2 = int(n2)
        if n2 <= 0:
            raise ValueError
    except ValueError:
        print('Неправильно ввели!')
        n2 = input('Введите количество точек в B: ')

xa = []
ya = []
xb = []
yb = []
for i in range(n1):
    xa.append(random.randint(-20, 20))
    ya.append(random.randint(-20, 20))
for i in range(n2):
    xb.append(random.randint(-20, 20))
    yb.append(random.randint(-20, 20))

print('Абсциссы A:', xa)
print('Ординаты A:', ya)
print('Абсциссы B:', xb)
print('Ординаты B:', yb)

# Перебираем все пары точек и запоминаем самую близкую
r_min = math.sqrt((xb[0] - xa[0]) ** 2 + (yb[0] - ya[0]) ** 2)
ia, ib = 0, 0
for i in range(n1):
    for j in range(n2):
        r = math.sqrt((xb[j] - xa[i]) ** 2 + (yb[j] - ya[i]) ** 2)
        if r < r_min:
            r_min = r
            ia, ib = i, j

print('Минимальное расстояние:', round(r_min, 3))
print('Точка из A:', xa[ia], ya[ia])
print('Точка из B:', xb[ib], yb[ib])
