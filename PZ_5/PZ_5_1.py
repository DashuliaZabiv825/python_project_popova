# Найти сумму чисел ряда 1, 2, 3, 4, ...
# от числа n до числа m.
# Суммирование оформить функцией с параметрами.
# Значения n и m программа должна запрашивать.

def find_sum(n, m):
    total = 0

    for number in range(n, m + 1):
        total += number

    return total


try:
    n = int(input("Введите n: "))
    m = int(input("Введите m: "))

    if n <= m:
        result = find_sum(n, m)
        print("Сумма чисел:", result)
    else:
        print("Ошибка! n должно быть меньше или равно m.")

except ValueError:
    print("Ошибка! Введите целые числа.")