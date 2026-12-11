# Application Layer

This folder contains the application's core data objects and object logic.

## account.py

Defines the `Account` class used for account storage and authentication.

- Stores usernames and hashed passwords.
- Tracks the currently signed-in account.
- Authenticates credentials and checks username availability.
- Validates password requirements.

## reservation.py

Defines the `Reservation` class for creating hotel reservations.

- Stores customer details and reservation dates.
- Finds an available room for a floor and room type.
- Checks whether a room category has availability.
- Can generate example reservation data.

## room.py

Defines the `Room` class used to represent an individual hotel room.

- Stores the room type and room number.
- Tracks check-in and check-out bookings.
- Books and cancels reservations.
- Checks whether a room is available for a date range.
