### Entry point for application, run this python file to start program.

from data.account_data import AccountData
from gui.main_window import MainWindow

def main():
    # Initialize data and open main win
    AccountData.read_accounts()
    MainWindow()


if __name__ == "__main__":
    main()
