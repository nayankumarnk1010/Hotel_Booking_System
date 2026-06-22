from database.connection import get_connection
from utils.session import get_current_user
from utils.validators import validate_date, is_valid_checkout
from utils.decorators import admin_required, guest_required
from utils.file_handler import save_booking_receipt
from utils.logger import log_info, log_error


@guest_required
def book_room():
    print("\n--- Book Room ---")

    user = get_current_user()

    room_id = input("Enter Room ID: ")
    check_in = input("Enter check-in date (YYYY-MM-DD): ")
    check_out = input("Enter check-out date (YYYY-MM-DD): ")

    if not room_id.isdigit():
        print("Room ID must be a number.")
        return

    if not validate_date(check_in):
        print("Invalid check-in date format.")
        return

    if not validate_date(check_out):
        print("Invalid check-out date format.")
        return

    if not is_valid_checkout(check_in, check_out):
        print("Check-out date must be after check-in date.")
        return

    connection = get_connection()

    if connection is None:
        print("Database connection error.")
        return

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        room_query = """
        SELECT 
            rooms.room_id,
            rooms.room_type,
            rooms.price,
            rooms.is_available,
            hotels.hotel_name
        FROM rooms
        JOIN hotels ON rooms.hotel_id = hotels.hotel_id
        WHERE rooms.room_id = %s
        """

        cursor.execute(room_query, (room_id,))
        room = cursor.fetchone()

        if room is None:
            print("Room not found.")
            return

        if not room["is_available"]:
            print("Room is not available.")
            return

        booking_query = """
        INSERT INTO bookings (user_id, room_id, check_in, check_out, status)
        VALUES (%s, %s, %s, %s, %s)
        """

        booking_values = (
            user["user_id"],
            room_id,
            check_in,
            check_out,
            "Booked"
        )

        cursor.execute(booking_query, booking_values)

        booking_id = cursor.lastrowid

        update_room_query = """
        UPDATE rooms
        SET is_available = FALSE
        WHERE room_id = %s
        """

        cursor.execute(update_room_query, (room_id,))

        connection.commit()

        save_booking_receipt(
            booking_id,
            user["name"],
            room["hotel_name"],
            room["room_type"],
            check_in,
            check_out,
            room["price"]
        )

        print("Room booked successfully.")
        print(f"Your Booking ID is: {booking_id}")

        log_info(f"Room booked. Booking ID: {booking_id}")

    except Exception as error:
        connection.rollback()
        print("Booking failed:", error)
        log_error(f"Booking failed: {error}")

    finally:
        if cursor:
            cursor.close()
        connection.close()


@guest_required
def my_bookings():
    print("\n--- My Bookings ---")

    user = get_current_user()

    connection = get_connection()

    if connection is None:
        print("Database connection error.")
        return

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
        SELECT 
            bookings.booking_id,
            bookings.check_in,
            bookings.check_out,
            bookings.status,
            rooms.room_type,
            rooms.price,
            hotels.hotel_name,
            hotels.location
        FROM bookings
        JOIN rooms ON bookings.room_id = rooms.room_id
        JOIN hotels ON rooms.hotel_id = hotels.hotel_id
        WHERE bookings.user_id = %s
        """

        cursor.execute(query, (user["user_id"],))
        bookings = cursor.fetchall()

        if not bookings:
            print("No bookings found.")
            return

        for booking in bookings:
            print("--------------------------------")
            print(f"Booking ID : {booking['booking_id']}")
            print(f"Hotel Name : {booking['hotel_name']}")
            print(f"Location   : {booking['location']}")
            print(f"Room Type  : {booking['room_type']}")
            print(f"Price      : Rs. {booking['price']}")
            print(f"Check In   : {booking['check_in']}")
            print(f"Check Out  : {booking['check_out']}")
            print(f"Status     : {booking['status']}")

    except Exception as error:
        print("Failed to fetch bookings:", error)
        log_error(f"Failed to fetch user bookings: {error}")

    finally:
        if cursor:
            cursor.close()
        connection.close()


@guest_required
def cancel_booking():
    print("\n--- Cancel Booking ---")

    user = get_current_user()

    booking_id = input("Enter Booking ID to cancel: ")

    if not booking_id.isdigit():
        print("Booking ID must be a number.")
        return

    connection = get_connection()

    if connection is None:
        print("Database connection error.")
        return

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        check_query = """
        SELECT booking_id, room_id, status
        FROM bookings
        WHERE booking_id = %s AND user_id = %s
        """

        cursor.execute(check_query, (booking_id, user["user_id"]))
        booking = cursor.fetchone()

        if booking is None:
            print("Booking not found.")
            return

        if booking["status"] == "Cancelled":
            print("Booking is already cancelled.")
            return

        cancel_query = """
        UPDATE bookings
        SET status = %s
        WHERE booking_id = %s
        """

        cursor.execute(cancel_query, ("Cancelled", booking_id))

        update_room_query = """
        UPDATE rooms
        SET is_available = TRUE
        WHERE room_id = %s
        """

        cursor.execute(update_room_query, (booking["room_id"],))

        connection.commit()

        print("Booking cancelled successfully.")
        log_info(f"Booking cancelled. Booking ID: {booking_id}")

    except Exception as error:
        connection.rollback()
        print("Cancellation failed:", error)
        log_error(f"Cancellation failed: {error}")

    finally:
        if cursor:
            cursor.close()
        connection.close()


@admin_required
def view_all_bookings():
    print("\n--- All Bookings ---")

    connection = get_connection()

    if connection is None:
        print("Database connection error.")
        return

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
        SELECT 
            bookings.booking_id,
            users.name,
            users.email,
            hotels.hotel_name,
            hotels.location,
            rooms.room_type,
            rooms.price,
            bookings.check_in,
            bookings.check_out,
            bookings.status
        FROM bookings
        JOIN users ON bookings.user_id = users.user_id
        JOIN rooms ON bookings.room_id = rooms.room_id
        JOIN hotels ON rooms.hotel_id = hotels.hotel_id
        """

        cursor.execute(query)
        bookings = cursor.fetchall()

        if not bookings:
            print("No bookings found.")
            return

        for booking in bookings:
            print("--------------------------------")
            print(f"Booking ID : {booking['booking_id']}")
            print(f"Guest Name : {booking['name']}")
            print(f"Email      : {booking['email']}")
            print(f"Hotel Name : {booking['hotel_name']}")
            print(f"Location   : {booking['location']}")
            print(f"Room Type  : {booking['room_type']}")
            print(f"Price      : Rs. {booking['price']}")
            print(f"Check In   : {booking['check_in']}")
            print(f"Check Out  : {booking['check_out']}")
            print(f"Status     : {booking['status']}")

    except Exception as error:
        print("Failed to fetch all bookings:", error)
        log_error(f"Failed to fetch all bookings: {error}")

    finally:
        if cursor:
            cursor.close()
        connection.close()