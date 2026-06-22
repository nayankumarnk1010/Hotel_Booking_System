from database.connection import get_connection
from utils.validators import validate_non_empty
from utils.decorators import admin_required
from utils.logger import log_info, log_error


@admin_required
def add_room():
    print("\n--- Add Room ---")

    hotel_id = input("Enter hotel ID: ")
    room_type = input("Enter room type: ")
    price = input("Enter price: ")

    if not hotel_id.isdigit():
        print("Hotel ID must be a number.")
        return

    if not validate_non_empty(room_type):
        print("Room type cannot be empty.")
        return

    try:
        price = float(price)
    except ValueError:
        print("Price must be a number.")
        return

    connection = get_connection()

    if connection is None:
        print("Database connection error.")
        return

    try:
        cursor = connection.cursor()

        query = """
        INSERT INTO rooms (hotel_id, room_type, price, is_available)
        VALUES (%s, %s, %s, %s)
        """

        values = (hotel_id, room_type, price, True)

        cursor.execute(query, values)
        connection.commit()

        print("Room added successfully.")
        log_info(f"Room added: Hotel ID {hotel_id}, Type {room_type}")

    except Exception as error:
        print("Failed to add room:", error)
        log_error(f"Failed to add room: {error}")

    finally:
        cursor.close()
        connection.close()


def view_rooms():
    print("\n--- Available Rooms ---")

    connection = get_connection()

    if connection is None:
        print("Database connection error.")
        return

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
        SELECT 
            rooms.room_id,
            rooms.room_type,
            rooms.price,
            rooms.is_available,
            hotels.hotel_name,
            hotels.location
        FROM rooms
        JOIN hotels ON rooms.hotel_id = hotels.hotel_id
        """

        cursor.execute(query)
        rooms = cursor.fetchall()

        if not rooms:
            print("No rooms found.")
            return

        for room in rooms:
            print("--------------------------------")
            print(f"Room ID    : {room['room_id']}")
            print(f"Hotel Name : {room['hotel_name']}")
            print(f"Location   : {room['location']}")
            print(f"Room Type  : {room['room_type']}")
            print(f"Price      : Rs. {room['price']}")
            print(f"Available  : {'Yes' if room['is_available'] else 'No'}")

    except Exception as error:
        print("Failed to fetch rooms:", error)
        log_error(f"Failed to fetch rooms: {error}")

    finally:
        cursor.close()
        connection.close()