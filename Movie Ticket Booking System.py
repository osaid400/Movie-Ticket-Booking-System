# MOVIE TICKET BOOKING SYSTEM
# Author: Muhammad Abdullah Farooq
# Language: Python
# Level: Beginner

import sys
import os
import json
from datetime import datetime

print("============ Welcome to Movie Ticket Booking System=============")

# ---------------- FILE HANDLING ----------------

def load_movies():
    if os.path.exists("movies.json"):
        with open("movies.json", "r") as file:
            data = json.load(file)
        return data 
    else:
        return []

def save_movies(movies_data=None):
    if movies_data is None:
        movies_data = movies
    with open("movies.json", "w") as file:
        json.dump(movies_data, file, indent=6)

movies = load_movies()

if not movies:
    movies = [
        {"Movie ID":101,"Movie Name":"Avengers: Endgame","Genre":"Action","Show Time":"10:00 AM","Ticket Price":800,"Available Seats":["A1","A2","A3","A4","B1","B2","B3","B4","C1","C2"]},
        {"Movie ID":102,"Movie Name":"Spider-Man: No Way Home","Genre":"Action","Show Time":"11:00 AM","Ticket Price":750,"Available Seats":["A1","A2","A3","A4","B1","B2","B3","B4","C1","C2"]},
        {"Movie ID":103,"Movie Name":"Interstellar","Genre":"Sci-Fi","Show Time":"12:00 PM","Ticket Price":700,"Available Seats":["A1","A2","A3","A4","B1","B2","B3","B4","C1","C2"]},
        {"Movie ID":104,"Movie Name":"The Dark Knight","Genre":"Action","Show Time":"1:00 PM","Ticket Price":850,"Available Seats":["A1","A2","A3","A4","B1","B2","B3","B4","C1","C2"]},
        {"Movie ID":105,"Movie Name":"Inception","Genre":"Sci-Fi","Show Time":"2:00 PM","Ticket Price":750,"Available Seats":["A1","A2","A3","A4","B1","B2","B3","B4","C1","C2"]},
        {"Movie ID":106,"Movie Name":"Fast X","Genre":"Action","Show Time":"3:00 PM","Ticket Price":650,"Available Seats":["A1","A2","A3","A4","B1","B2","B3","B4","C1","C2"]},
        {"Movie ID":107,"Movie Name":"Joker","Genre":"Drama","Show Time":"4:00 PM","Ticket Price":700,"Available Seats":["A1","A2","A3","A4","B1","B2","B3","B4","C1","C2"]},
        {"Movie ID":108,"Movie Name":"Frozen II","Genre":"Animation","Show Time":"5:00 PM","Ticket Price":600,"Available Seats":["A1","A2","A3","A4","B1","B2","B3","B4","C1","C2"]},
        {"Movie ID":109,"Movie Name":"Toy Story 4","Genre":"Animation","Show Time":"6:00 PM","Ticket Price":550,"Available Seats":["A1","A2","A3","A4","B1","B2","B3","B4","C1","C2"]},
        {"Movie ID":110,"Movie Name":"Mission: Impossible","Genre":"Action","Show Time":"7:00 PM","Ticket Price":900,"Available Seats":["A1","A2","A3","A4","B1","B2","B3","B4","C1","C2"]},
        {"Movie ID":111,"Movie Name":"The Batman","Genre":"Action","Show Time":"8:00 PM","Ticket Price":850,"Available Seats":["A1","A2","A3","A4","B1","B2","B3","B4","C1","C2"]},
        {"Movie ID":112,"Movie Name":"Doctor Strange","Genre":"Fantasy","Show Time":"9:00 PM","Ticket Price":800,"Available Seats":["A1","A2","A3","A4","B1","B2","B3","B4","C1","C2"]},
        {"Movie ID":113,"Movie Name":"Avatar","Genre":"Sci-Fi","Show Time":"10:00 PM","Ticket Price":950,"Available Seats":["A1","A2","A3","A4","B1","B2","B3","B4","C1","C2"]},
        {"Movie ID":114,"Movie Name":"Black Panther","Genre":"Action","Show Time":"11:00 AM","Ticket Price":750,"Available Seats":["A1","A2","A3","A4","B1","B2","B3","B4","C1","C2"]},
        {"Movie ID":115,"Movie Name":"Kung Fu Panda","Genre":"Animation","Show Time":"12:30 PM","Ticket Price":500,"Available Seats":["A1","A2","A3","A4","B1","B2","B3","B4","C1","C2"]},
        {"Movie ID":116,"Movie Name":"The Lion King","Genre":"Animation","Show Time":"2:30 PM","Ticket Price":550,"Available Seats":["A1","A2","A3","A4","B1","B2","B3","B4","C1","C2"]},
        {"Movie ID":117,"Movie Name":"John Wick 4","Genre":"Action","Show Time":"4:30 PM","Ticket Price":850,"Available Seats":["A1","A2","A3","A4","B1","B2","B3","B4","C1","C2"]},
        {"Movie ID":118,"Movie Name":"Titanic","Genre":"Romance","Show Time":"6:30 PM","Ticket Price":650,"Available Seats":["A1","A2","A3","A4","B1","B2","B3","B4","C1","C2"]},
        {"Movie ID":119,"Movie Name":"The Conjuring","Genre":"Horror","Show Time":"8:30 PM","Ticket Price":700,"Available Seats":["A1","A2","A3","A4","B1","B2","B3","B4","C1","C2"]},
        {"Movie ID":120,"Movie Name":"Oppenheimer","Genre":"Biography","Show Time":"9:30 PM","Ticket Price":950,"Available Seats":["A1","A2","A3","A4","B1","B2","B3","B4","C1","C2"]}
    ]
    save_movies(movies)

