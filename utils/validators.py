from datetime import datetime


def validate_email(email):
    return "@" in email and "." in email


def validate_password(password):
    return len(password) >= 4


def validate_non_empty(value):
    return value.strip() != ""


def validate_date(date_text):
    try:
        datetime.strptime(date_text, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def is_valid_checkout(check_in, check_out):
    try:
        check_in_date = datetime.strptime(check_in, "%Y-%m-%d")
        check_out_date = datetime.strptime(check_out, "%Y-%m-%d")
        return check_out_date > check_in_date
    except ValueError:
        return False