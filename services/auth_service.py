from database.connection import get_connection
from utils.validators import validate_email, validate_password, validate_non_empty
from utils.session import set_current_user, clear_session
from utils.logger import log_info, log_error


def register():
    print("\n--- User Registration ---")

    name = input("Enter name: ")
    email = input("Enter email: ")
    password = input("Enter password: ")
    role = input("Enter role (admin/guest): ").lower()

    if not validate_non_empty(name):
        print("Name cannot be empty.")
        return

    if not validate_email(email):
        print("Invalid email format.")
        return

    if not validate_password(password):
        print("Password must be at least 4 characters.")
        return

    if role not in ["admin", "guest"]:
        print("Invalid role. Please enter admin or guest.")
        return

    connection = get_connection()

    if connection is None:
        print("Database connection error.")
        return

    try:
        cursor = connection.cursor()

        query = """
        INSERT INTO users (name, email, password, role)
        VALUES (%s, %s, %s, %s)
        """

        values = (name, email, password, role)

        cursor.execute(query, values)
        connection.commit()

        print("Registration successful.")
        log_info(f"New user registered: {email}")

    except Exception as error:
        print("Registration failed:", error)
        log_error(f"Registration failed: {error}")

    finally:
        cursor.close()
        connection.close()


def login():
    print("\n--- User Login ---")

    email = input("Enter email: ")
    password = input("Enter password: ")

    if not validate_email(email):
        print("Invalid email format.")
        return None

    connection = get_connection()

    if connection is None:
        print("Database connection error.")
        return None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
        SELECT * FROM users
        WHERE email = %s AND password = %s
        """

        cursor.execute(query, (email, password))
        user = cursor.fetchone()

        if user:
            set_current_user(user)
            print(f"Login successful. Welcome {user['name']}!")
            log_info(f"User logged in: {email}")
            return user

        else:
            print("Invalid email or password.")
            return None

    except Exception as error:
        print("Login failed:", error)
        log_error(f"Login failed: {error}")
        return None

    finally:
        cursor.close()
        connection.close()


def logout():
    clear_session()
    print("Logged out successfully.")
    log_info("User logged out.")