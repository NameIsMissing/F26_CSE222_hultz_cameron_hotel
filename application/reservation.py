from datetime import date

from application.room import Room

# Reservation Info Needed:
# - Customer Information
#   - Name
#   - Email
#   - Phone Number
# - Room Type
# - Check-In Date
# - Check-Out Date

# This is only here temporarily, next milestone it will be put in its own data container
HOTEL = {
    "Ground Floor": {
        "KR": [Room("King Room", 101), Room("King Room", 102), Room("King Room", 103), Room("King Room", 104)],
        "TR": [Room("Twin Room", 105), Room("Twin Room", 106)],
        "DR": [Room("Deluxe King Room", 107), Room("Deluxe King Room", 108), Room("Deluxe King Room", 109), Room("Deluxe King Room", 110)],
        "CR": [Room("Corner King Room", 111), Room("Corner King Room", 112), Room("Corner King Room", 113), Room("Corner King Room", 114)],
        "CS": [Room("Corner Suite", 115), Room("Corner Suite", 116)]
    },
    "Floor 2": {
        "KR": [Room("King Room", 201), Room("King Room", 202), Room("King Room", 203), Room("King Room", 204)],
        "TR": [Room("Twin Room", 105), Room("Twin Room", 206)],
        "DR": [Room("Deluxe King Room", 207), Room("Deluxe King Room", 208), Room("Deluxe King Room", 209), Room("Deluxe King Room", 210)],
        "CR": [Room("Corner King Room", 211), Room("Corner King Room", 212), Room("Corner King Room", 213), Room("Corner King Room", 214)],
        "CS": [Room("Corner Suite", 215), Room("Corner Suite", 216)]
    },
    "Floor 3": {
        "KR": [Room("King Room", 301), Room("King Room", 302), Room("King Room", 303), Room("King Room", 304)],
        "TR": [Room("Twin Room", 305), Room("Twin Room", 306)],
        "DR": [Room("Deluxe King Room", 307), Room("Deluxe King Room", 308), Room("Deluxe King Room", 309), Room("Deluxe King Room", 310)],
        "CR": [Room("Corner King Room", 311), Room("Corner King Room", 312), Room("Corner King Room", 313), Room("Corner King Room", 314)],
        "CS": [Room("Corner Suite", 315), Room("Corner Suite", 316)]
    }
}

RESERVATIONS: list[Reservation] = []

class Reservation:
    def __init__(self, customer_info: dict, floor: str, type: str, check_in_date: date, check_out_date: date):
        self.name = customer_info.get("name")
        self.email = customer_info.get("email")
        self.phone_number = customer_info.get("phone_number")
        self.type = type
        self.floor = floor
        self.check_in_date = check_in_date
        self.check_out_date = check_out_date

        if self.floor not in HOTEL:
            raise ValueError(f"Invalid floor: {self.floor}")
        if self.type not in HOTEL[self.floor]:
            raise ValueError(f"Invalid room type: {self.type}")

        for room in HOTEL[self.floor][self.type]:
            if room.is_available(self.check_in_date, self.check_out_date):
                self.room = room
                room.book_room(self.check_in_date, self.check_out_date)
                RESERVATIONS.append(self)
                break

    @staticmethod
    def is_room_available(floor: str, type: str, check_in_date: date, check_out_date: date) -> bool:
        if floor not in HOTEL:
            raise ValueError(f"Invalid floor: {floor}")
        if type not in HOTEL[floor]:
            raise ValueError(f"Invalid room type: {type}")

        for room in HOTEL[floor][type]:
            if room.is_available(check_in_date, check_out_date):
                return True
        return False

    @staticmethod
    def get_reservations():
        return RESERVATIONS