# ============================================
# MOVIE TICKET BOOKING SYSTEM
# Author: Muhammad Abdullah Farooq
# Language: Python 3
# ============================================

import sys
import os
import json
from datetime import datetime


class Movie:
    
    def __init__(self, movie_id, name, genre, show_time, ticket_price, available_seats=None):
        self.movie_id = movie_id
        self.name = name
        self.genre = genre
        self.show_time = show_time
        self.ticket_price = ticket_price
        self.available_seats = available_seats if available_seats else ["A1","A2","A3","A4","B1","B2","B3","B4","C1","C2"]

    def to_dict(self):
        return {
            "Movie ID": self.movie_id, "Movie Name": self.name, "Genre": self.genre,
            "Show Time": self.show_time, "Ticket Price": self.ticket_price,
            "Available Seats": self.available_seats
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data["Movie ID"], data["Movie Name"], data["Genre"], data["Show Time"], data["Ticket Price"], data["Available Seats"])


class User:
    def __init__(self, username, password, role):
        self.username = username
        self.password = password
        self.role = role


class MovieBookingSystem:

    def __init__(self):
        self.movies_file = "movies.json"
        self.booking_file = "booking.json"
        self.booking_history_file = "booking_history.json"
        
        self.movies = []
        self.booking = []
        self.booking_history = []
        self.users = [User("admin", "12345", "Admin")]

        self.load_movies()
        self.load_booking()
        self.load_booking_history()

    def _normalize_movie(self, m): 
        return Movie.from_dict(m) if isinstance(m, dict) else m
    
    def _find_movie(self, movie_id): 
        return
        next((m for m in self.movies if m.movie_id == movie_id), None)

    def load_movies(self):
        if os.path.exists(self.movies_file):
            with open(self.movies_file, "r") as file: data = json.load(file)
            self.movies = [self._normalize_movie(m) for m in data]
        else:
            self.movies = []
            self.save_movies()

    def save_movies(self):
        with open(self.movies_file, "w") as file: 
            json.dump([m.to_dict() for m in self.movies], file, indent=4)

    def load_booking(self):
        self.booking = json.load(open(self.booking_file))if os.path.exists(self.booking_file) else []

    def save_booking(self):
        with open(self.booking_file, "w") as file: json.dump(self.booking, file, indent=4)

    def load_booking_history(self):
        self.booking_history = json.load(open(self.booking_history_file)) if os.path.exists(self.booking_history_file) else []
    
    def save_booking_history(self):
        with open(self.booking_history_file, "w") as file: json.dump(self.booking_history, file, indent=4)
    
    @staticmethod
    def format_currency(amount): 
        return f"Rs. {amount:,.2f}"

    def _find_movie(self, movie_id): 
        return next((m for m in self.movies if m.movie_id == movie_id), None)        

    def admin_login(self):
        username = input("Enter admin username: ").strip()
        password = input("Enter admin password: ").strip()

        user = next((u for u in self.users if u.username.lower() == username.lower()), None)
        if user and user.password == password:
            print("Admin login successful!")
            return True

        print("Invalid credentials! Access denied.")
        return False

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
                return
            else:
                print("Invalid choice! Please try again.")
    
    def customer_menu(self):
        while True:
            print("=================== CUSTOMER MENU =====================")
            print()
            print("=============== Select the Option (0-8) ===============")
            print("1. View Movies")
            print("2. Search Movie")
            print("3. Book Movie")
            print("4. View My Booking")
            print("5. Update Booking ")
            print("6. Cancel Booking")
            print("7. Calculate Bill")
            print("8. Checkout")
            print("0. Exit")
            print("========================================================")
            
            try: 
                choice = int(input("Enter: "))
            except:
                print("Invalid!")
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
            elif choice == 0: return

    def add_new_movie(self):
        try: 
            movie_id = int(input("Enter Movie ID: "))
        except:
            print("Invalid ID!")
            return
        
        if self._find_movie(movie_id):
            print("ID already exists!")
            return
        
        name = input("Movie Name: ").strip()
        genre = input("Genre: ").strip()
        show_time = input("Show Time: ").strip()
        
        try:
            price = float(input("Ticket Price: "))
        except: 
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
        print("="*120)
        print("{:<10} {:<25} {:<12} {:<10} {:>15} {:>40}".format("Movie ID", "Movie Name", "Genre", "Show Time", "Price", "Available Seats"))
        print("="*120)
        for m in self.movies:
            print("{:<10} {:<25} {:<12} {:<10} {:>15} {:>40}".format(
                m.movie_id, m.name[:24], m.genre, m.show_time,
                self.format_currency(m.ticket_price), ", ".join(m.available_seats)
            ))
        print("="*120)

    def update_movie(self):
        try:
            movie_id = int(input("Enter Movie ID to update: "))
        except:
            print("Invalid ID!")
            return
        
        movie = self._find_movie(movie_id)
        
        if not movie:
            print("Not found!")
            return
        
        name = input(f"New Name [{movie.name}]: ").strip()
        price = input(f"New Price [{movie.ticket_price}]: ").strip()
        show_time = input(f"New Show Time [{movie.show_time}]: ").strip()

        if name: movie.name = name
        if price: movie.ticket_price = float(price)
        if show_time: movie.show_time = show_time 
        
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
        print(f"Total Revenue  : Rs. {total_revenue:.2f}")
        print("=======================================================")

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
            print(f"Booked Movies:  {rec.get('Movie ID')}")

            print("  " + "-" * 75)
            print(f"  Subtotal    : {self.format_currency(rec.get('Subtotal', 0))}")
            print(f"  Discount    : -{self.format_currency(rec.get('Discount', 0))}")
            print(f"  GST (5%)    : +{self.format_currency(rec.get('GST', 0))}")
            print(f"  Grand Total : {self.format_currency(rec.get('Grand Total', 0))}")
            print("=" * 83)

    def get_next_receipt_number(self):
        if not os.path.exists("customer_receipts"):
            os.makedirs("customer_receipts")

        receipt_files = [name for name in os.listdir("customer_receipts") if name.startswith("receipt_") and name.endswith(".txt")]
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
            print("Search by:\n1. Movie ID\n2. Movie Name\n3. Genre")
            search_choice = input("Enter your choice: ").strip()
            print()

            if search_choice == "1":
                while True:
                    try:
                        search_id = int(input("Enter the Movie ID: ").strip())
                        break
                    except ValueError:
                        print("Invalid Movie ID! Please enter a number.")

                if search_id <= 0:
                    print("Enter a valid Movie ID!")
                    continue

                found_movie = next((movie for movie in movies if movie["Movie ID"] == search_id), None)
                if not found_movie:
                    print("No movies found with that Movie ID.")
                    return
                print("=" * 130)
                print("{:<15} {:<24} {:<15} {:>18} {:>28}".format("Movie ID", "Movie Name", "Genre", "Ticket Price", "Available Seats"))
                print("=" * 130)
                print("{:<15} {:<24} {:<15} {:>18} {:>45}".format(
                    found_movie["Movie ID"],
                    found_movie["Movie Name"],
                    found_movie["Genre"],
                    self.format_currency(found_movie["Ticket Price"]),
                    ", ".join(found_movie["Available Seats"]),
                ))
                print("=" * 130)
                return

            if search_choice == "2":
                search_name = input("Enter the Movie Name to search: ").strip()
                if not search_name:
                    print("Please enter a valid Movie Name.")
                    return

                results = [movie for movie in movies if search_name.lower() in movie["Movie Name"].lower()]
                if not results:
                    print("No movies found with that name.")
                    return
                print("=" * 130)
                print("{:<15} {:<24} {:<15} {:>18} {:>28}".format("Movie ID", "Movie Name", "Genre", "Ticket Price", "Available Seats"))
                print("=" * 130)
             
                for movie in results:
                    print("{:<15} {:<24} {:<15} {:>18} {:>45}".format(
                        movie["Movie ID"],
                        movie["Movie Name"],
                        movie["Genre"],
                        self.format_currency(movie["Ticket Price"]),
                    ", ".join(movie["Available Seats"]),
                    ))
                    print("=" * 130)
                    return

            if search_choice == "3":
                search_genre = input("Enter the Genre to search: ").strip()
                if not search_genre:
                    print("Please enter a valid Genre.")
                    return

                results = [movie for movie in movies if search_genre.lower() in movie["Genre"].lower()]
                if not results:
                    print("No movies found in that Genre.")
                    return
                print("=" * 130)
                print("{:<15} {:<24} {:<15} {:>18} {:>28}".format("Movie ID", "Movie Name", "Genre", "Ticket Price", "Available Seats"))
                print("=" * 130)
            
                for movie in results:
                    print("{:<15} {:<24} {:<15} {:>18} {:>45}".format(
                        movie["Movie ID"],
                        movie["Movie Name"],
                        movie["Genre"],
                        self.format_currency(movie["Ticket Price"]),
                        ", ".join(movie["Available Seats"]),
                    ))
                    print("=" * 130)
                return

            print("Invalid search choice. Please select 1, 2, or 3.")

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

        
        movie = next((movie for movie in movies if movie["Movie ID"] == movie_id), None)
        if movie is None:
            print("Movie not found!")
            return

        print("Selected Movie:")
        print("=" * 130)
        print("{:<15} {:<24} {:<15} {:>18} {:>28}".format("Movie ID", "Movie Name", "Genre", "Ticket Price", "Available Seats"))
        print("=" * 130)
        print("{:<15} {:<24} {:<15} {:>15} {:>48}".format(
            movie["Movie ID"],
            movie["Movie Name"],
            movie["Genre"],
            self.format_currency(movie["Ticket Price"]),
            ", ".join(movie["Available Seats"]),
        ))
        print("=" * 130)

        if not movie["Available Seats"]:
            print("No seats are available for this movie.")
            return

        print("Enter the seat codes you want to book (example: A1, B3, C2)")
        seat_input = input("Seat codes: ").strip().upper()

        if not seat_input:
            print("No seat selected.")
            return

        selected_seats = []
        for seat in seat_input.replace(",", " ").split():
            seat = seat.strip()
            if seat in movie["Available Seats"]:
                if seat not in selected_seats:
                    selected_seats.append(seat)
            else:
                print(f"Seat {seat} is not available.")

        if not selected_seats:
            print("No valid seats selected.")
            return

        booked_seats = selected_seats
        remaining_seats = [seat for seat in movie["Available Seats"] if seat not in booked_seats]
        movie["Available Seats"] = remaining_seats

        movie = self._find_movie(movie_id)
        existing_booking = next((movie_item for movie_item in booking if movie_item["Movie ID"] == movie_id), None)
        if existing_booking:
            existing_booking["Seats Booked"] += len(booked_seats)
            existing_booking["Seat Numbers"].extend(booked_seats)
        else:
            self.booking.append({
                "Movie ID": movie_id,
                "Movie Name": movie["Movie Name"],
                "Movie Genre": movie["Genre"],  
                "Ticket Price": movie["Ticket Price"],
                "Seats Booked": len(booked_seats),
                "Seat Numbers": booked_seats,
            })
        
        print(f"{len(booked_seats)} seat(s) booked successfully for {movie['Movie Name']}.")
        print("Assigned Seats:", ", ".join(booked_seats))
        print("Remaining Available Seats:", ", ".join(movie["Available Seats"]) if movie["Available Seats"] else "No seats left")
        self.save_booking()
        self.save_movies()

    def view_my_booking(self):
        if not booking:
            print("=====================================================================================================================")
            print("---------------------------------------------------- No Booking! ----------------------------------------------------")
            print("=====================================================================================================================")
            return

        print("=" * 130)
        print("{:<15} {:<24} {:<15} {:>18} {:>28}".format("Movie ID", "Movie Name", "Genre", "Ticket Price", "Seats Booked"))
        print("=" * 130)
    
        for movie in booking:
            print("{:<15} {:<24} {:<15} {:>15} {:>27}".format(
                movie["Movie ID"],
                movie["Movie Name"],
                movie["Movie Genre"],
                self.format_currency(movie["Ticket Price"]),
                ", ".join(movie["Seat Numbers"]),
            ))
        print("=" * 130)

    def update_booking(self):
        global booking, movies

        if not booking:
            print("Booking is Empty! Nothing to update.")
            return

        try:
            movie_id = int(input("Enter the Movie ID to update: ").strip())
        except ValueError:
            print("Invalid Movie ID! Please enter a number.")
            return

        booking_movie = next((movie_item for movie_item in booking if movie_item["Movie ID"] == movie_id), None)
        if booking_movie is None:
            print("Movie not found in current booking.")
            return

        movie = next((movie_item for movie_item in movies if movie_item["Movie ID"] == movie_id), None)
        if movie is None:
            print("Movie not found in movies list. Data mismatch.")
            return

        if not booking_movie["Seat Numbers"]:
            print("No seats booked for this movie.")
            return

        print("Your Booked Seats:", ", ".join(booking_movie["Seat Numbers"]))

        old_seat = input("Enter the seat number you want to change: ").strip().upper()
        if old_seat not in booking_movie["Seat Numbers"]:
            print(f"Seat {old_seat} is not in your booking!")
            return

        print("Available Seats:", ", ".join(movie["Available Seats"]) if movie["Available Seats"] else "No seats available")
        new_seat = input("Enter the new seat number: ").strip().upper()

        if not new_seat:
            print("No seat entered.")
            return

        if new_seat == old_seat:
            print("New seat is same as old seat! No change made.")
            return

        if new_seat in booking_movie["Seat Numbers"]:
            print(f"Seat {new_seat} is already in your booking.")
            return

        if new_seat not in movie["Available Seats"]:
            print(f"Seat {new_seat} is not available!")
            return

        self.movie["Available Seats"].append(old_seat)
        self.movie["Available Seats"].remove(new_seat)

        seat_index = booking_movie["Seat Numbers"].index(old_seat)
        booking_movie["Seat Numbers"][seat_index] = new_seat
        booking_movie["Seats Booked"] = len(booking_movie["Seat Numbers"])

        print(f"Seat updated successfully! {old_seat} -> {new_seat}")
        print("Your Updated Seats:", ", ".join(booking_movie["Seat Numbers"]))
        self.save_movies()
        self.save_booking()

    def cancel_booking(self):
        if not booking:
            print("Booking is Empty! Nothing to remove.")
            return

        try:
            movie_id = int(input("Enter the Movie ID to Cancel Booking: ").strip())
        except ValueError:
            print("Invalid Movie ID! Please enter a number.")
            return

        booking_movie = next((movie for movie in booking if movie["Movie ID"] == movie_id), None)
        if booking_movie is None:
            print("Movie not found in current booking.")
            return

        print("Removing:", booking_movie["Movie Name"], "x", booking_movie["Seat Numbers"])
        confirm = input("Are you sure you want to remove this booking? (y/n): ").strip().lower()
        if confirm != "y":
            print("Removal cancelled.")
            return

        movie = next((movie for movie in movies if movie["Movie ID"] == movie_id), None)
        if movie:
            for seat in booking_movie["Seat Numbers"]:
                if seat not in movie["Available Seats"]:
                    movie["Available Seats"].append(seat)

        self.booking.remove(booking_movie)
        self.save_booking()
        self.save_movies()
        print("Booking removed successfully.")
        return

    def print_booking_summary(self,booking_list):
        grand_total = 0
        print("=" * 130)
        print("{:<15} {:<24} {:<15} {:>18} {:>12} {:>15}".format("Movie ID", "Movie Name", "Genre", "Ticket Price", "Qty", "Subtotal"))
        print("=" * 130)

        for movie in booking_list:
            seat_count = len(movie["Seat Numbers"])
            subtotal = movie["Ticket Price"] * seat_count
            grand_total += subtotal
            print("{:<15} {:<24} {:<15} {:>15} {:>12} {:>18}".format(
                movie["Movie ID"],
                movie["Movie Name"],
                movie["Movie Genre"],
                self.format_currency(movie["Ticket Price"]),
                seat_count,
                self.format_currency(subtotal),
            ))

        print("="*130)
        print("{:<15} {:<24} {:<15} {:>18} {:>12} {:>15}".format("", "", "", "", "Grand Total", self.format_currency(grand_total)))
        print("===============================================================================================================================")
        return grand_total

    def get_next_receipt_number(self):
        if not os.path.exists("customer_receipts"):
            os.makedirs("customer_receipts")
    
        receipt_files = [name for name in os.listdir("customer_receipts") if name.startswith("receipt_") and name.endswith(".txt")]
        receipt_numbers = []
        for filename in receipt_files:
            try:
                receipt_numbers.append(int(filename[len("receipt_"):-4]))
            except ValueError:
                continue
        if receipt_numbers:
            return max(receipt_numbers) + 1
        return 1001

    def exit_system(self):
        print("===================================================")
        print("Thank you for Booking Movies with Us!")
        print("Good Bye! Have a nice day!")
        print("Exiting the Movie Ticket Booking System...")
        print("===================================================")
        input("Press Enter to close window!")
        sys.exit()

    def calculate_bill(self):
        if not booking:
            print("=====================================================================================================================")
            print("---------------------------------------------------- No Booking! ----------------------------------------------------")
            print("=====================================================================================================================")
            return 0

        return self.print_booking_summary(booking)
    
    def _calculate_subtotal(self, booking_list):
        return sum(item["Ticket Price"] * item["Seats Booked"] for item in booking_list)

    def _generate_receipt_lines(self, receipt_no, name, phone, booking_list, subtotal, discounted_total, discount_rate, gst_amount, grand_total, payment):
        lines = []
        lines.append("="*85)
        lines.append("{:^85}".format("MOVIE BOOKING - RECEIPT"))
        lines.append("="*85)
        lines.append(f"Receipt No    : {receipt_no}")
        lines.append(f"Customer Name : {name}")
        lines.append(f"Phone         : {phone if phone else 'Not Available'}")
        lines.append(f"Date & Time   : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        lines.append(f"Payment Method: {payment}")
        lines.append("-"*85)
        lines.append("{:<8} {:<25} {:>8} {:>12} {:>15}".format("ID", "Movie Name", "Seats", "Price", "Subtotal"))
        lines.append("-"*85)
    
        for item in booking_list:
            sub = item["Ticket Price"] * item["Seats Booked"]
            lines.append("{:<8} {:<25} {:>8} {:>12} {:>15}".format(
                item["Movie ID"], item["Movie Name"][:24], item["Seats Booked"],
                self.format_currency(item["Ticket Price"]), self.format_currency(sub)
            ))
            lines.append(f"   Seats: {', '.join(item['Seat Numbers'])}")
    
        lines.append("-"*85)
        lines.append("{:>68} {:>15}".format("Subtotal:", self.format_currency(subtotal)))
        if discount_rate > 0:
            lines.append("{:>68} -{:>14}".format(f"Discount ({int(discount_rate*100)}%):", self.format_currency(subtotal - discounted_total)))
        lines.append("{:>68} {:>15}".format("After Discount:", self.format_currency(discounted_total)))
        lines.append("{:>68} +{:>14}".format("GST (5%):", self.format_currency(gst_amount)))
        lines.append("="*85)
        lines.append("{:>68} {:>15}".format("GRAND TOTAL:", self.format_currency(grand_total)))
        lines.append("="*85)
        return "\n".join(lines)

    def _save_receipt_to_file(self, receipt_no, bill_text):
        if not os.path.exists("customer_receipts"): 
            os.makedirs("customer_receipts")
        receipt_file = os.path.join("customer_receipts", f"receipt_{receipt_no}.txt")
        with open(receipt_file, "w", encoding="utf-8") as file: file.write(bill_text)
        return receipt_file

    def _save_to_history(self, receipt_no, name, phone, booking_list, grand_total, payment):
        self.booking_history.append({
            "Receipt No": receipt_no, "Customer Name": name, "Phone": phone,
            "Date": datetime.now().strftime("%Y-%m-%d"), "Time": datetime.now().strftime("%H:%M:%S"),
            "Payment Method": payment,
            "Items": [{"Movie ID": b["Movie ID"], "Name": b["Movie Name"], "Price": b["Ticket Price"],
                       "Quantity": b["Seats Booked"], "Seat Numbers": b["Seat Numbers"],
                       "Subtotal": b["Ticket Price"] * b["Seats Booked"]} for b in booking_list],
            "Grand Total": grand_total
        })
        self.save_booking_history()

    def checkout(self):
        if not self.booking:
            print("=" * 50)
            print("No Booking!")
            print("=" * 50)
            return

        # 1. Calculate
        subtotal = self._calculate_subtotal(self.booking)
        discounted_total, discount_rate = self.apply_discount(subtotal)
        grand_total, gst_amount = self.calculate_gst(discounted_total)
    
        # 2. Customer Info
        name = input("Enter customer name (leave blank for 'Guest'): ").strip() or "Guest"
        phone = input("Enter customer phone (optional): ").strip()
        payment = self.payment_method()

        print("\n" + self.print_booking_summary(self.booking))
        print(f"Final Amount to Pay: {self.format_currency(grand_total)}")

        confirm = input(f"Proceed to checkout for {name}? (y/n): ").lower()
        if confirm != 'y': print("Checkout cancelled."); return

        # 3. Generate Receipt
        receipt_no = self.get_next_receipt_number()
        bill_text = self._generate_receipt_lines(receipt_no, name, phone, self.booking, 
                                                 subtotal, discounted_total, discount_rate, 
                                                 gst_amount, grand_total, payment)
    
        # 4. Save
        receipt_file = self._save_receipt_to_file(receipt_no, bill_text)
        self._save_to_history(receipt_no, name, phone, self.booking, grand_total, payment)

        # 5. Clear cart
        self.booking.clear()
        self.save_booking()
    
        print("\n" + bill_text)
        print(f"\nReceipt saved to {receipt_file}")
        print("Thank you for booking movies with us!")


def main_menu():
    system = MovieBookingSystem()

    print("============ Welcome to Movie Ticket Booking System =============")

    while True:
        print("\n============================= Main Menu ==============================")
        print("1. Booking as Customer")
        print("2. Login as Admin")
        print("0. Exit")
        print("======================================================================")

        choice = input("Enter your choice (1, 2, or 0): ").strip()

        if choice == "1": 
            system.customer_menu()
        elif choice == "2":
            if system.admin_login(): system.admin_menu()        
        elif choice == "0":
            system.exit_system()
        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main_menu()