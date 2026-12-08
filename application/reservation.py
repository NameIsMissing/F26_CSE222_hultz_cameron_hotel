import random

from datetime import date
from tkinter import messagebox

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

class Reservation:
    def __init__(self, customer_info: dict, floor: str, type: str, check_in_date: date, check_out_date: date):
        self.name: str = str(customer_info.get("name"))
        self.email: str = str(customer_info.get("email"))
        self.phone_number: str = str(customer_info.get("phone_number"))
        self.type: str = type
        self.floor: str = floor
        self.check_in_date: date = check_in_date
        self.check_out_date: date = check_out_date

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

    @staticmethod
    def example_data():
        customer_infos = [
            {"name": "John Doe", "email": "john.doe@example.com", "phone_number": "(123)-456-7890"},
            {"name": "Jane Smith", "email": "jane.smith@example.com", "phone_number": "(098)-765-4321"},
            {"name": "Bob Johnson", "email": "bob.johnson@example.com", "phone_number": "(555)-123-4567"},
            {"name": "Alice Brown", "email": "alice.brown@example.com", "phone_number": "(111)-222-3333"},
            {"name": "Charlie Davis", "email": "charlie.davis@example.com", "phone_number": "(444)-555-6666"},
            {"name": "Eve Wilson", "email": "eve.wilson@example.com", "phone_number": "(777)-888-9999"},
            {"name": "Frank Miller", "email": "frank.miller@example.com", "phone_number": "(333)-444-5555"},
            {"name": "Grace Lee", "email": "grace.lee@example.com", "phone_number": "(222)-333-4444"},
            {"name": "Hank Taylor", "email": "hank.taylor@example.com", "phone_number": "(666)-777-8888"},
            {"name": "Jason Duvall", "email": "jason.duvall@example.com", "phone_number": "(555)-111-2222"},
            {"name": "Lucia Caminos", "email": "lucia.caminos@example.com", "phone_number": "(123)-456-7890"}
        ]

        types = ["TR", "KR", "DR", "CR", "CS"]

        floors = ["Floor 1", "Floor 2", "Floor 3"]

        for _ in range(20):
            customer = customer_infos[random.randint(0, len(customer_infos) - 1)]
            floor = floors[random.randint(0, len(floors) - 1)]
            type = types[random.randint(0, len(types) - 1)]
            check_in_date = date(2026, random.randint(1, 12), random.randint(1, 28))
            check_out_date = date(2027, random.randint(1, 12), random.randint(1, 28))

            Reservation(customer, floor, type, check_in_date, check_out_date)

        messagebox.showinfo("Example Data", "20 example reservations have been added to the system.")