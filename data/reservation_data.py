import pickle

RESERVATIONS = []

class ReservationData:
    @staticmethod
    def resevations() -> list:
        return RESERVATIONS

    @staticmethod
    def save_reservation_data():
        with open("data/reservation.pkl", "wb") as file:
            pickle.dump(RESERVATIONS, file)

    @staticmethod
    def load_reservation_data():
        global RESERVATIONS
        
        try:
            with open("data/reservation.pkl", "rb") as file:
                RESERVATIONS = pickle.load(file)
        except FileNotFoundError:
            print("Reservation data could not be loaded.")
            RESERVATIONS = []