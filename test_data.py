
courier_missing_fields_payloads = [
    {},  # нет данных
    {"login": "test"},  # нет пароля и имени
    {"password": "1234"},  # нет логина
    {"firstName": "John"}  # нет логина и пароля
]


login_missing_fields_payloads = [
    ("", "", "Недостаточно данных для входа"),
    ("test", "", "Недостаточно данных для входа"),
    ("", "12345", "Недостаточно данных для входа"),
]


login_wrong_credentials_payloads = [
    ("unknown_user_123", "wrongpass"),
    ("no_such_login", "12345"),
    ("valid_login_but_wrong", "wrong"),
]
