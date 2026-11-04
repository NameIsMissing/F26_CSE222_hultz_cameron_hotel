import datetime

# Reservation Info Needed:
# - Customer Information
#   - Name
#   - Email
#   - Phone Number
# - Room Type
# - Check-In Date
# - Check-Out Date

class Reservation:
    def __init__(self, customer_info: dict, room_type, check_in_date, check_out_date):
        self.name = customer_info.get("name")
        self.email = customer_info.get("email")
        self.phone_number = customer_info.get("phone_number")
        self.room_type = room_type
        self.check_in_date = check_in_date
        self.check_out_date = check_out_date