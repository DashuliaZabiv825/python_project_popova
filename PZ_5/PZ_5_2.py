# Описать функцию DigitCountSum(K, C, S),
# находящую количество C цифр целого положительного
# числа K, а также их сумму S.
# Найти количество и сумму цифр для пяти чисел.

def digit_count_sum(k):
    count = 0
    total = 0

    while k > 0:
        digit = k % 10
        count += 1
        total += digit
        k //= 10

    return count, total


try:
    for i in range(5):
        k = int(input("Введите положительное число: "))

        if k > 0:
            c, s = digit_count_sum(k)

            print("Количество цифр:", c)
            print("Сумма цифр:", s)
        else:
            print("Ошибка! Число должно быть положительным.")

except ValueError:
    print("Ошибка! Введите целое число.")