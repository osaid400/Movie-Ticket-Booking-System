# ============================================
# User Interface Module (Menus)
# Author: Muhammad Abdullah Farooq
# ============================================

from src.manager import MovieBookingSystem


class UserInterface:

    def __init__(self):
        self.system = MovieBookingSystem()

    def run(self):
        print("============ Welcome to Movie Ticket Booking System =============")

        while True:
            print("\n============================= Main Menu ==============================")
            print("1. Booking as Customer")
            print("2. Login as Admin")
            print("0. Exit")
            print("======================================================================")

            choice = input("Enter your choice (1, 2, or 0): ").strip()

            if choice == "1": 
                self.system.customer_menu()
            elif choice == "2":
                if self.system.admin_login(): 
                    self.system.admin_menu()        
            elif choice == "0":
                self.system.exit_system()
            else:
                print("Invalid choice! Please try again.")