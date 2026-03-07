place = int(input("Введите номер места: "))
if place < 1 or place > 54:
    print("Ошибка")
else:
    if place % 2 == 0:
        print("Ваше место: верхнее", end=" ")
    else:
        print("Ваше место: нижнее", end = " ")
    if place <= 36:
        print("в купе")
    else:
        print("боковое")