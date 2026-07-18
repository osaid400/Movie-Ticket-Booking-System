# Movie Ticket Booking System

A console-based Movie Ticket Booking System built with Python. This project demonstrates JSON file handling, seat allocation, receipt generation, booking history, and menu-driven programming.

---

## Features

* View Movies (with detailed schedules, pricing, and available seat status)
* Search Movie
  * By Movie ID
  * By Name
  * By Genre
* Book Movie Tickets (supports multi-seat selection)
* View Current Active Booking
* Update Booking (change assigned seats dynamically)
* Cancel/Remove Booking (automatically restores available seats)
* Calculate Bill & Live Subtotal Tracking
* Checkout System
* Automatic Receipt Number Generation
* Save Customer Receipts (.txt)
* Booking History Master Tracker (JSON)
* Movie Data Persistence (JSON)
* Current Booking Cart Persistence (JSON)
* Dynamic Seat Management (A1-C2 layout)
* Input Validation and Value Error Prevention
* Exception Handling

---

## Technologies Used

* Python 3
* JSON (For data storage and persistence)
* Datetime Module (For live scheduling timestamps)
* OS Module (For folder creation and file handling)
* Sys Module

---

## Project Structure

```text
Movie-Ticket-Booking-System/
│
├── movie_booking_system.py
├── .gitignore
├── customer_receipts/
│   ├── receipt_1001.txt
│   ├── receipt_1002.txt
│   └── ...
└── README.md
```

---

## How to Run

Clone the repository

```bash
git clone https://github.com/osaid400/Movie-Ticket-Booking-System.git
```

Move into the project folder

```bash
cd Movie-Ticket-Booking-System
```

Run the project

```bash
python movie_booking_system.py
```

---

## Example Outputs

## View Movies

```text
===============================================================================================================================
Movie ID        Movie Name               Genre              Ticket Price              Available Seats
===============================================================================================================================
101             Avengers: Endgame        Action                Rs. 800     A1, A2, A3, A4, B1, B2, B3, B4, C1, C2
102             Spider-Man: No Way Home  Action                Rs. 750     A1, A2, A3, A4, B1, B2, B3, B4, C1, C2
```

---

## Search Movie

```text
Search by:
1. Movie ID
2. Movie Name
3. Genre
Enter your choice: 3

Enter the Genre to search: Sci-Fi

===============================================================================================================================
Movie ID        Movie Name               Genre              Ticket Price              Available Seats
===============================================================================================================================
103             Interstellar             Sci-Fi                Rs. 700     A1, A2, A3, A4, B1, B2, B3, B4, C1, C2
105             Inception                Sci-Fi                Rs. 750     A1, A2, A3, A4, B1, B2, B3, B4, C1, C2
```

---

## Book Movie

```text
Enter the Movie ID: 101
Selected Movie:
===============================================================================================================================
Movie ID        Movie Name               Genre              Ticket Price              Available Seats
===============================================================================================================================
101             Avengers: Endgame        Action             Rs. 800                  A1, A2, A3, A4, B1, B2, B3, B4, C1, C2
===============================================================================================================================
Enter the seat codes you want to book (example: A1, B3, C2)
Seat codes: A1, A2

2 seat(s) booked successfully for Avengers: Endgame.
Assigned Seats: A1, A2
Remaining Available Seats: A3, A4, B1, B2, B3, B4, C1, C2
```

---

## View My Booking

```text
===============================================================================================================================
Movie ID        Movie Name               Genre              Ticket Price              Seats Booked
===============================================================================================================================
101             Avengers: Endgame        Action             Rs. 800                       A1, A2
===============================================================================================================================
```

---

## Update Booking

```text
Your Booked Seats: A1, A2
Enter the seat number you want to change: A1
Available Seats: A3, A4, B1, B2, B3, B4, C1, C2
Enter the new seat number: A3

Seat updated successfully! A1 -> A3
Your Updated Seats: A3, A2
```

---

## Cancel Booking

```text
Removing: Avengers: Endgame x ['A3', 'A2']
Are you sure you want to remove this booking? (y/n): y
Booking removed successfully.
```

---

## Calculate Bill

```text
===============================================================================================================================
Movie ID        Movie Name               Genre              Ticket Price          Qty         Subtotal
===============================================================================================================================
101             Avengers: Endgame        Action                 Rs. 800            2         Rs. 1600
===============================================================================================================================
                                                            Grand Total                      Rs. 1600
===============================================================================================================================
```

---

## Checkout

```text
Enter customer name (leave blank for 'Guest'): Abdullah Farooq
Enter customer phone (optional): 03001234567

Proceed to checkout and generate bill for Abdullah Farooq? (y/n): y

Receipt saved to customer_receipts/receipt_1001.txt successfully.
Thank you for booking movies with us!
```

---

## Receipt Example

```text
============================================================
                  Movie Booking - RECEIPT
============================================================
Receipt No    : 1001
Customer Name : Abdullah Farooq
Phone         : 03001234567
Date & Time   : 2026-07-18 11:03:00
------------------------------------------------------------
ID     Movie Name                Seats             Subtotal
------------------------------------------------------------
101    Avengers: Endgame             2             Rs. 1600
   Seats: A3, A2
------------------------------------------------------------
                          Grand Total:             Rs. 1600
============================================================
```

---

## Concepts Covered

* Functions & Modular Programming
* Lists and Dictionaries
* CRUD Operations (Create, Read, Update, Delete Booking Data)
* JSON File Handling (Persistent Storage across sessions)
* Text-based Receipt Generation & Formatting
* Dynamic Seat Allocation & State Preservation
* Search Algorithms (By ID, Substring Name matching, and Genre)
* Menu-Driven Interactive Systems
* Input Validation and Exception Handling
* Datetime Timestamp Tracking
* OS Directory Mapping

---

## Future Improvements

* Administrator Panel (Add/Remove Movies, Change Pricing)
* Interactive Graphical User Interface (GUI using Tkinter)
* Visual Seat Mapping Grid Layout
* Integration with SQLite Database for larger datasets
* Advanced Analytics (Top Grossing Movies / Monthly Statistics Report)
* Discount Code and Promotional Voucher support

---

## Learning Outcomes

This project helped me practice:

* Structured data serialization and deserialization with JSON.
* Managing independent data states (Movies, Active Cart, Completed History) interactively.
* Dynamic element swapping and array validation (Seat modification mechanics).
* Formatted CLI text output layouts using alignment flags.
* Defensive coding patterns against erroneous user inputs.

---

## Author

**Muhammad Abdullah Farooq**

GitHub: https://github.com/osaid400