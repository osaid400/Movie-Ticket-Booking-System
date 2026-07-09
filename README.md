# Movie Ticket Booking System

A console-based **Movie Ticket Booking System** built with Python. This project demonstrates the use of functions, lists, dictionaries, loops, seat-level tracking, searching, and input validation to simulate a real movie ticket booking platform.

---

## Features

* View all movies with show time, price, and available seats
* Search movies by:
  * Movie ID
  * Movie Name
  * Genre
* Book specific seats (e.g. A1, B3, C2) instead of just a quantity
* View current bookings
* Update a booked seat to a different seat
* Cancel a booking (seats returned to availability)
* Calculate total bill
* Checkout with receipt generation
* Automatic seat availability management
* Input validation for all user entries

---

## Technologies Used

* Python 3

---

## Concepts Covered

* Functions
* Lists
* Dictionaries
* Loops
* Conditional Statements
* User Input Validation
* Searching
* List Comprehensions
* `next()` Function
* String Formatting
* Seat-Level Data Tracking
* Console-Based Application Design

---

## Project Structure

```text
Movie-Ticket-Booking-System/
│
├── Movie Ticket Booking System.py
└── README.md
```

---

## How to Run

1. Clone the repository

```bash
git clone https://github.com/osaid400/Movie-Ticket-Booking-System.git
```

2. Open the project folder

```bash
cd Movie-Ticket-Booking-System
```

3. Run the application

```bash
python "Movie Ticket Booking System.py"
```

---

# Example Output

## Main Menu

```text
============ Welcome to Movie Ticket Booking System ============

=============== Select the Option (0-8) ===============
1. View Movies
2. Search Movie
3. Book Movie
4. View My Booking
5. Update Booking
6. Cancel Booking
7. Calculate Bill
8. Checkout
0. Exit
========================================================
```

---

## View Movies

```text
Movie ID   Movie Name            Genre       Ticket Price                Available Seats
101       Avengers: Endgame     Action         Rs. 800          A1, A2, A3, A4, B1, B2, B3, B4, C1, C2
```

---

## Book Movie

```text
Enter the Movie ID: 101

Selected Movie:
Movie ID      Movie Name              Genre       Ticket Price            Available Seats
101        Avengers: Endgame          Action         Rs. 800        A1, A2, A3, A4, B1, B2, B3, B4, C1, C2

Enter the seat codes you want to book (example: A1, B3, C2)
Seat codes: A1 A2

2 seat(s) booked successfully for Avengers: Endgame.
Assigned Seats: A1, A2
Remaining Available Seats: A3, A4, B1, B2, B3, B4, C1, C2
```

---

## View My Booking

```text
Movie ID      Movie Name           Genre       Ticket Price    Seats Booked
101        Avengers: Endgame       Action         Rs. 800        A1, A2
```

---

## Calculate Bill

```text
Movie ID       Movie Name           Genre       Ticket Price     Qty     Subtotal
101        Avengers: Endgame       Action         Rs. 800         2       Rs. 1600

Grand Total                                        Rs. 1600
```

---

## Checkout

```text
Proceed to Checkout? (Y/N): y

================================= RECEIPT =================================
Thank you for your booking!
Your total amount is: Rs. 1600

-------------------------------- THANK YOU  -------------------------------
```

---

## Future Improvements

* Store bookings using file handling
* Save customer information
* Generate booking/invoice numbers
* Apply discounts and coupons
* Add GST/Tax calculation
* Add multiple payment methods
* Store booking history
* Admin panel for managing movies and showtimes
* Database integration (SQLite/MySQL)
* Graphical User Interface (Tkinter/PyQt)

---

## Learning Outcomes

This project helped me practice:

* Designing menu-driven applications
* Managing seat-level availability using dictionaries and lists
* Working with lists of records
* Searching data by multiple criteria
* Updating and cancelling records
* Handling user input safely
* Writing modular, reusable functions (`print_booking_summary()` shared between billing and checkout)
* Building a complete CRUD-style console application with a non-trivial data model

---

## Author

**Muhammad Abdullah Farooq**

GitHub: https://github.com/osaid400