def load_booking():
    if os.path.exists("booking.json"):
        with open("booking.json", "r") as file:
            data = json.load(file)
        return data
    else:
        return []

def load_booking_history():
    if os.path.exists("booking_history.json"):
        with open("booking_history.json", "r") as file:
            data = json.load(file)
        return data
    else:
        return []

booking = load_booking()
booking_history = load_booking_history()

def save_booking(booking_data=None):
    if booking_data is None:
        booking_data = booking
    with open("booking.json", "w") as file:
        json.dump(booking_data, file, indent=5)

def save_booking_history(booking_history_data=None):
    if booking_history_data is None:
        booking_history_data = booking_history
    with open("booking_history.json", "w") as file:
        json.dump(booking_history_data, file, indent=6)

if not booking:
    booking = []
    save_booking()

# ------------------ Functions ------------------

def format_currency(amount):
    return f"Rs. {amount}"

def view_movies():
    if len(movies) == 0:
        print("No movies available!")
        return
    print("===============================================================================================================================")
    print("{:<15} {:<24} {:<15} {:>18} {:>28}".format("Movie ID", "Movie Name", "Genre", "Ticket Price", "Available Seats"))
    print("===============================================================================================================================")
    for movie in movies:
        print("{:<15} {:<24} {:<15} {:>15} {:>48}".format(
            movie["Movie ID"],
            movie["Movie Name"],
            movie["Genre"],
            format_currency(movie["Ticket Price"]),
            ", ".join(movie["Available Seats"]),
        ))
    print("===============================================================================================================================")

def search_movie():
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
            print("===============================================================================================================================")
            print("{:<15} {:<24} {:<15} {:>18} {:>28}".format("Movie ID", "Movie Name", "Genre", "Ticket Price", "Available Seats"))
            print("===============================================================================================================================")
            print("{:<15} {:<24} {:<15} {:>18} {:>45}".format(
                found_movie["Movie ID"],
                found_movie["Movie Name"],
                found_movie["Genre"],
                format_currency(found_movie["Ticket Price"]),
                ", ".join(found_movie["Available Seats"]),
            ))
            print("===============================================================================================================================")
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
            print("===============================================================================================================================")
            print("{:<15} {:<24} {:<15} {:>18} {:>28}".format("Movie ID", "Movie Name", "Genre", "Ticket Price", "Available Seats"))
            print("===============================================================================================================================")
            for movie in results:
                print("{:<15} {:<24} {:<15} {:>18} {:>45}".format(
                    movie["Movie ID"],
                    movie["Movie Name"],
                    movie["Genre"],
                    format_currency(movie["Ticket Price"]),
                    ", ".join(movie["Available Seats"]),
                ))
            print("===============================================================================================================================")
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
            print("===============================================================================================================================")
            print("{:<15} {:<24} {:<15} {:>18} {:>28}".format("Movie ID", "Movie Name", "Genre", "Ticket Price", "Available Seats"))
            print("===============================================================================================================================")
            for movie in results:
                print("{:<15} {:<24} {:<15} {:>18} {:>45}".format(
                    movie["Movie ID"],
                    movie["Movie Name"],
                    movie["Genre"],
                    format_currency(movie["Ticket Price"]),
                    ", ".join(movie["Available Seats"]),
                ))
            print("===============================================================================================================================")
            return

        print("Invalid search choice. Please select 1, 2, or 3.")

