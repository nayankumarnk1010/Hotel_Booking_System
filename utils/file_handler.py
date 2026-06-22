import os
from datetime import datetime


os.makedirs("backups", exist_ok=True)


def save_booking_receipt(booking_id, user_name, hotel_name, room_type, check_in, check_out, price):
    receipt = f"""
---------------- BOOKING RECEIPT ----------------
Booking ID : {booking_id}
Guest Name : {user_name}
Hotel Name : {hotel_name}
Room Type  : {room_type}
Check In   : {check_in}
Check Out  : {check_out}
Price      : Rs. {price}
Date       : {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
-------------------------------------------------

"""

    with open("backups/booking_receipts.txt", "a", encoding="utf-8") as file:
        file.write(receipt)