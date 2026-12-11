# Data Layer

This layer is responsible for data access and persistence.

## account_data.py

Provides account data access through `AccountData`.

- Stores accounts in memory.
- Loads and saves accounts to/from `account.pkl`.
- Reports corrupt or missing account data files.

## hotel_data.py

Provides hotel and room data access through `HotelData`.

- Creates the initial hotel layout and rooms.
- Loads and saves hotel data in `hotel.pkl`.
- Provides access to the in-memory hotel structure.
- Exports hotel and room availability data as JSON.

## reservation_data.py

Provides reservation data access through `ReservationData`.

- Stores reservations in memory.
- Loads reservations from `reservation.pkl`.
- Saves reservations to `reservation.pkl`.
- Restores loaded reservations to the matching hotel rooms.
