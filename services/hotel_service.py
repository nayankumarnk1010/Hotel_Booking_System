from database.connection import get_connection
from utils.validators import validate_non_empty
from utils.decorators import admin_required
from utils.logger import log_info, log_error


@admin_required
def add_hotel():
    print("\n--- Add Hotel ---")

    hotel_name = input("Enter hotel name: ")
    location = input("Enter location: ")
    rating = input("Enter rating: ")

    if not validate_non_empty(hotel_name):
        print("Hotel name cannot be empty.")
        return

    if not validate_non_empty(location):
        print("Location cannot be empty.")
        return

    try:
        rating = float(rating)
    except ValueError:
        print("Rating must be a number.")
        return

    connection = get_connection()

    if connection is None:
        print("Database connection error.")
        return

    try:
        cursor = connection.cursor()

        query = """
        INSERT INTO hotels (hotel_name, location, rating)
        VALUES (%s, %s, %s)
        """

        values = (hotel_name, location, rating)

        cursor.execute(query, values)
        connection.commit()

        print("Hotel added successfully.")
        log_info(f"Hotel added: {hotel_name}")

    except Exception as error:
        print("Failed to add hotel:", error)
        log_error(f"Failed to add hotel: {error}")

    finally:
        cursor.close()
        connection.close()


def view_hotels():
    print("\n--- Available Hotels ---")

    connection = get_connection()

    if connection is None:
        print("Database connection error.")
        return

    try:
        cursor = connection.cursor(dictionary=True)

        query = "SELECT * FROM hotels"
        cursor.execute(query)

        hotels = cursor.fetchall()

        if not hotels:
            print("No hotels found.")
            return

        for hotel in hotels:
            print("--------------------------------")
            print(f"Hotel ID : {hotel['hotel_id']}")
            print(f"Name     : {hotel['hotel_name']}")
            print(f"Location : {hotel['location']}")
            print(f"Rating   : {hotel['rating']}")

    except Exception as error:
        print("Failed to fetch hotels:", error)
        log_error(f"Failed to fetch hotels: {error}")

    finally:
        cursor.close()
        connection.close()