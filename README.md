# Rest-a-While Hotel Reservation System

A Python hotel management application built with Tkinter. It supports account login, room availability checks, reservations, booking management, hotel status display, and an optional chatbot interface.

## Project Structure

```text
HotelReservationSystem/
├── main.py
├── application/
│   ├── account.py
│   ├── reservation.py
│   └── room.py
├── data/
│   ├── account_data.py
│   ├── hotel_data.py
│   └── reservation_data.py
└── gui/
    ├── account_gui.py
    ├── booking_info.py
    ├── chatbot.py
    ├── hotel_status.py
    ├── login_gui.py
    ├── main_window.py
    ├── management_window.py
    ├── new_booking_gui.py
    ├── view_bookings.py
    └── window_utilities.py
```

## Project Layers

- `application/` contains core account, reservation, and room objects.
- `data/` handles loading and saving persistent account, hotel, and reservation data.
- `gui/` contains the Tkinter windows and user interactions.

## Requirements

Install the dependencies with:

```bash
pip install -r requirements.txt
```

## Running the Application

From the project root, run:

```bash
python main.py
```

The chatbot requires a valid API key in `data/api_key.txt`. If the file is missing, starting the application will create a placeholder file.
