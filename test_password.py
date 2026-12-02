from password import check_password


def test_valid_password_returns_empty_list():
    assert check_password("Sommer24!") == []

def test_too_short_returns_length_message():
    assert check_password("Ab1!") == ["mindestens 8 Zeichen"]

def test_missing_number_returns_digit_message():
    assert check_password("Sommmer!") == ["mindestens eine Ziffer"]

def test_missing_uppercase_returns_uppercase_message():
    assert check_password("sommer24!") == ["mindestens ein Grossbuchstabe"]

def test_missing_special_character_returns_special_message():
    assert check_password("Sommer24") == ["mindestens ein Sonderzeichen"]

def test_empty_password_returns_all_messages():
    assert check_password("") == [
        "mindestens 8 Zeichen",
        "mindestens eine Ziffer",
        "mindestens ein Grossbuchstabe",
        "mindestens ein Sonderzeichen",
    ]

def test_non_string_password_raises_type_error():
    try:
        check_password(12345678)
    except TypeError as e:
        assert str(e) == "password must be a string"
    else:
        assert False, "Expected TypeError was not raised"
