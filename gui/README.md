# Interface Layer (GUI)

This layer contains the user interface and interaction logic.

## main_window.py

Creates the application's main window and primary actions for login, account creation, credits, example data, and exit.

## account_gui.py

Provides the account creation window and password validation feedback.

## login_gui.py

Provides the username and password login window.

## management_window.py

Creates the main hotel management interface after login.

- Displays hotel room availability.
- Selects floors, room types, and stay dates.
- Opens booking, hotel status, chatbot, and account actions.
- Signs the user out.

## new_booking_gui.py

Collects guest information and creates a new reservation.

## view_bookings.py

Displays existing reservations in a sortable list.

- Opens reservation details.
- Cancels selected bookings.

## booking_info.py

Displays reservation, guest, room, stay, and payment information. It also allows a booking to be cancelled.

## hotel_status.py

Shows room availability by floor and room type for selected dates.

## chatbot.py

Opens a chatbot window giving the user the ability to talk to an AI agent for help with room statuses.

## credits.py

Displays project credits.

## window_utilities.py

Contains shared Tkinter window setup, layout, padding, and visual configuration helpers.
