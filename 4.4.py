color1 = input("Введите первый цвет: ")
color2 = input("Введите второй цвет: ")
if (color1 == "красный" and color2 == "синий") or (color2 == "красный" and color1 == "синий"):
    print("фиолетовый")
elif (color1 == "красный" and color2 == "желтый") or (color2 == "красный" and color1 == "желтый"):
    print("оранжевый")
elif (color1 == "синий" and color2 == "желтый") or (color2 == "синий" and color1 == "желтый"):
    print("зеленый")
elif color1 != "красный" or color1 != "синий" or color1 != "желтый" or color2 != "красный" or color2 != "синий" or color2 != "желтый":
    print("ошибка")