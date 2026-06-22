from utils.session import get_current_user


def admin_required(function):
    def wrapper(*args, **kwargs):
        user = get_current_user()

        if user is None:
            print("Please login first.")
            return

        if user["role"] != "admin":
            print("Access denied. Admin only.")
            return

        return function(*args, **kwargs)

    return wrapper


def guest_required(function):
    def wrapper(*args, **kwargs):
        user = get_current_user()

        if user is None:
            print("Please login first.")
            return

        if user["role"] != "guest":
            print("Access denied. Guest only.")
            return

        return function(*args, **kwargs)

    return wrapper