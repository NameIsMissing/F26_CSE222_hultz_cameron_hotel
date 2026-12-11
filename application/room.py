from datetime import date

class Room:
    def __init__(self, type: str, number: int):
        self.type = type
        self.number = number

        self.bookings: set[tuple[date, date]] = set()

    def book_room(self, check_in: date, check_out: date) -> bool:
        if check_in >= check_out:
            raise ValueError("Check-in date must be before check-out date.")

        if not self.is_room_available(check_in, check_out):
            return False
        else:
            self.bookings.add((check_in, check_out))
            return True
        
    def cancel_booking(self, check_in: date, check_out: date) -> bool:
        if check_in >= check_out:
            raise ValueError("Check-in date must be before check-out date.")

        for booking in self.bookings:
            booking_in = booking[0]
            booking_out = booking[1]

            if booking_in == check_in and booking_out == check_out:
                self.bookings.remove(booking)
                return True

        return False

    def is_room_available(self, check_in: date, check_out: date) -> bool:
        if check_in >= check_out:
            return False

        for booking in self.bookings:
            booking_in = booking[0]
            booking_out = booking[1]
                        
            if booking_in < check_out and booking_out > check_in:
                return False
        return True

    def to_json(self) -> dict[str, object]:
        return {
            "type": self.type,
            "number": self.number,
            "bookings": [
                {
                    "check_in": check_in.isoformat(),
                    "check_out": check_out.isoformat(),
                }
                for check_in, check_out in sorted(self.bookings)
            ],
        }