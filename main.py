### Entry point for application, run this python file to start program.

from gui.main_window import MainWindow

from data.account_data import AccountData
from data.hotel_data import HotelData
from data.reservation_data import ReservationData

def main():
    # Initialize data and open main win
    AccountData.read_accounts()
    HotelData.load_hotel_data()
    ReservationData.load_reservation_data()
    MainWindow()

if __name__ == "__main__":
    main()
