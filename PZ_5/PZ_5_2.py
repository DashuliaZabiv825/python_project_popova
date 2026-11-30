# Функция DigitCountSum(K, C, S) находит количество C цифр целого
# положительного числа K, а также их сумму S.
# Находим количество и сумму цифр для каждого из пяти данных чисел.
def digit_count_sum(x):
    c = 0
    s = 0
    while x > 0:
        x, d = divmod(x, 10)
        s += d
        c += 1
    return c, s


i = 1
while i <= 5:
    k = input("Введите целое положительное число: ")
    while type(k) != int:  # обработка исключений
        try:
            k = int(k)
            if k <= 0:
                raise ValueError
        except ValueError:
            print("Неправильно ввели!")
            k = input("Введите целое положительное число: ")

    count, total = digit_count_sum(k)
    print("Количество цифр:", count, "Сумма цифр:", total)
    i += 1
