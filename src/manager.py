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
                if data:
                    self.movies = [self._normalize_movie(m) for m in data if self._normalize_movie(m) is not None]
                    return
            except (json.JSONDecodeError, IOError, OSError):
                pass
        
        self.movies = [
            Movie(101, "Inception", "Sci-Fi", ["03:00 PM", "06:00 PM", "09:00 PM"], 850.0),
            Movie(102, "The Dark Knight", "Action", ["04:00 PM", "08:00 PM"], 900.0),
            Movie(103, "Interstellar", "Sci-Fi", ["02:30 PM", "07:00 PM"], 950.0),
            Movie(104, "Avengers: Endgame", "Action", ["05:00 PM", "09:00 PM"], 1000.0),
            Movie(105, "Titanic", "Romance", ["01:00 PM", "06:00 PM"], 700.0),
            Movie(106, "Avatar: The Way of Water", "Sci-Fi", ["03:30 PM", "07:30 PM"], 1100.0),
            Movie(107, "The Conjuring", "Horror", ["08:30 PM", "11:00 PM"], 650.0),
            Movie(108, "Spider-Man: Across the Spider-Verse", "Animation", ["02:00 PM", "05:00 PM"], 800.0),
            Movie(109, "Oppenheimer", "Drama", ["04:30 PM", "08:00 PM"], 950.0),
            Movie(110, "John Wick: Chapter 4", "Action", ["06:30 PM", "10:00 PM"], 900.0)
        ]
        self.save_movies()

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
            print("1. View Movies & Showtimes")
            print("2. Add New Movie & Showtimes")
            print("3. Manage Showtimes (Add/Remove Slots)")
            print("4. Update Movie Details")
            print("5. Remove Movie")
            print("6. View Booking History")
            print("7. Sales Report & Advanced Analytics")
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
                self.manage_showtimes()
            elif choice == 4:
                self.update_movie()
            elif choice == 5:
                self.remove_movie()
            elif choice == 6:
                self.view_booking_history()
            elif choice == 7:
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
            print("=============== Select the Option (0-9) ===============")
            print("1. View Movies & Showtimes")
            print("2. Search Movie")
            print("3. Book Movie (Multi-Showtime & Seat Selection)")
            print("4. View My Booking")
            print("5. Update Booking")
            print("6. Cancel Booking")
            print("7. Rate & Review Movie")
            print("8. Calculate Bill & Checkout")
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
                self.rate_movie()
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
        
        showtimes_input = input("Enter Showtimes separated by comma (e.g. 03:00 PM, 07:00 PM): ").strip()
        showtimes = [st.strip() for st in showtimes_input.split(",") if st.strip()]
        if not showtimes:
            showtimes = ["06:00 PM"]

        try:
            price = float(input("Ticket Price: "))
            if price <= 0:
                print("Price must be greater than zero!")
                return
        except ValueError: 
            print("Invalid Price!")
            return
        
        self.movies.append(Movie(movie_id, name, genre, showtimes, price))
        self.save_movies()
        print("New Movie & Showtimes added Successfully!")

    def manage_showtimes(self):
        print("\n=================== MANAGE SHOWTIMES ===================")
        try:
            movie_id = int(input("Enter Movie ID: "))
        except ValueError:
            print("Invalid ID!")
            return

        movie = self._find_movie(movie_id)
        if not movie:
            print("Movie not found!")
            return

        print(f"Current Showtimes for {movie.name}: {list(movie.showtimes.keys())}")
        print("1. Add Showtime Slot")
        print("2. Remove Showtime Slot")
        sub_choice = input("Select option (1/2): ").strip()

        if sub_choice == "1":
            new_slot = input("Enter new showtime slot (e.g. 10:00 PM): ").strip()
            if new_slot in movie.showtimes:
                print("Showtime already exists!")
                return
            movie.showtimes[new_slot] = movie._generate_seats()
            self.save_movies()
            print(f"Showtime '{new_slot}' added successfully!")
        elif sub_choice == "2":
            rem_slot = input("Enter showtime slot to remove: ").strip()
            if rem_slot not in movie.showtimes:
                print("Showtime slot not found!")
                return
            if len(movie.showtimes) <= 1:
                print("Cannot remove! Movie must have at least one active showtime.")
                return
            del movie.showtimes[rem_slot]
            self.save_movies()
            print(f"Showtime '{rem_slot}' removed successfully!")
        else:
            print("Invalid choice!")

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
        print("="*135)
        print("{:<8} {:<28} {:<15} {:<30} {:>12} {:>15}".format("ID", "Movie Name", "Genre", "Showtimes", "Price", "Avg Rating"))
        print("="*135)
        for m in self.movies:
            st_str = ", ".join(m.showtimes.keys())
            reviews = m.reviews
            avg_rating = f"{sum(r['rating'] for r in reviews)/len(reviews):.1f} ★" if reviews else "No Ratings"
            print("{:<8} {:<28} {:<15} {:<30} {:>12} {:>15}".format(
                m.movie_id, m.name[:26], m.genre, st_str[:28],
                self.format_currency(m.ticket_price), avg_rating
            ))
        print("="*135)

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
        
        self.save_movies()
        print("Movie Updated Successfully!")

    def calculate_gst(self, grand_total):
        gst_rate = 0.05
        gst_amount = grand_total * gst_rate
        total_with_gst = grand_total + gst_amount
        return total_with_gst, gst_amount

    def apply_coupon_and_discounts(self, subtotal, coupon_code=""):
        discount_amount = 0.0
        applied_coupon = None
        coupon_code = coupon_code.upper().strip()

        if coupon_code == "WELCOME10":
            if subtotal >= 5000:
                discount_amount = subtotal * 0.10
                applied_coupon = "WELCOME10 (10% OFF)"
            else:
                print("\n[Notice] 'WELCOME10' requires minimum shopping/subtotal of Rs. 5,000. Coupon not applied.")
        elif coupon_code == "FLAT500":
            if subtotal >= 5000:
                discount_amount = 500.0
                applied_coupon = "FLAT500 (Rs. 500 OFF)"
            else:
                print("\n[Notice] 'FLAT500' requires minimum shopping/subtotal of Rs. 5,000. Coupon not applied.")
        elif coupon_code != "":
            print("\n[Notice] Invalid Coupon Code entered.")

        discounted_total = subtotal - discount_amount
        return discounted_total, discount_amount, applied_coupon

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
            print("\n" + "=" * 65)
            print("{:^65}".format("SALES REPORT & ANALYTICS"))
            print("=" * 65)
            print("No sales data available.")
            print("=" * 65)
            return

        total_revenue = sum(booking_record.get("Grand Total", 0) for booking_record in self.booking_history)
        total_bookings = len(self.booking_history)

        movie_revenue = {}
        genre_revenue = {}
        for rec in self.booking_history:
            m_name = rec.get("Movie Name", "Unknown")
            m_genre = rec.get("Genre", "General")
            g_total = rec.get("Grand Total", 0)
            movie_revenue[m_name] = movie_revenue.get(m_name, 0) + g_total
            genre_revenue[m_genre] = genre_revenue.get(m_genre, 0) + g_total

        print("\n" + "=" * 110)
        print("{:^110}".format("SALES REPORT & REVENUE ANALYTICS"))
        print("=" * 110)
        print(f"Total Transactions : {total_bookings}")
        print(f"Total Gross Revenue: {self.format_currency(total_revenue)}")
        print("-" * 110)
        
        print("\n---------------- GENRE-WISE REVENUE BREAKDOWN ----------------")
        for genre, rev in genre_revenue.items():
            print(f"  • {genre:<15}: {self.format_currency(rev)}")

        print("\n------------------ TOP MOVIES BY REVENUE ----------------------")
        for mov, rev in sorted(movie_revenue.items(), key=lambda x: x[1], reverse=True):
            print(f"  • {mov:<25}: {self.format_currency(rev)}")

        print("-" * 110)
        print("{:<10} {:<22} {:<15} {:<12} {:<12} {:>15}".format("Receipt", "Customer Name", "Date", "Payment", "Coupon", "Grand Total"))
        print("=" * 110)

        for rec in self.booking_history:
            print("{:<10} {:<22} {:<15} {:<12} {:<12} {:>15}".format(
                str(rec.get("Receipt No")),
                str(rec.get("Customer Name"))[:20],
                str(rec.get("Date")),
                str(rec.get("Payment Method", "N/A")),
                str(rec.get("Coupon", "None"))[:10],
                self.format_currency(rec.get("Grand Total", 0))
            ))
        print("=" * 110)

        export_choice = input("\nDo you want to export this detailed sales report as CSV? (y/n): ").strip().lower()
        if export_choice == 'y':
            self.export_sales_csv()

    def export_sales_csv(self):
        filename = f"sales_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        filepath = os.path.join(self.reports_dir, filename)
        try:
            with open(filepath, mode="w", newline="", encoding="utf-8") as csv_file:
                writer = csv.writer(csv_file)
                writer.writerow(["Receipt Number", "Customer Name", "Phone Number", "Movie Name", "Genre", "Showtime", "Booking Date", "Payment Method", "Coupon Applied", "Grand Total (PKR)"])
                for rec in self.booking_history:
                    writer.writerow([
                        rec.get("Receipt No"),
                        rec.get("Customer Name"),
                        rec.get("Phone", "N/A"),
                        rec.get("Movie Name", "N/A"),
                        rec.get("Genre", "N/A"),
                        rec.get("Showtime", "N/A"),
                        rec.get("Date"),
                        rec.get("Payment Method", "N/A"),
                        rec.get("Coupon", "None"),
                        rec.get("Grand Total")
                    ])
            print(f"\n[Success] Detailed sales report exported to '{filepath}' inside reports/ folder.")
        except Exception as e:
            print(f"\n[Error] Error exporting CSV report: {e}")

    def view_booking_history(self):
        if not self.booking_history:
            print("\n==================== BOOKING HISTORY ====================")
            print("No booking history available.")
            print("==========================================================")
            return

        print("\n========================================= BOOKING HISTORY =========================================")
        for idx, rec in enumerate(self.booking_history, start=1):
            print(f"Receipt No    : {rec.get('Receipt No')}")
            print(f"Customer Name : {rec.get('Customer Name')}")
            print(f"Movie         : {rec.get('Movie Name')} ({rec.get('Showtime')})")
            print(f"Date & Time   : {rec.get('Date')} {rec.get('Time')}")
            print(f"Coupon Used   : {rec.get('Coupon', 'None')}")
            print(f"Grand Total   : {self.format_currency(rec.get('Grand Total', 0))}")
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
                print("{:<8} {:<25} {:<15} {:<25} {:>15}".format("ID", "Movie Name", "Genre", "Showtimes", "Price"))
                print("=" * 120)
                print("{:<8} {:<25} {:<15} {:<25} {:>15}".format(
                    found_movie.movie_id, found_movie.name, found_movie.genre,
                    ", ".join(found_movie.showtimes.keys()), self.format_currency(found_movie.ticket_price)
                ))
                print("=" * 120)
                return

            elif search_choice == "2":
                search_name = input("Enter Movie Name: ").strip()
                results = [m for m in self.movies if search_name.lower() in m.name.lower()] 
                if not results: 
                    print("No movies found.")
                    return
                for m in results:
                    print(f"{m.movie_id} - {m.name} ({m.genre}) - {self.format_currency(m.ticket_price)}")
                return

            elif search_choice == "3":
                search_genre = input("Enter Genre: ").strip()
                results = [m for m in self.movies if search_genre.lower() in m.genre.lower()] 
                if not results: 
                    print("No movies found.")
                    return
                for m in results:
                    print(f"{m.movie_id} - {m.name} ({m.genre}) - {self.format_currency(m.ticket_price)}")
                return
            else:
                print("Invalid choice.")
    
    def book_movie(self):
        try:
            movie_id = int(input("Enter Movie ID: ").strip())
        except ValueError:
            print("Invalid Movie ID!")
            return

        movie = self._find_movie(movie_id)   
        if movie is None:
            print("Movie not found!")
            return

        print(f"\nSelected Movie: {movie.name} ({movie.genre}) - Price: {self.format_currency(movie.ticket_price)}")
        print("Available Showtimes:", list(movie.showtimes.keys()))
        showtime = input("Enter showtime slot from above: ").strip()

        if showtime not in movie.showtimes:
            print("Invalid showtime slot selected!")
            return

        if not movie.showtimes[showtime]:
            print("Housefull! No seats available for this showtime.")
            return

        movie.display_seat_grid(showtime)

        print("Enter seat codes separated by comma (e.g. A1, A2)")
        seat_input = input("Seat codes: ").strip().upper()
        if not seat_input:
            print("No seat selected.")
            return

        selected_seats = []
        for seat in seat_input.replace(",", " ").split():
            seat = seat.strip()
            if seat in movie.showtimes[showtime]:
                if seat not in selected_seats:
                    selected_seats.append(seat)
            else:
                print(f"Seat {seat} is either invalid or already booked!")

        if not selected_seats:
            print("No valid seats selected.")
            return

        # Snacks / Concessions Add-on
        snacks_list = []
        add_snacks = input("Would you like to add snacks/concessions? (y/n): ").strip().lower()
        if add_snacks == 'y':
            snacks_menu = {
                "1": {"name": "Small Popcorn", "price": 300.0},
                "2": {"name": "Large Popcorn", "price": 500.0},
                "3": {"name": "Cold Drink", "price": 200.0},
                "4": {"name": "Nachos & Cheese", "price": 450.0},
                "5": {"name": "Combo Meal (Large Popcorn + 2 Drinks + Nachos)", "price": 1200.0}
            }
            while True:
                print("\n--- SNACKS & CONCESSIONS MENU ---")
                for k, v in snacks_menu.items():
                    print(f"{k}. {v['name']} - {self.format_currency(v['price'])}")
                print("0. Done Selecting Snacks")
                
                s_choice = input("Select snack option (0-5): ").strip()
                if s_choice == "0":
                    break
                if s_choice in snacks_menu:
                    try:
                        qty = int(input(f"Enter quantity for {snacks_menu[s_choice]['name']}: "))
                        if qty > 0:
                            snacks_list.append({
                                "name": snacks_menu[s_choice]["name"],
                                "price": snacks_menu[s_choice]["price"],
                                "qty": qty
                            })
                            print("Added to cart!")
                    except ValueError:
                        print("Invalid quantity!")
                else:
                    print("Invalid option!")

        for seat in selected_seats:
            movie.showtimes[showtime].remove(seat)

        existing_booking = next((b for b in self.booking if b.username.lower() == self.current_user.lower() and b.movie_id == movie_id and b.showtime == showtime), None)
        if existing_booking:
            existing_booking.seat_numbers.extend(selected_seats)
            existing_booking.snacks.extend(snacks_list)
        else:
            new_booking = Booking(
                username=self.current_user,
                movie_id=movie_id,
                movie_name=movie.name,
                movie_genre=movie.genre,
                showtime=showtime,
                ticket_price=movie.ticket_price,
                seat_numbers=selected_seats,
                snacks=snacks_list
            )
            self.booking.append(new_booking)
        
        print(f"\n[Success] {len(selected_seats)} seat(s) & snacks booked successfully for {movie.name} ({showtime})!")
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
        print("{:<10} {:<25} {:<15} {:<15} {:>15} {:>25}".format("Movie ID", "Movie Name", "Genre", "Showtime", "Ticket Price", "Seats Booked"))
        print("=" * 130)
        for item in user_bookings:
            print("{:<10} {:<25} {:<15} {:<15} {:>15} {:>25}".format(
                item.movie_id, item.movie_name, item.movie_genre, item.showtime,
                self.format_currency(item.ticket_price), ", ".join(item.seat_numbers)
            ))
        print("=" * 130)

    def update_booking(self):
        user_bookings = self.get_user_bookings()
        if not user_bookings:
            print("Booking is Empty! Nothing to update.")
            return

        try:
            movie_id = int(input("Enter Movie ID to update: ").strip())
        except ValueError:
            print("Invalid Movie ID!")
            return

        booking_movie = next((item for item in user_bookings if item.movie_id == movie_id), None)
        if booking_movie is None:
            print("Movie not found in your current bookings.")
            return

        movie = self._find_movie(movie_id)
        showtime = booking_movie.showtime
        print("Your Booked Seats:", ", ".join(booking_movie.seat_numbers))

        old_seat = input("Enter seat number to change: ").strip().upper()
        if old_seat not in booking_movie.seat_numbers:
            print(f"Seat {old_seat} is not in your booking!")
            return

        movie.display_seat_grid(showtime)
        new_seat = input("Enter new seat number: ").strip().upper()

        if not new_seat or new_seat == old_seat or new_seat not in movie.showtimes[showtime]:
            print("Invalid or unavailable seat!")
            return

        movie.showtimes[showtime].append(old_seat)
        movie.showtimes[showtime].remove(new_seat)

        seat_index = booking_movie.seat_numbers.index(old_seat)
        booking_movie.seat_numbers[seat_index] = new_seat

        print(f"Seat updated successfully! {old_seat} -> {new_seat}")
        self.save_movies()
        self.save_booking()

    def cancel_booking(self):
        user_bookings = self.get_user_bookings()
        if not user_bookings:
            print("Booking is Empty!")
            return

        try:
            movie_id = int(input("Enter Movie ID to cancel booking: ").strip())
        except ValueError:
            print("Invalid Movie ID!")
            return

        booking_movie = next((b for b in user_bookings if b.movie_id == movie_id), None)
        if booking_movie is None:
            print("Movie not found in your bookings.")
            return

        confirm = input(f"Are you sure you want to cancel booking for {booking_movie.movie_name}? (y/n): ").strip().lower()
        if confirm != "y":
            return

        movie = self._find_movie(movie_id)
        if movie:
            st = booking_movie.showtime
            for seat in booking_movie.seat_numbers:
                if seat not in movie.showtimes[st]:
                    movie.showtimes[st].append(seat)

        self.booking.remove(booking_movie)
        self.save_booking()
        self.save_movies()
        print("Booking cancelled successfully.")

    def rate_movie(self):
        try:
            movie_id = int(input("Enter Movie ID to review: ").strip())
        except ValueError:
            print("Invalid Movie ID!")
            return

        movie = self._find_movie(movie_id)
        if not movie:
            print("Movie not found!")
            return

        try:
            rating = int(input("Rate from 1 to 5 stars: ").strip())
            if rating < 1 or rating > 5:
                print("Rating must be between 1 and 5!")
                return
        except ValueError:
            print("Invalid rating!")
            return

        comment = input("Write a short review comment: ").strip()
        movie.reviews.append({
            "username": self.current_user,
            "rating": rating,
            "comment": comment
        })
        self.save_movies()
        print("Thank you! Your review has been submitted successfully.")

    def print_booking_summary(self, booking_list, coupon_code=""):
        subtotal = sum(b.subtotal() for b in booking_list)
        discounted_total, discount_amount, applied_coupon = self.apply_coupon_and_discounts(subtotal, coupon_code)
        grand_total, gst_amount = self.calculate_gst(discounted_total)

        print("=" * 130)
        print("{:<10} {:<24} {:<15} {:<15} {:>10} {:>15}".format("Movie ID", "Movie Name", "Showtime", "Ticket Price", "Seats", "Subtotal"))
        print("=" * 130)

        for movie_b in booking_list:
            print("{:<10} {:<24} {:<15} {:<15} {:>10} {:>15}".format(
                movie_b.movie_id, movie_b.movie_name[:22], movie_b.showtime,
                self.format_currency(movie_b.ticket_price), movie_b.seats_booked_count(),
                self.format_currency(movie_b.tickets_subtotal())
            ))
            if movie_b.snacks:
                print("  ↳ Snacks Added:")
                for s in movie_b.snacks:
                    print(f"     • {s['name']} x {s['qty']} = {self.format_currency(s['price'] * s['qty'])}")

        print("=" * 130)
        print("{:<10} {:<24} {:<15} {:<15} {:>10} {:>15}".format("", "", "", "", "Subtotal:", self.format_currency(subtotal)))
        
        if applied_coupon:
            print("{:<10} {:<24} {:<15} {:<15} {:>10} {:>15}".format("", "", "", "", f"Coupon ({applied_coupon}):", f"-{self.format_currency(discount_amount)}"))
            print("{:<10} {:<24} {:<15} {:<15} {:>10} {:>15}".format("", "", "", "", "After Discount:", self.format_currency(discounted_total)))
            
        print("{:<10} {:<24} {:<15} {:<15} {:>10} {:>15}".format("", "", "", "", "GST (5%):", f"+{self.format_currency(gst_amount)}"))
        print("=" * 130)
        print("{:<10} {:<24} {:<15} {:<15} {:>10} {:>15}".format("", "", "", "", "GRAND TOTAL:", self.format_currency(grand_total)))
        print("=" * 130)
        
        return grand_total, applied_coupon or "None", discount_amount, gst_amount, subtotal

    def checkout(self):
        user_bookings = self.get_user_bookings()
        if not user_bookings:
            print("=" * 50)
            print("No Booking in cart to checkout!")
            print("=" * 50)
            return

        print("\n--- AVAILABLE COUPONS ---")
        print("• WELCOME10 : 10% Discount (Min Subtotal: Rs. 5,000)")
        print("• FLAT500   : Rs. 500 Flat Discount (Min Subtotal: Rs. 5,000)")
        coupon_code = input("Enter Coupon Code (or press Enter to skip): ").strip()

        print("\nBooking Summary & Bill:")
        grand_total, applied_coupon, discount_amount, gst_amount, subtotal = self.print_booking_summary(user_bookings, coupon_code)

        name = self.current_user if self.current_user else "Guest"
        phone = input("Enter customer phone (optional): ").strip()
        payment = self.payment_method()

        confirm = input(f"Proceed to checkout for {name}? (y/n): ").lower()
        if confirm != 'y': 
            print("Checkout cancelled.")
            return

        receipt_no = self.get_next_receipt_number()
        
        # Generate Bill Text for Receipt File
        lines = []
        lines.append("=" * 85)
        lines.append("{:^85}".format("MOVIE BOOKING & CONCESSIONS - RECEIPT"))
        lines.append("=" * 85)
        lines.append(f"Receipt No        : {receipt_no}")
        lines.append(f"Customer Name     : {name}")
        lines.append(f"Phone             : {phone if phone else 'Not Available'}")
        lines.append(f"Date & Time       : {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}")
        lines.append(f"Payment Method    : {payment}")
        lines.append("-" * 85)
        lines.append("{:<8} {:<22} {:<15} {:>12} {:>15} {:>15}".format("ID", "Movie Name", "Showtime", "Seats", "Price", "Subtotal"))
        lines.append("-" * 85)
    
        for item in user_bookings:
            lines.append("{:<8} {:<22} {:<15} {:>12} {:>15} {:>15}".format(
                item.movie_id, item.movie_name[:20], item.showtime, 
                item.seats_booked_count(), self.format_currency(item.ticket_price), 
                self.format_currency(item.subtotal())
            ))
            for s in item.snacks:
                lines.append(f"   + Snack: {s['name']} x {s['qty']} = {self.format_currency(s['price'] * s['qty'])}")
    
        lines.append("-" * 85)
        lines.append(f"{'Subtotal:':>68} {self.format_currency(subtotal):>15}")
        if applied_coupon != "None":
            lines.append(f"{'Coupon Applied (' + applied_coupon + '):':>68} -{self.format_currency(discount_amount):>14}")
        lines.append(f"{'GST (5%):':>68} +{self.format_currency(gst_amount):>14}")
        lines.append("=" * 85)
        lines.append(f"{'PAYMENT METHOD:':>68} {payment:>15}")
        lines.append(f"{'GRAND TOTAL:':>68} {self.format_currency(grand_total):>15}")
        lines.append("=" * 85)
        bill_text = "\n".join(lines)

        receipt_file = os.path.join(self.receipts_dir, f"receipt_{receipt_no}.txt")
        with open(receipt_file, "w", encoding="utf-8") as f:
            f.write(bill_text)

        for item in user_bookings:
            self.booking_history.append({
                "Receipt No": receipt_no, 
                "Customer Name": name, 
                "Phone": phone,
                "Movie Name": item.movie_name,
                "Genre": item.movie_genre,
                "Showtime": item.showtime,
                "Date": datetime.now().strftime("%Y-%m-%d"), 
                "Time": datetime.now().strftime("%H:%M:%S"),
                "Payment Method": payment,
                "Coupon": applied_coupon,
                "Grand Total": grand_total
            })
        self.save_booking_history()

        self.booking = [b for b in self.booking if b.username.lower() != self.current_user.lower()]
        self.save_booking()
    
        print("\n" + bill_text)
        print(f"\n[Success] Receipt saved to '{receipt_file}'")
        print("------------------------------------------")
        print(" Thank you for booking movies with us! ")
        print("------------------------------------------")

