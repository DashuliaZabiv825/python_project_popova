# Даны два целых числа A и B (A < B). Вывести в порядке возрастания
# все целые числа, расположенные между A и B (включая сами числа A и B),
# а также количество N этих чисел.
a = input("Введите A: ")
while type(a) != int:  # обработка исключений
    try:
        a = int(a)
    except ValueError:
        print("Неправильно ввели!")
        a = input("Введите A: ")

b = input("Введите B (больше A): ")
while type(b) != int:
    try:
        b = int(b)
        if a >= b:
            raise ValueError
    except ValueError:
        print("Неправильно ввели!")
        b = input("Введите B (больше A): ")

n = 0
i = a
while i <= b:
    print(i, end=' ')
    i += 1
    n += 1

print()
print("Количество чисел N:", n)
