from datetime import date

from data.hotel_data import HotelData
from data.reservation_data import ReservationData

# Reservation Info Needed:
# - Customer Information
#   - Name
#   - Email
#   - Phone Number
# - Room Type
# - Check-In Date
# - Check-Out Date

# This is only here temporarily, next milestone it will be put in its own data container

class Reservation:
    def __init__(self, customer_info: dict, floor: str, type: str, check_in_date: date, check_out_date: date):
        self.name = customer_info.get("name")
        self.email = customer_info.get("email")
        self.phone_number = customer_info.get("phone_number")
        self.type = type
        self.floor = floor
        self.check_in_date = check_in_date
        self.check_out_date = check_out_date

        hotel = HotelData.hotel()
        reservations = ReservationData.resevations()

        if self.floor not in hotel:
            raise ValueError(f"Invalid floor: {self.floor}")
        if self.type not in hotel[self.floor]:
            raise ValueError(f"Invalid room type: {self.type}")

        for room in hotel[self.floor][self.type]:
            if room.is_room_available(self.check_in_date, self.check_out_date):
                self.room = room
                room.book_room(self.check_in_date, self.check_out_date)
                reservations.append(self)
                break

    @staticmethod
    def is_room_available(floor: str, type: str, check_in_date: date, check_out_date: date) -> bool:
        hotel = HotelData.hotel()

        if floor not in hotel:
            raise ValueError(f"Invalid floor: {floor}")
        if type not in hotel[floor]:
            raise ValueError(f"Invalid room type: {type}")

        for room in hotel[floor][type]:
            if room.is_room_available(check_in_date, check_out_date):
                return True
        return False