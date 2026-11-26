# Даны числа x, y. Проверить истинность высказывания:
# «Точка с координатами (x, y) лежит во второй координатной четверти».

def check_point(x, y):
    return x < 0 and y > 0


x = float(input("Введите x: "))
y = float(input("Введите y: "))

print(check_point(x, y))