def login():
    correct_username = "admin"
    correct_password = "12345"

    username = input("Введіть ім'я користувача: ")
    password = input("Введіть пароль: ")

    try:
        assert username == correct_username and password == correct_password, "Невірне ім'я користувача або пароль"
        print("Вхід виконано успішно")
    except AssertionError as e:
        print(e)


login()