password = input("Придумайте пароль: ")
password_confirm = input("Подтвердите пароль: ")
if password == password_confirm:
    print("Пароль принят")
else:
    print("Пароль не принят")