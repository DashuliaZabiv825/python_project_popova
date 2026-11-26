# Дано целое число N (> 0).
# Если оно является степенью числа 3,
# вывести TRUE, иначе вывести FALSE.

def check_power(n):
    while n % 3 == 0 and n > 1:
        n //= 3

    return n == 1


try:
    n = int(input("Введите N: "))

    if n > 0:
        if check_power(n):
            print("TRUE")
        else:
            print("FALSE")
    else:
        print("Ошибка! N должно быть больше 0.")

except ValueError:
    print("Ошибка! Введите целое число.")