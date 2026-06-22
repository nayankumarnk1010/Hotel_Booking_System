from services.auth_service import register, login, logout
from services.hotel_service import add_hotel, view_hotels
from services.room_service import add_room, view_rooms
from services.booking_service import book_room, my_bookings, cancel_booking, view_all_bookings
from utils.session import get_current_user


def admin_menu():
    while True:
        print("\n========== ADMIN MENU ==========")
        print("1. Add Hotel")
        print("2. View Hotels")
        print("3. Add Room")
        print("4. View Rooms")
        print("5. View All Bookings")
        print("6. Logout")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_hotel()

        elif choice == "2":
            view_hotels()

        elif choice == "3":
            add_room()

        elif choice == "4":
            view_rooms()

        elif choice == "5":
            view_all_bookings()

        elif choice == "6":
            logout()
            break

        else:
            print("Invalid choice. Please try again.")


def guest_menu():
    while True:
        print("\n========== GUEST MENU ==========")
        print("1. View Hotels")
        print("2. View Rooms")
        print("3. Book Room")
        print("4. My Bookings")
        print("5. Cancel Booking")
        print("6. Logout")

        choice = input("Enter your choice: ")

        if choice == "1":
            view_hotels()

        elif choice == "2":
            view_rooms()

        elif choice == "3":
            book_room()

        elif choice == "4":
            my_bookings()

        elif choice == "5":
            cancel_booking()

        elif choice == "6":
            logout()
            break

        else:
            print("Invalid choice. Please try again.")


def main_menu():
    while True:
        print("\n========== HOTEL BOOKING SYSTEM ==========")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            register()

        elif choice == "2":
            user = login()

            if user:
                current_user = get_current_user()

                if current_user["role"] == "admin":
                    admin_menu()

                elif current_user["role"] == "guest":
                    guest_menu()

                else:
                    print("Invalid user role.")

        elif choice == "3":
            print("Thank you for using Hotel Booking System.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main_menu()