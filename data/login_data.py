login_test_data = [
    ("student", "Password123", "Logged In Successfully"),
    ("student", "WrongPassword", "Your password is invalid!"),
    ("wronguser", "Password123", "Your username is invalid!"),
    ("", "Password123", "Your username is invalid!"),
    ("student", "", "Your password is invalid!"),
    ("", "", "Your username is invalid!")
]