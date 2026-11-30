# Дано целое число N (>0). Если оно является степенью числа 3,
# то вывести TRUE, если не является — вывести FALSE.
n = input("Введите N (больше 0): ")
while type(n) != int:  # обработка исключений
    try:
        n = int(n)
        if n <= 0:
            raise ValueError
    except ValueError:
        print("Неправильно ввели!")
        n = input("Введите N (больше 0): ")

# Делим на 3, пока делится без остатка. Для степени тройки останется 1
a = n
while a % 3 == 0:
    a //= 3

print("TRUE" if a == 1 else "FALSE")
