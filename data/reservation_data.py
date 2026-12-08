import pickle
from tkinter import messagebox

from data.hotel_data import HotelData

RESERVATIONS = []

class ReservationData:
    @staticmethod
    def resevations() -> list:
        return RESERVATIONS

    @staticmethod
    def save_reservation_data():
        print("Saving reservation data...")
        with open("data/reservation.pkl", "wb") as file:
            pickle.dump(RESERVATIONS, file)
        print("Reservation data saved successfully.")

    @staticmethod
    def load_reservation_data():
        global RESERVATIONS
        
        try:
            print("Loading reservation data...")
            with open("data/reservation.pkl", "rb") as file:
                RESERVATIONS = pickle.load(file)

            hotel = HotelData.hotel()
            for reservation in RESERVATIONS:
                for room in hotel[reservation.floor][reservation.type]:
                    if room.number == reservation.room.number:
                        reservation.room = room
                        break
                else:
                    raise ValueError(
                        f"Room {reservation.room.number} for reservation "
                        f"{reservation.name!r} was not found in hotel data."
                    )

            print("Reservation data loaded successfully.")
        except (pickle.UnpicklingError, EOFError):
            print("Reservation data could not be loaded. The file may be corrupted.")

            result = messagebox.askyesno("Corrupted File",
                "The reservation data file was unreadable when the program started and may be corrupted. " +
                "Do you want to overwrite the file with new data? This will overwrite the existing file." +
                "If you choose 'No', the program will exit and no data will be overwritten.")
            if not result:
                exit(1)
                
        except FileNotFoundError:
            print("No reservation data found, a new file will be created.")
            RESERVATIONS = []
