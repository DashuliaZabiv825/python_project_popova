# Даны два целых числа A и B (A < B).
# Вывести в порядке возрастания все целые числа
# от A до B включительно, а также их количество.

def print_numbers(a, b):
    count = 0

    for number in range(a, b + 1):
        print(number)
        count += 1

    print("Количество чисел:", count)


try:
    a = int(input("Введите A: "))
    b = int(input("Введите B: "))

    if a < b:
        print_numbers(a, b)
    else:
        print("Ошибка! A должно быть меньше B.")

except ValueError:
    print("Ошибка! Введите целые числа.")