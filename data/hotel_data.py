import json
import pickle

from tkinter import messagebox

from application.room import Room

HOTEL: dict[str, dict[str, list[Room]]] = {
    "Floor 1": {
        "KR": [Room("King Room", 101), Room("King Room", 102), Room("King Room", 103), Room("King Room", 104)],
        "TR": [Room("Twin Room", 105), Room("Twin Room", 106)],
        "DR": [Room("Deluxe King Room", 107), Room("Deluxe King Room", 108), Room("Deluxe King Room", 109), Room("Deluxe King Room", 110)],
        "CR": [Room("Corner King Room", 111), Room("Corner King Room", 112), Room("Corner King Room", 113), Room("Corner King Room", 114)],
        "CS": [Room("Corner Suite", 115), Room("Corner Suite", 116)]
    },
    "Floor 2": {
        "KR": [Room("King Room", 201), Room("King Room", 202), Room("King Room", 203), Room("King Room", 204)],
        "TR": [Room("Twin Room", 205), Room("Twin Room", 206)],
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

corrupted_file = False

class HotelData:
    @staticmethod
    def save_hotel_data():
        # No need to check for data loss here as the user was already asked if they wanted to overwrite any existing file.
        print("Saving hotel data...")
        with open("data/hotel.pkl", "wb") as file:
            pickle.dump(HOTEL, file)
        print("Hotel data saved successfully.")

    @staticmethod
    def load_hotel_data():
        global HOTEL
        try:
            print("Loading hotel data...")
            with open("data/hotel.pkl", "rb") as file:
                HOTEL = pickle.load(file)
            print("Hotel data loaded successfully.")
        except (pickle.UnpicklingError, EOFError):
            global corrupted_file
            corrupted_file = True
            print("Hotel data could not be loaded. The file may be corrupted.")

            result = messagebox.askyesno("Corrupted File",
                "The hotel data file was unreadable when the program started and may be corrupted. " +
                "Do you want to overwrite the file with new data? This will overwrite the existing file." +
                "If you choose 'No', the program will exit and no data will be overwritten.")

            if not result:
                exit(1)

        except FileNotFoundError:
            print("No hotel data file found, a new file will be created.")

    @staticmethod
    def hotel() -> dict[str, dict[str, list[Room]]]:
        return HOTEL

    @staticmethod
    def to_json() -> str:
        hotel_json = {
            floor: {
                room_type: [room.to_json() for room in rooms]
                for room_type, rooms in room_types.items()
            }
            for floor, room_types in HOTEL.items()
        }
        return json.dumps(hotel_json)