def book_movie():
    global booking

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
    print("===============================================================================================================================")
    print("{:<15} {:<24} {:<15} {:>18} {:>28}".format("Movie ID", "Movie Name", "Genre", "Ticket Price", "Available Seats"))
    print("===============================================================================================================================")
    print("{:<15} {:<24} {:<15} {:>15} {:>48}".format(
        movie["Movie ID"],
        movie["Movie Name"],
        movie["Genre"],
        format_currency(movie["Ticket Price"]),
        ", ".join(movie["Available Seats"]),
    ))
    print("===============================================================================================================================")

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

    existing_booking = next((movie_item for movie_item in booking if movie_item["Movie ID"] == movie_id), None)
    if existing_booking:
        existing_booking["Seats Booked"] += len(booked_seats)
        existing_booking["Seat Numbers"].extend(booked_seats)
    else:
        booking.append({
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
    save_booking()
    save_movies()

def view_my_booking():
    if not booking:
        print("=====================================================================================================================")
        print("---------------------------------------------------- No Booking! ----------------------------------------------------")
        print("=====================================================================================================================")
        return

    print("===============================================================================================================================")
    print("{:<15} {:<24} {:<15} {:>18} {:>28}".format("Movie ID", "Movie Name", "Genre", "Ticket Price", "Seats Booked"))
    print("===============================================================================================================================")
    for movie in booking:
        print("{:<15} {:<24} {:<15} {:>15} {:>27}".format(
            movie["Movie ID"],
            movie["Movie Name"],
            movie["Movie Genre"],
            format_currency(movie["Ticket Price"]),
            ", ".join(movie["Seat Numbers"]),
        ))
    print("===============================================================================================================================")

def update_booking():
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

    movie["Available Seats"].append(old_seat)
    movie["Available Seats"].remove(new_seat)

    seat_index = booking_movie["Seat Numbers"].index(old_seat)
    booking_movie["Seat Numbers"][seat_index] = new_seat
    booking_movie["Seats Booked"] = len(booking_movie["Seat Numbers"])

    print(f"Seat updated successfully! {old_seat} -> {new_seat}")
    print("Your Updated Seats:", ", ".join(booking_movie["Seat Numbers"]))
    save_movies()
    save_booking()

def cancel_booking():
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

    booking.remove(booking_movie)
    save_booking()
    save_movies()
    print("Booking removed successfully.")
    return

def print_booking_summary(booking_list):
    grand_total = 0
    print("===============================================================================================================================")
    print("{:<15} {:<24} {:<15} {:>18} {:>12} {:>15}".format("Movie ID", "Movie Name", "Genre", "Ticket Price", "Qty", "Subtotal"))
    print("===============================================================================================================================")

    for movie in booking_list:
        seat_count = len(movie["Seat Numbers"])
        subtotal = movie["Ticket Price"] * seat_count
        grand_total += subtotal
        print("{:<15} {:<24} {:<15} {:>15} {:>12} {:>18}".format(
            movie["Movie ID"],
            movie["Movie Name"],
            movie["Movie Genre"],
            format_currency(movie["Ticket Price"]),
            seat_count,
            format_currency(subtotal),
        ))

    print("===============================================================================================================================")
    print("{:<15} {:<24} {:<15} {:>18} {:>12} {:>15}".format("", "", "", "", "Grand Total", format_currency(grand_total)))
    print("===============================================================================================================================")
    return grand_total

def calculate_bill():
    if not booking:
        print("=====================================================================================================================")
        print("---------------------------------------------------- No Booking! ----------------------------------------------------")
        print("=====================================================================================================================")
        return 0

    return print_booking_summary(booking)

def get_next_receipt_number():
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

def checkout():
    global booking, booking_history

    if not booking:
        print("=====================================================================================================================")
        print("---------------------------------------------------- No Booking! ----------------------------------------------------")
        print("=====================================================================================================================")
        return

    grand_total = print_booking_summary(booking)

    name = input("Enter customer name (leave blank for 'Guest'): ").strip() or "Guest"
    phone = input("Enter customer phone (optional): ").strip()

    confirm = input(f"Proceed to checkout and generate bill for {name}? (y/n): ")
    if confirm.lower() != 'y':
        print("Checkout cancelled.")
        return

    now = datetime.now()
    receipt_number = get_next_receipt_number()
    receipt_file = os.path.join("customer_receipts", f"receipt_{receipt_number}.txt")

    # This builds and prints the final printed checkout receipt directly to the terminal!
    lines = []
    lines.append("="*60)
    lines.append("{:^60}".format("Movie Booking - RECEIPT"))
    lines.append("="*60)
    lines.append(f"Receipt No    : {receipt_number}")
    lines.append(f"Customer Name : {name}")
    if phone:
        lines.append(f"Phone         : {phone}")
    lines.append(f"Date & Time   : {now.strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append("-"*60)
    lines.append("{:<6} {:<22} {:>8} {:>20}".format("ID", "Movie Name", "Seats", "Subtotal"))
    lines.append("-"*60)

    for item in booking:
        subtotal = item["Ticket Price"] * item["Seats Booked"]
        lines.append("{:<6} {:<22} {:>8} {:>20}".format(
            item["Movie ID"],
            item["Movie Name"][:20],
            item["Seats Booked"],
            format_currency(subtotal),
        ))
        lines.append(f"   Seats: {', '.join(item['Seat Numbers'])}")

    lines.append("-"*60)
    lines.append("{:>38} {:>20}".format("Grand Total:", format_currency(grand_total)))
    lines.append("="*60)

    bill_text = "\n".join(lines)

    # Save to file
    with open(receipt_file, "w", encoding="utf-8") as file:
        file.write(bill_text)

    # Show it on the console panel directly
    print("\n" + bill_text + "\n")
    print(f"Receipt saved to {receipt_file} successfully.")

    # Save details to master history array tracker
    booking_history.append({
        "Receipt No": receipt_number,
        "Customer Name": name,
        "Phone": phone,
        "Date": now.strftime("%Y-%m-%d"),
        "Time": now.strftime("%H:%M:%S"),
        "Items": [
            {
                "Movie ID": item["Movie ID"],
                "Name": item["Movie Name"],
                "Price": item["Ticket Price"],
                "Quantity": item["Seats Booked"],
                "Seat Numbers": item["Seat Numbers"],
                "Subtotal": item["Ticket Price"] * item["Seats Booked"],
            }
            for item in booking
        ],
        "Grand Total": grand_total,
    })
    save_booking_history()

    # Empty active cart
    booking.clear()
    save_booking()
    save_movies()
    print("Thank you for booking movies with us!")

def exit_system():
    print("Thank you for Booking Movies with Us!")
    print("Good Bye! Have a nice day!")
    print("Exiting the Movie Ticket Booking System...")
    input("Press Enter to close window!")
    sys.exit()

while True:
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
        choice = int(input("Enter the number: "))
    except ValueError:
        print("Invalid Choice! Please enter a number.")
        continue
    except Exception as e:
        print(f"An error occurred: {e}")
        continue

    print()
    
    if choice == 1:
        view_movies()
    elif choice == 2:
        search_movie()
    elif choice == 3:
        book_movie()
    elif choice == 4:
        view_my_booking()
    elif choice == 5:
        update_booking()
    elif choice == 6:
        cancel_booking()
    elif choice == 7:
        calculate_bill()
    elif choice == 8:
        checkout()
    elif choice == 0:
        exit_system()
    else:
        print("Invalid choice! Please try again.")