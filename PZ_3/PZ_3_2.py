# Даны целые числа a, b, c.
# Проверить истинность высказывания:
# «Существует треугольник со сторонами a, b, c».
a = input("Введите a: ")
while type(a) != int:  # обработка исключений
    try:
        a = int(a)
    except ValueError:
        print("Неправильно ввели!")
        a = input("Введите a: ")

b = input("Введите b: ")
while type(b) != int:
    try:
        b = int(b)
    except ValueError:
        print("Неправильно ввели!")
        b = input("Введите b: ")

c = input("Введите c: ")
while type(c) != int:
    try:
        c = int(c)
    except ValueError:
        print("Неправильно ввели!")
        c = input("Введите c: ")

# Стороны положительные и каждая меньше суммы двух других
t = a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a
print("Высказывание истинно" if t else "Высказывание ложно")
