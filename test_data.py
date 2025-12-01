
courier_missing_fields_payloads = [
    {},
    {"login": "test"},
    {"password": "1234"},
    {"firstName": "John"}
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

colors_for_order = [
    ["BLACK"],
    ["GREY"],
    ["BLACK", "GREY"],
    [],  # без цвета
]
