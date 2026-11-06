from datetime import date, timedelta

class Room:
    def __init__(self, type: str, number: int):
        self.type = type
        self.number = number

        self.booked_dates = set()

    def book_room(self, check_in: date, check_out: date) -> bool:
        current_date = check_in

        while current_date < check_out:
            if current_date in self.booked_dates:
                return False
            current_date += timedelta(days=1)

        current_date = check_in

        while current_date < check_out:
            self.booked_dates.add(current_date)
            current_date += timedelta(days=1)

        return True

    def cancel_booking(self, check_in: date, check_out: date) -> bool:
        current_date = check_in

        while current_date < check_out:
            if current_date not in self.booked_dates:
                return False
            current_date += timedelta(days=1)

        current_date = check_in

        while current_date < check_out:
            self.booked_dates.remove(current_date)
            current_date += timedelta(days=1)

        return True

    def is_available(self, check_in: date, check_out: date) -> bool:
        current_date = check_in

        while current_date < check_out:
            if current_date in self.booked_dates:
                return False
            current_date += timedelta(days=1)

        return True