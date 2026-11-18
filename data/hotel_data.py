import pickle

from application.room import Room

HOTEL: dict = {}

class HotelData:
    @staticmethod
    def save_hotel_data():
        with open("data/hotel.pkl", "wb") as file:
            pickle.dump(HOTEL, file)

    @staticmethod
    def load_hotel_data():
        global HOTEL
        try:
            with open("data/hotel.pkl", "rb") as file:
                HOTEL = pickle.load(file)
        except FileNotFoundError:
            print("Hotel data could not be loaded.")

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

    @staticmethod
    def hotel() -> dict:
        return HOTEL