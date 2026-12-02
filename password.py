SPECIAL_CHARACTERS = "!?@#$%&*+-_."


def is_long_enough(password):
    return len(password) >= 8


def has_number(password):
    return any(c.isdigit() for c in password)


def has_uppercase(password):
    return any(c.isupper() for c in password)


def has_special_character(password):
    return any(c in SPECIAL_CHARACTERS for c in password)


RULES = [
    (is_long_enough, "mindestens 8 Zeichen"),
    (has_number, "mindestens eine Ziffer"),
    (has_uppercase, "mindestens ein Grossbuchstabe"),
    (has_special_character, "mindestens ein Sonderzeichen"),
]


def check_password(password):
    if not isinstance(password, str):
        raise TypeError("password must be a string")
    return [message for check, message in RULES if not check(password)]
