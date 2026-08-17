# ============================================
# Movie Booking Manager Logic Module
# Author: Muhammad Abdullah Farooq
# ============================================

import sys
import os
import json
import csv
from datetime import datetime
from src.models import Movie, Booking, User


class MovieBookingSystem:

    def __init__(self, data_dir="data", receipts_dir="receipts", reports_dir="reports"):
        self.data_dir = data_dir
        self.receipts_dir = receipts_dir
        self.reports_dir = reports_dir

        os.makedirs(self.data_dir, exist_ok=True)
        os.makedirs(self.receipts_dir, exist_ok=True)
        os.makedirs(self.reports_dir, exist_ok=True)

        self.movies_file = os.path.join(self.data_dir, "movies.json")
        self.booking_file = os.path.join(self.data_dir, "booking.json")
        self.booking_history_file = os.path.join(self.data_dir, "booking_history.json")
        self.users_file = os.path.join(self.data_dir, "users.json")

        self.movies = []
        self.booking = []
        self.booking_history = []
        self.users = []
        self.current_user = None

        self.load_movies()
        self.load_booking()
        self.load_booking_history()
        self.load_users()

    def _normalize_movie(self, m): 
        return Movie.from_dict(m) if isinstance(m, dict) else m
    
    def _find_movie(self, movie_id): 
        return next((m for m in self.movies if m.movie_id == movie_id), None)

    def load_movies(self):
        if os.path.exists(self.movies_file):
            try:
                with open(self.movies_file, "r", encoding="utf-8") as file: 
                    data = json.load(file)
                self.movies = [self._normalize_movie(m) for m in data if self._normalize_movie(m) is not None]
            except (json.JSONDecodeError, IOError, OSError):
                self.movies = []
        else:
            self.movies = []

    def save_movies(self):
        with open(self.movies_file, "w", encoding="utf-8") as file: 
            json.dump([m.to_dict() for m in self.movies], file, indent=4)

    def load_booking(self):
        if os.path.exists(self.booking_file):
            try:
                with open(self.booking_file, "r", encoding="utf-8") as file:
                    data = json.load(file)
                self.booking = [Booking.from_dict(b) for b in data if isinstance(b, dict)]
            except (json.JSONDecodeError, IOError, OSError):
                self.booking = []
        else:
            self.booking = []

    def save_booking(self):
        with open(self.booking_file, "w", encoding="utf-8") as file: 
            json.dump([b.to_dict() for b in self.booking], file, indent=4)

    def load_booking_history(self):
        if os.path.exists(self.booking_history_file):
            try:
                with open(self.booking_history_file, "r", encoding="utf-8") as file:
                    self.booking_history = json.load(file)
            except (json.JSONDecodeError, IOError, OSError):
                self.booking_history = []
        else:
            self.booking_history = []
    
    def save_booking_history(self):
        with open(self.booking_history_file, "w", encoding="utf-8") as file: 
            json.dump(self.booking_history, file, indent=4)

    def load_users(self):
        if os.path.exists(self.users_file):
            try:
                with open(self.users_file, "r", encoding="utf-8") as file:
                    data = json.load(file)
                self.users = [User.from_dict(u) for u in data]
            except (json.JSONDecodeError, IOError, OSError):
                self.users = []
        else:
            self.users = []

        if not any(u.username.lower() == "admin" for u in self.users):
            admin_hash = User.hash_password("12345")
            self.users.append(User("admin", admin_hash, "Admin"))
            self.save_users()

    def save_users(self):
        with open(self.users_file, "w", encoding="utf-8") as file:
            json.dump([u.to_dict() for u in self.users], file, indent=4)
    
    @staticmethod
    def format_currency(amount): 
        return f"Rs. {amount:,.2f}"

    def admin_login(self):
        attempts = 3
        while attempts > 0:
            username = input("Enter admin username: ").strip()
            password = input("Enter admin password: ").strip()
            pass_hash = User.hash_password(password)

            user = next((u for u in self.users if u.username.lower() == username.lower() and u.role.lower() == "admin"), None)
            if user and user.password_hash == pass_hash:
                print("Admin login successful!")
                self.current_user = user.username
                return True

            attempts -= 1
            print(f"Invalid credentials! Access denied. Attempts remaining: {attempts}")

        print("Too many failed login attempts. Returning to main menu.")
        return False

    def customer_login(self):
        print("\n=================== CUSTOMER PORTAL ===================")
        username = input("Enter your username/name to proceed: ").strip()
        if not username:
            username = "Guest"
        
        user = next((u for u in self.users if u.username.lower() == username.lower()), None)
        if not user:
            # Register new customer account automatically
            new_user = User(username, User.hash_password("password"), "Customer")
            self.users.append(new_user)
            self.save_users()
            print(f"Welcome, {username}! Customer session created.")
        else:
            print(f"Welcome back, {username}!")

        self.current_user = username
        return True

    def admin_menu(self):
        while True:
            print("\n===================== ADMIN PANEL ======================")
            print("1. View Movies")
            print("2. Add New Movie")
            print("3. Update Movie Details")
            print("4. Remove Movie")
            print("5. View Booking History")
            print("6. View Sales Report")
            print("0. Exit Admin Panel")
            print("=========================================================")

            try:
                choice = int(input("Enter option number: "))
            except ValueError:
                print("Invalid Choice! Please enter a number.")
                continue

            if choice == 1:
                self.view_movies()
            elif choice == 2:
                self.add_new_movie()
            elif choice == 3:
                self.update_movie()
            elif choice == 4:
                self.remove_movie()
            elif choice == 5:
                self.view_booking_history()
            elif choice == 6:
                self.view_sales()
            elif choice == 0:
                print("Exiting Admin panel...")
                self.current_user = None
                return
            else:
                print("Invalid choice! Please try again.")
    
    def customer_menu(self):
        if not self.customer_login():
            return

        while True:
            print(f"\n=================== CUSTOMER MENU ({self.current_user}) ===================")
            print("=============== Select the Option (0-8) ===============")
            print("1. View Movies")
            print("2. Search Movie")
            print("3. Book Movie (Visual Seat Selection)")
            print("4. View My Booking")
            print("5. Update Booking ")
            print("6. Cancel Booking")
            print("7. Calculate Bill")
            print("8. Checkout")
            print("0. Exit to Main Menu")
            print("========================================================")
            
            try: 
                choice = int(input("Enter: "))
            except ValueError:
                print("Invalid Choice!")
                continue

            if choice == 1:
                self.view_movies()
            elif choice == 2: 
                self.search_movie()
            elif choice == 3: 
                self.book_movie()
            elif choice == 4: 
                self.view_my_booking()
            elif choice == 5: 
                self.update_booking()
            elif choice == 6: 
                self.cancel_booking()
            elif choice == 7: 
                self.calculate_bill()
            elif choice == 8: 
                self.checkout()
            elif choice == 0: 
                print("Exiting customer session...")
                self.current_user = None
                return

    def add_new_movie(self):
        try: 
            movie_id = int(input("Enter Movie ID: "))
        except ValueError:
            print("Invalid ID!")
            return
        
        if self._find_movie(movie_id):
            print("ID already exists!")
            return
        
        name = input("Movie Name: ").strip()
        genre = input("Genre: ").strip()
        show_time = input("Show Time (e.g. 06:00 PM): ").strip()
        
        try:
            price = float(input("Ticket Price: "))
            if price <= 0:
                print("Price must be greater than zero!")
                return
        except ValueError: 
            print("Invalid Price!")
            return
        
        self.movies.append(Movie(movie_id, name, genre, show_time, price))
        self.save_movies()
        print("New Movie added Successfully!")

    def remove_movie(self):
        print("\n===================== REMOVE MOVIE =====================")
        try:
            movie_id = int(input("Enter Movie ID to remove: "))
        except ValueError:
            print("Invalid Movie ID!")
            return

        movie = self._find_movie(movie_id)
        if not movie:
            print("Movie not found!")
            return

        self.movies.remove(movie)
        self.save_movies()
        print("Movie Removed Successfully!")

    def view_movies(self):
        if len(self.movies) == 0:
            print("========================================")
            print("          No movies available!          ")
            print("========================================")
            return
        print("="*130)
        print("{:<10} {:<30} {:<12} {:<10} {:>15} {:>30}".format("Movie ID", "Movie Name", "Genre", "Show Time", "Price", "Available Seats Count"))
        print("="*130)
        for m in self.movies:
            print("{:<10} {:<30} {:<12} {:<10} {:>15} {:>25}".format(
                m.movie_id, m.name[:24], m.genre, m.show_time,
                self.format_currency(m.ticket_price), f"{len(m.available_seats)} / {len(m.all_seats)}"
            ))
        print("="*130)

    def update_movie(self):
        try:
            movie_id = int(input("Enter Movie ID to update: "))
        except ValueError:
            print("Invalid ID!")
            return
        
        movie = self._find_movie(movie_id)
        
        if not movie:
            print("Not found!")
            return
        
        name = input(f"New Name [{movie.name}]: ").strip()
        price_str = input(f"New Price [{movie.ticket_price}]: ").strip()
        show_time = input(f"New Show Time [{movie.show_time}]: ").strip()

        if name: 
            movie.name = name
        if price_str:
            try:
                new_price = float(price_str)
                if new_price > 0:
                    movie.ticket_price = new_price
                else:
                    print("Price must be > 0. Keeping current price.")
            except ValueError:
                print("Invalid price format! Keeping current price.")
        if show_time: 
            movie.show_time = show_time 
        
        self.save_movies()
        print("Movie Updated Successfully!")

    def calculate_gst(self, grand_total):
        gst_rate = 0.05
        gst_amount = grand_total * gst_rate
        total_with_gst = grand_total + gst_amount
        return total_with_gst, gst_amount

    def apply_discount(self, grand_total):
        if grand_total >= 10000:
            discount = 0.10
        elif grand_total >= 8000:
            discount = 0.05
        else:
            discount = 0.0

        discounted_total = grand_total * (1 - discount)
        return discounted_total, discount

    def compute_totals(self, booking_list):
        subtotal = sum(b.subtotal() for b in booking_list)
        discounted_total, discount_rate = self.apply_discount(subtotal)
        grand_total, gst_amount = self.calculate_gst(discounted_total)
        return subtotal, discounted_total, discount_rate, grand_total, gst_amount

    def payment_method(self):
        print("\n==================== PAYMENT METHOD ====================")
        print("1. Cash")
        print("2. Card")
        print("3. Mobile Payment")
        print("========================================================")

        payment_choice = input("Enter your choice (1, 2, or 3): ").strip()

        if payment_choice == "1":
            return "Cash"
        if payment_choice == "2":
            return "Card"
        if payment_choice == "3":
            return "Mobile Payment"

        print("Invalid choice! Defaulting to 'Cash'.")
        return "Cash"

    def view_sales(self):
        if not self.booking_history:            
            print("\n==================== SALES REPORT ====================")
            print("No sales data available.")
            print("=======================================================")
            return

        total_revenue = sum(booking_record.get("Grand Total", 0) for booking_record in self.booking_history)
        total_bookings = len(self.booking_history)

        print("\n==================== SALES REPORT ====================")
        print(f"Total Bookings : {total_bookings}")
        print(f"Total Revenue  : {self.format_currency(total_revenue)}")
        print("=======================================================")

        export_choice = input("Do you want to export sales report as CSV? (y/n): ").strip().lower()
        if export_choice == 'y':
            self.export_sales_csv()

    def export_sales_csv(self):
        filename = f"sales_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        filepath = os.path.join(self.reports_dir, filename)
        try:
            with open(filepath, mode="w", newline="", encoding="utf-8") as csv_file:
                writer = csv.writer(csv_file)
                writer.writerow(["Receipt No", "Customer Name", "Phone", "Date", "Time", "Payment Method", "Grand Total"])
                for rec in self.booking_history:
                    writer.writerow([
                        rec.get("Receipt No"),
                        rec.get("Customer Name"),
                        rec.get("Phone", "N/A"),
                        rec.get("Date"),
                        rec.get("Time"),
                        rec.get("Payment Method"),
                        rec.get("Grand Total")
                    ])
            print(f"Sales report successfully exported to '{filepath}'.")
        except Exception as e:
            print(f"Error exporting CSV: {e}")

    def view_booking_history(self):
        if not self.booking_history:
            print("\n==================== BOOKING HISTORY ====================")
            print("No booking history available.")
            print("==========================================================")
            return

        print("\n========================================= BOOKING HISTORY =========================================")
        for idx, rec in enumerate(self.booking_history, start=1):
            phone = rec.get('Phone', '').strip()
            if not phone:
                phone = "N/A"

            print(f"Receipt No    : {rec.get('Receipt No')}")
            print(f"Customer Name : {rec.get('Customer Name')}")
            print(f"Phone         : {phone}")
            print(f"Date & Time   : {rec.get('Date')} {rec.get('Time')}")
            print(f"Payment Method: {rec.get('Payment Method', 'N/A')}")
            print("  " + "-" * 75)
            print(f"  Grand Total : {self.format_currency(rec.get('Grand Total', 0))}")
            print("=" * 83)

    def get_next_receipt_number(self):
        if not os.path.exists(self.receipts_dir):
            os.makedirs(self.receipts_dir, exist_ok=True)

        receipt_files = [name for name in os.listdir(self.receipts_dir) if name.startswith("receipt_") and name.endswith(".txt")]
        receipt_numbers = []
        for filename in receipt_files:
            try:
                receipt_numbers.append(int(filename[len("receipt_"):-4]))
            except ValueError:
                continue
        if receipt_numbers:
            return max(receipt_numbers) + 1
        return 1001
    
    def search_movie(self):
        while True:
            print("Search by:\n1. Movie ID\n2. Movie Name\n3. Genre\n0. Back")
            search_choice = input("Enter your choice: ").strip()
            print()

            if search_choice == "0":
                return

            if search_choice == "1":
                try:
                    search_id = int(input("Enter the Movie ID: ").strip())
                except ValueError:
                    print("Invalid Movie ID!")
                    continue

                found_movie = self._find_movie(search_id) 
                if not found_movie:
                    print("No movies found with that Movie ID.")
                    return
            
                print("=" * 120)
                print("{:<10} {:<25} {:<12} {:<10} {:>15}".format("ID", "Movie Name", "Genre", "Show Time", "Price"))
                print("=" * 120)
                print("{:<10} {:<25} {:<12} {:<10} {:>15}".format(
                    found_movie.movie_id, 
                    found_movie.name,
                    found_movie.genre,
                    found_movie.show_time,
                    self.format_currency(found_movie.ticket_price)
                ))
                print("=" * 120)
                found_movie.display_seat_grid()
                return

            elif search_choice == "2":
                search_name = input("Enter the Movie Name to search: ").strip()
                results = [m for m in self.movies if search_name.lower() in m.name.lower()] 

                if not results: 
                    print("No movies found.")
                    return
                
                for m in results:
                    print(f"{m.movie_id} - {m.name} - {m.genre} - {self.format_currency(m.ticket_price)}")
                return

            elif search_choice == "3":
                search_genre = input("Enter the Genre to search: ").strip()
                results = [m for m in self.movies if search_genre.lower() in m.genre.lower()] 

                if not results: 
                    print("No movies found.")
                    return
                for m in results:
                    print(f"{m.movie_id} - {m.name} - {m.genre} - {self.format_currency(m.ticket_price)}")
                return
            else:
                print("Invalid choice. Please select from 0-3.")
    
    def book_movie(self):
        while True:
            try:
                movie_id = int(input("Enter the Movie ID: ").strip())
                break
            except ValueError:
                print("Invalid Movie ID! Please enter a number.")

        if movie_id <= 0:
            print("Enter a valid Movie ID!")
            return

        movie = self._find_movie(movie_id)   
        if movie is None:
            print("Movie not found!")
            return

        print(f"\nSelected Movie: {movie.name} ({movie.genre}) - Price: {self.format_currency(movie.ticket_price)}")
        
        if not movie.available_seats:
            print("Housefull! No seats are available for this movie.")
            return

        movie.display_seat_grid()

        print("Enter the seat codes you want to book separated by comma (e.g. A1, A2)")
        seat_input = input("Seat codes: ").strip().upper()

        if not seat_input:
            print("No seat selected.")
            return

        selected_seats = []
        for seat in seat_input.replace(",", " ").split():
            seat = seat.strip()
            if seat in movie.available_seats:
                if seat not in selected_seats:
                    selected_seats.append(seat)
            else:
                print(f"Seat {seat} is either invalid or already booked!")

        if not selected_seats:
            print("No valid seats selected.")
            return

        for seat in selected_seats:
            movie.available_seats.remove(seat)

        # Check if customer already has a booking for this movie in their session
        existing_booking = next((b for b in self.booking if b.username.lower() == self.current_user.lower() and b.movie_id == movie_id), None)
        if existing_booking:
            existing_booking.seat_numbers.extend(selected_seats)
        else:
            new_booking = Booking(
                username=self.current_user,
                movie_id=movie_id,
                movie_name=movie.name,
                movie_genre=movie.genre,
                ticket_price=movie.ticket_price,
                seat_numbers=selected_seats
            )
            self.booking.append(new_booking)
        
        print(f"\n{len(selected_seats)} seat(s) booked successfully for {movie.name}!")
        print("Your Assigned Seats:", ", ".join(selected_seats))
        self.save_booking()
        self.save_movies()

    def get_user_bookings(self):
        return [b for b in self.booking if b.username.lower() == self.current_user.lower()]

    def view_my_booking(self):
        user_bookings = self.get_user_bookings()
        if not user_bookings:
            print("=" * 115)
            print("---------------------------------------------------- No Booking! ----------------------------------------------------")
            print("=" * 115)
            return

        print("=" * 130)
        print("{:<15} {:<24} {:<15} {:>18} {:>28}".format("Movie ID", "Movie Name", "Genre", "Ticket Price", "Seats Booked"))
        print("=" * 130)
    
        for item in user_bookings:
            print("{:<15} {:<24} {:<15} {:>15} {:>27}".format(
                item.movie_id,
                item.movie_name,
                item.movie_genre,
                self.format_currency(item.ticket_price),
                ", ".join(item.seat_numbers),
            ))
        print("=" * 130)

    def update_booking(self):
        user_bookings = self.get_user_bookings()
        if not user_bookings:
            print("Booking is Empty! Nothing to update.")
            return

        try:
            movie_id = int(input("Enter the Movie ID to update: ").strip())
        except ValueError:
            print("Invalid Movie ID! Please enter a number.")
            return

        booking_movie = next((item for item in user_bookings if item.movie_id == movie_id), None)
        if booking_movie is None:
            print("Movie not found in your current bookings.")
            return

        movie = self._find_movie(movie_id)
        if movie is None:
            print("Movie not found in movies list.")
            return

        print("Your Booked Seats:", ", ".join(booking_movie.seat_numbers))

        old_seat = input("Enter the seat number you want to change: ").strip().upper()
        if old_seat not in booking_movie.seat_numbers:
            print(f"Seat {old_seat} is not in your booking!")
            return

        movie.display_seat_grid()
        new_seat = input("Enter the new seat number: ").strip().upper()

        if not new_seat:
            print("No seat entered.")
            return

        if new_seat == old_seat:
            print("New seat is same as old seat! No change made.")
            return

        if new_seat not in movie.available_seats:
            print(f"Seat {new_seat} is not available!")
            return

        movie.available_seats.append(old_seat)
        movie.available_seats.remove(new_seat)

        seat_index = booking_movie.seat_numbers.index(old_seat)
        booking_movie.seat_numbers[seat_index] = new_seat

        print(f"Seat updated successfully! {old_seat} -> {new_seat}")
        self.save_movies()
        self.save_booking()

    def cancel_booking(self):
        user_bookings = self.get_user_bookings()
        if not user_bookings:
            print("Booking is Empty! Nothing to remove.")
            return

        try:
            movie_id = int(input("Enter the Movie ID to Cancel Booking: ").strip())
        except ValueError:
            print("Invalid Movie ID! Please enter a number.")
            return

        booking_movie = next((b for b in user_bookings if b.movie_id == movie_id), None)
        if booking_movie is None:
            print("Movie not found in your current bookings.")
            return

        print("Removing:", booking_movie.movie_name, "x", booking_movie.seat_numbers)
        confirm = input("Are you sure you want to remove this booking? (y/n): ").strip().lower()
        if confirm != "y":
            print("Removal cancelled.")
            return

        movie = self._find_movie(movie_id)
        if movie:
            for seat in booking_movie.seat_numbers:
                if seat not in movie.available_seats:
                    movie.available_seats.append(seat)

        self.booking.remove(booking_movie)
        self.save_booking()
        self.save_movies()
        print("Booking removed successfully.")

    def print_booking_summary(self, booking_list):
        subtotal, discounted_total, discount_rate, grand_total, gst_amount = self.compute_totals(booking_list)

        print("=" * 130)
        print("{:<15} {:<24} {:<15} {:>18} {:>12} {:>15}".format("Movie ID", "Movie Name", "Genre", "Ticket Price", "Qty", "Subtotal"))
        print("=" * 130)

        for movie_b in booking_list:
            seat_count = movie_b.seats_booked_count()
            item_subtotal = movie_b.subtotal()
            print("{:<15} {:<24} {:<15} {:>15} {:>12} {:>18}".format(
                movie_b.movie_id,
                movie_b.movie_name,
                movie_b.movie_genre,
                self.format_currency(movie_b.ticket_price),
                seat_count,
                self.format_currency(item_subtotal),
            ))

        print("=" * 130)
        print("{:<15} {:<24} {:<15} {:>18} {:>12} {:>15}".format("", "", "", "", "Subtotal:", self.format_currency(subtotal)))
        
        if discount_rate > 0:
            print("{:<15} {:<24} {:<15} {:>18} {:>12} {:>15}".format("", "", "", "", f"Discount ({int(discount_rate*100)}%):", f"-{self.format_currency(subtotal - discounted_total)}"))
            print("{:<15} {:<24} {:<15} {:>18} {:>12} {:>15}".format("", "", "", "", "After Discount:", self.format_currency(discounted_total)))
            
        print("{:<15} {:<24} {:<15} {:>18} {:>12} {:>15}".format("", "", "", "", "GST (5%):", f"+{self.format_currency(gst_amount)}"))
        print("=" * 130)
        print("{:<15} {:<24} {:<15} {:>18} {:>12} {:>15}".format("", "", "", "", "GRAND TOTAL:", self.format_currency(grand_total)))
        print("=" * 130)
        
        return grand_total

    def calculate_bill(self):
        user_bookings = self.get_user_bookings()
        if not user_bookings:
            print("=" * 115)
            print("---------------------------------------------------- No Booking! ----------------------------------------------------")
            print("=" * 115)
            return 0

        print("\n=============================================== BILL DETAILS ===============================================")
        return self.print_booking_summary(user_bookings)

    def exit_system(self):
        print("===================================================")
        print("Thank you for Booking Movies with Us!")
        print("Good Bye! Have a nice day!")
        print("Exiting the Movie Ticket Booking System...")
        print("===================================================")
        input("Press Enter to close window!")
        sys.exit()

    def _generate_receipt_lines(self, receipt_no, name, phone, booking_list, subtotal, discounted_total, discount_rate, gst_amount, grand_total, payment):
        lines = []
        lines.append("=" * 85)
        lines.append("{:^85}".format("MOVIE BOOKING - RECEIPT"))
        lines.append("=" * 85)
        lines.append(f"Receipt No        : {receipt_no}")
        lines.append(f"Customer Name     : {name}")
        lines.append(f"Phone             : {phone if phone else 'Not Available'}")
        lines.append(f"Date & Time       : {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}")
        lines.append(f"Payment Method    : {payment}")
        lines.append("-" * 85)
        lines.append("{:<8} {:<22} {:^15} {:>15} {:>18}".format("ID", "Movie Name", "Total Seats", "Price", "Subtotal"))
        lines.append("-" * 85)
    
        all_seat_codes = []
        for item in booking_list:
            sub = item.subtotal()
            lines.append("{:<8} {:<22} {:^15} {:>15} {:>18}".format(
                item.movie_id, 
                item.movie_name[:20], 
                item.seats_booked_count(),
                self.format_currency(item.ticket_price), 
                self.format_currency(sub)
            ))
            all_seat_codes.extend(item.seat_numbers)
    
        lines.append("-" * 85)
        lines.append(f"Seats Code: {', '.join(all_seat_codes)}")
        lines.append("-" * 85)
        
        lines.append("{:>68} {:>15}".format("Subtotal:", self.format_currency(subtotal)))
        if discount_rate > 0:
            lines.append("{:>68} -{:>14}".format(f"Discount ({int(discount_rate*100)}%):", self.format_currency(subtotal - discounted_total)))
        lines.append("{:>68} {:>15}".format("After Discount:", self.format_currency(discounted_total)))
        lines.append("{:>68} +{:>14}".format("GST (5%):", self.format_currency(gst_amount)))
        lines.append("=" * 85)
        lines.append("{:>68} {:>15}".format("PAYMENT METHOD:", payment))
        lines.append("{:>68} {:>15}".format("GRAND TOTAL:", self.format_currency(grand_total)))
        lines.append("=" * 85)
        return "\n".join(lines)        

    def _save_receipt_to_file(self, receipt_no, bill_text):
        if not os.path.exists(self.receipts_dir): 
            os.makedirs(self.receipts_dir, exist_ok=True)
        receipt_file = os.path.join(self.receipts_dir, f"receipt_{receipt_no}.txt")
        with open(receipt_file, "w", encoding="utf-8") as file: 
            file.write(bill_text)
        return receipt_file

    def _save_to_history(self, receipt_no, name, phone, booking_list, grand_total, payment):
        self.booking_history.append({
            "Receipt No": receipt_no, 
            "Customer Name": name, 
            "Phone": phone,
            "Date": datetime.now().strftime("%Y-%m-%d"), 
            "Time": datetime.now().strftime("%H:%M:%S"),
            "Payment Method": payment,
            "Grand Total": grand_total
        })
        self.save_booking_history()

    def checkout(self):
        user_bookings = self.get_user_bookings()
        if not user_bookings:
            print("=" * 50)
            print("No Booking!")
            print("=" * 50)
            return

        subtotal, discounted_total, discount_rate, grand_total, gst_amount = self.compute_totals(user_bookings)
    
        name = self.current_user if self.current_user else (input("Enter customer name (leave blank for 'Guest'): ").strip() or "Guest")
        phone = input("Enter customer phone (optional): ").strip()
        payment = self.payment_method()

        print("\nBooking Summary:")
        self.print_booking_summary(user_bookings)

        confirm = input(f"Proceed to checkout for {name}? (y/n): ").lower()
        if confirm != 'y': 
            print("Checkout cancelled.")
            return

        receipt_no = self.get_next_receipt_number()
        bill_text = self._generate_receipt_lines(
            receipt_no, name, phone, user_bookings, 
            subtotal, discounted_total, discount_rate, 
            gst_amount, grand_total, payment
        )
    
        receipt_file = self._save_receipt_to_file(receipt_no, bill_text)
        self._save_to_history(receipt_no, name, phone, user_bookings, grand_total, payment)

        # Remove only current user's bookings from global booking list
        self.booking = [b for b in self.booking if b.username.lower() != self.current_user.lower()]
        self.save_booking()
    
        print("\n" + bill_text)
        print(f"\nReceipt saved to {receipt_file}")
        print("Thank you for booking movies with us!")