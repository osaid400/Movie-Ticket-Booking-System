# Movie Ticket Booking System

A console-based Movie Ticket Booking System built with Python using Object-Oriented Programming (OOP) principles. This project demonstrates JSON file handling, dynamic seat allocation, visual cinema grid mapping, automated receipt generation, discount & tax calculations, admin management, and menu-driven programming.

---

## Features

* **Admin Panel:**
  * Add, Update, and Remove Movies dynamically
  * View Sales Report (Total Revenue & Total Bookings)
  * View Detailed Booking History

* **Customer System:**
  * **View Movies:** Displays movie schedule, prices, and available seat counts
  * **Search Movie:** Search by Movie ID, Name (substring match), or Genre
  * **Visual Seat Selection:** Real-time visual seating layout grid (Rows A, B, C with `[A1]` available and `[XX]` booked indicators)
  * **Book Movie Tickets:** Multi-seat booking capability
  * **View My Booking:** Check current active cart items and seat assignments
  * **Update Booking:** Change booked seats dynamically with instant grid updates
  * **Cancel Booking:** Remove bookings and restore seats automatically
  * **Calculate Bill:** Itemized breakdown with Subtotal, Discounts (5%-10%), GST (5%), and Grand Total
  * **Checkout System:** Support for multiple Payment Methods (Cash, Card, Mobile Payment) with customer details entry

* **Data & System Features:**
  * Persistent JSON Storage for Movies, Active Cart, and Booking History
  * Auto-generated Sequential Receipt Numbers (`receipt_1001.txt`)
  * Date/Time Formatting (`DD-MM-YYYY HH:MM:SS`)
  * Input Validation and Value Error Prevention

---

## Technologies Used

* **Python 3** (Object-Oriented Programming)
* **JSON Module** (Data persistence)
* **Datetime Module** (Timestamp tracking)
* **OS Module** (Directory management and file IO)
* **Sys Module** (System utilities)

---

## Project Structure

```text
Movie-Ticket-Booking-System/
│
├── movie_booking_system.py
├── movies.json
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

### View Movies

```text
==================================================================================================================================
Movie ID   Movie Name                     Genre        Show Time            Price          Available Seats Count
==================================================================================================================================
101        Avengers: Endgame              Action       18:00            Rs. 800.00                  12 / 12
102        Titanic                        Romance      21:00            Rs. 650.00                  10 / 12
==================================================================================================================================
```

### Visual Seat Grid Mapping & Selection

```text
              =====================================
                         SCREEN THIS WAY
              =====================================

  ROW A :    [A1]   [A2]   [A3]   [A4]
  ROW B :    [B1]   [B2]   [XX]   [B4]
  ROW C :    [C1]   [C2]   [C3]   [C4]

  Legend: [A1] = Available  |  [XX] = Already Booked

Enter the seat codes you want to book separated by comma (e.g. A1, A2)
Seat codes: A1, A2

2 seat(s) booked successfully for Avengers: Endgame!
Your Assigned Seats: A1, A2
```

### View My Booking

```text
===============================================================================================================================
Movie ID        Movie Name               Genre              Ticket Price              Seats Booked
===============================================================================================================================
101             Avengers: Endgame        Action             Rs. 800                       A1, A2
===============================================================================================================================
```

---

### Calculate Bill (With GST & Discount)

```text
=============================================== BILL DETAILS ===============================================
===============================================================================================================================
Movie ID        Movie Name               Genre              Ticket Price          Qty          Subtotal
===============================================================================================================================
101             Avengers: Endgame        Action               Rs. 800.00            2      Rs. 1,600.00
102             Titanic                  Romance              Rs. 650.00            2      Rs. 1,300.00
===============================================================================================================================
                                                                           Subtotal:       Rs. 2,900.00
                                                                           GST (5%):        +Rs. 145.00
===============================================================================================================================
                                                                        GRAND TOTAL:       Rs. 3,045.00
===============================================================================================================================
```

### Book Movie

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

### Receipt Format (.txt output)

```text
=====================================================================================
                               MOVIE BOOKING - RECEIPT
=====================================================================================
Receipt No        : 1001
Customer Name     : John
Phone             : 0312-4567890
Date & Time       : 04-08-2026 11:46:47
Payment Method    : Card
-------------------------------------------------------------------------------------
ID       Movie Name             Total Seats         Price           Subtotal
-------------------------------------------------------------------------------------
118      Titanic                     2            Rs. 650.00       Rs. 1,300.00
-------------------------------------------------------------------------------------
Seats Code: A2, A3
-------------------------------------------------------------------------------------
                                                           Subtotal:    Rs. 1,300.00
                                                     After Discount:    Rs. 1,300.00
                                                           GST (5%): +     Rs. 65.00
=====================================================================================
                                                     PAYMENT METHOD:            Card
                                                        GRAND TOTAL:    Rs. 1,365.00
=====================================================================================
```

---

## Concepts Covered

* **Object-Oriented Programming (OOP):** Class design, encapsulation, and class methods (`Movie`, `BookingCart`, `ReceiptGenerator`, `MovieBookingSystem`).
* **CRUD Operations:** Complete management of movie listings and customer bookings.
* **JSON Data Serialization:** Managing persistent state across multiple files (`movies.json`, `booking.json`, `booking_history.json`).
* **Financial Logic:** Auto calculation of volume discounts and GST.
* **Visual Representation:** Rendering a 2D matrix seating layout directly on the terminal.
* **Defensive Input Handling:** Strong input validation and exception catching across all CLI menus.

---

## Future Improvements

* Interactive Graphical User Interface (GUI using Tkinter)
* Integration with SQLite Database for larger datasets
* Advanced Analytics (Top Grossing Movies / Monthly Statistics Report)
* Discount Code and Promotional Voucher support

---

## Learning Outcomes

This project helped me practice and solidify key software engineering concepts:

* **Object-Oriented Programming (OOP):** Applied OOP principles to structure the application cleanly into modular components (`Movie`, `BookingCart`, `ReceiptGenerator`, `MovieBookingSystem`).
* **Persistent Data Management:** Learned to serialize and deserialize complex data structures across multiple JSON state files (`movies.json`, `booking.json`, `booking_history.json`).
* **Visual Seating Matrix:** Implemented dynamic 2D array representation for rendering interactive terminal-based seating grids and managing seat allocation logic.
* **Financial Data Calculations:** Developed accurate financial workflows for applying live subtotal calculations, tiered discount rates, and GST percentage calculations.
* **Formatted File I/O:** Built receipt generation modules that output structured, perfectly aligned `.txt` documents using Python string formatting techniques.
* **Defensive Programming & Input Validation:** Implemented strict error handling (`try-except` blocks) to protect against runtime crashes from invalid user inputs.

---

## Author

**Muhammad Abdullah Farooq**

GitHub: [https://github.com/osaid400](https://github.com/osaid400)