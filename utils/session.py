current_user = None


def set_current_user(user):
    global current_user
    current_user = user


def get_current_user():
    return current_user


def clear_session():
    global current_user
    current_user = None


def is_logged_in():
    return current_user is not None