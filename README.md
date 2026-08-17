# Movie Ticket Booking System

A console-based Movie Ticket Booking System built with Python using Object-Oriented Programming (OOP) principles. This project demonstrates JSON file handling, admin & customer role management, dynamic seat allocation, visual cinema grid mapping, snacks/concessions add-ons, coupon & GST calculations, automated receipt generation, sales analytics, and menu-driven programming.

---

## Features

* **Admin Panel:**
  * Secure Admin Login (username & password, hashed with SHA-256)
  * View All Movies & Showtimes with Average Ratings
  * Add New Movie & Showtimes
  * Manage Showtimes (Add/Remove Time Slots per Movie)
  * Update Movie Details (Name, Price)
  * Remove Movie
  * View Full Booking History
  * Sales Report & Advanced Analytics (Genre-wise Revenue, Top Movies by Revenue)
  * Export Detailed Sales Report as CSV

* **Customer System:**
  * Quick Customer Login (auto-registers new usernames)
  * **View Movies:** Displays movie schedule, genre, showtimes, price, and average star rating
  * **Search Movie:** Search by Movie ID, Name (substring match), or Genre
  * **Visual Seat Selection:** Real-time visual seating layout grid (Rows A–E, 6 seats per row) with `[A1]` available and `[XX]` booked indicators
  * **Multi-Showtime Booking:** Book seats for any available showtime slot per movie
  * **Snacks & Concessions:** Add popcorn, drinks, nachos, or combo meals to a booking
  * **View My Booking:** Check current active cart items and seat assignments
  * **Update Booking:** Change a booked seat dynamically with instant grid updates
  * **Cancel Booking:** Remove bookings and automatically restore seats
  * **Rate & Review Movie:** Submit a star rating (1–5) and written comment per movie
  * **Calculate Bill & Checkout:** Itemized breakdown with Subtotal, Coupon Discounts, GST (5%), and Grand Total
  * **Coupon Support:** `WELCOME10` (10% off) and `FLAT500` (Rs. 500 flat off), both requiring a minimum subtotal
  * **Multiple Payment Methods:** Cash, Card, or Mobile Payment

* **Data & System Features:**
  * Persistent JSON Storage for Movies, Active Bookings, Booking History, and Users
  * Auto-generated Sequential Receipt Numbers (`receipt_1001.txt`)
  * Formatted `.txt` Receipt Generation saved to a dedicated `receipts/` folder
  * CSV Sales Report Export saved to a dedicated `reports/` folder
  * Date/Time Formatting (`DD-MM-YYYY HH:MM:SS`)
  * Input Validation and Exception Handling Across All Menus

---

## Technologies Used

* **Python 3** (Object-Oriented Programming)
* **JSON Module** (Data persistence)
* **CSV Module** (Sales report export)
* **Datetime Module** (Timestamp tracking)
* **Hashlib Module** (Password hashing)
* **OS Module** (Directory management and file IO)
* **Sys Module** (System utilities)

---

## Project Structure

```text
Movie-Ticket-Booking-System/
│
├── src/
│   ├── models.py       # Movie, Booking, and User classes
│   ├── manager.py       # MovieBookingSystem class - core logic, persistence, admin & customer flows
│   └── UI.py            # UserInterface class - main menu and role routing
├── data/
│   ├── movies.json            # Auto-created, stores movie & showtime data
│   ├── booking.json           # Auto-created, stores active (uncompleted) bookings
│   ├── booking_history.json   # Auto-created, stores completed checkout records
│   └── users.json              # Auto-created, stores admin & customer accounts
├── receipts/                  # Auto-created, stores generated .txt receipts
├── reports/                   # Auto-created, stores exported CSV sales reports
├── main.py                    # Entry point
├── .gitignore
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
python main.py
```

> **Default Admin Credentials:** Username: `admin` | Password: `12345` (auto-created on first run if no admin account exists)

---

## Example Outputs

### View Movies (Admin/Customer)

```text
=======================================================================================================================================
ID       Movie Name                   Genre           Showtimes                              Price        Avg Rating
=======================================================================================================================================
101      Inception                    Sci-Fi          03:00 PM, 06:00 PM, 09:00 PM        Rs. 850.00       4.5 ★
102      The Dark Knight              Action          04:00 PM, 08:00 PM                  Rs. 900.00       No Ratings
=======================================================================================================================================
```

### Visual Seat Grid Mapping & Selection

```text
=================== SEAT LAYOUT [06:00 PM] ===================
              [=== SCREEN THIS WAY ===]                  
-------------------------------------------------------
      1  2  3  4  5  6
-------------------------------------------------------
 A |  [A1] [A2] [A3] [ XX ] [A5] [A6] 
 B |  [B1] [ XX ] [B3] [B4] [B5] [B6] 
 C |  [C1] [C2] [C3] [C4] [C5] [C6] 
 D |  [D1] [D2] [D3] [D4] [D5] [D6] 
 E |  [E1] [E2] [E3] [E4] [E5] [E6] 
-------------------------------------------------------
[[XX]] = Booked Seat  |  [A1] = Available Seat
=========================================================

Enter seat codes separated by comma (e.g. A1, A2)
Seat codes: A1, A2

[Success] 2 seat(s) & snacks booked successfully for Inception (06:00 PM)!
```

### Book Movie with Snacks

```text
Would you like to add snacks/concessions? (y/n): y

--- SNACKS & CONCESSIONS MENU ---
1. Small Popcorn - Rs. 300.00
2. Large Popcorn - Rs. 500.00
3. Cold Drink - Rs. 200.00
4. Nachos & Cheese - Rs. 450.00
5. Combo Meal (Large Popcorn + 2 Drinks + Nachos) - Rs. 1,200.00
0. Done Selecting Snacks

Select snack option (0-5): 2
Enter quantity for Large Popcorn: 1
Added to cart!
```

### Calculate Bill & Checkout (With Coupon & GST)

```text
--- AVAILABLE COUPONS ---
• WELCOME10 : 10% Discount (Min Subtotal: Rs. 5,000)
• FLAT500   : Rs. 500 Flat Discount (Min Subtotal: Rs. 5,000)
Enter Coupon Code (or press Enter to skip): WELCOME10

Booking Summary & Bill:
==================================================================================================================
Movie ID   Movie Name               Showtime        Ticket Price          Seats       Subtotal
==================================================================================================================
101        Inception                06:00 PM        Rs. 850.00                2      Rs. 1,700.00
  ↳ Snacks Added:
     • Large Popcorn x 1 = Rs. 500.00
===================================================================================================================
                                                                          Subtotal:      Rs. 2,200.00
                                                            Coupon (WELCOME10 (10% OFF)):     -Rs. 220.00
                                                                    After Discount:      Rs. 1,980.00
                                                                          GST (5%):        +Rs. 99.00
====================================================================================================================
                                                                       GRAND TOTAL:      Rs. 2,079.00
====================================================================================================================

### Receipt Format (.txt output)

```text
============================================================================================
                          MOVIE BOOKING & CONCESSIONS - RECEIPT
=============================================================================================
Receipt No        : 1001
Customer Name     : Ali
Phone             : 0312-4567890
Date & Time       : 17-08-2026 14:22:10
Payment Method    : Card
----------------------------------------------------------------------------------------------
ID       Movie Name                  Showtime         Seats       Price        Subtotal
----------------------------------------------------------------------------------------------
101      Inception                   06:00 PM           2      Rs. 850.00     Rs. 1,700.00
   + Snack: Large Popcorn x 1 = Rs. 500.00
-----------------------------------------------------------------------------------------------
                                                            Subtotal:    Rs. 2,200.00
                                    Coupon Applied (WELCOME10 (10% OFF)): -Rs. 220.00
                                                            GST (5%): +   Rs. 99.00
==============================================================================================
                                                     PAYMENT METHOD:            Card
                                                        GRAND TOTAL:    Rs. 2,079.00
==============================================================================================
```

### Sales Report & Analytics (Admin)

```text
==============================================================================================================
                                      SALES REPORT & REVENUE ANALYTICS
==============================================================================================================
Total Transactions : 12
Total Gross Revenue: Rs. 24,850.00
--------------------------------------------------------------------------------------------------------------

---------------- GENRE-WISE REVENUE BREAKDOWN ----------------
  • Sci-Fi          : Rs. 9,500.00
  • Action          : Rs. 8,200.00
  • Romance         : Rs. 7,150.00

------------------ TOP MOVIES BY REVENUE ----------------------
  • Inception                 : Rs. 5,100.00
  • Avengers: Endgame         : Rs. 4,700.00

Do you want to export this detailed sales report as CSV? (y/n): y

[Success] Detailed sales report exported to 'reports/sales_report_20260817_142310.csv' inside reports/ folder.
```

---

## Concepts Covered

* **Object-Oriented Programming (OOP):** Class design, encapsulation, `@classmethod`, `@staticmethod`, and composition (`Movie`, `Booking`, `User`, `MovieBookingSystem`, `UserInterface`).
* **CRUD Operations:** Complete management of movie listings, active bookings, and user accounts.
* **JSON Data Serialization:** Managing persistent state across multiple files (`movies.json`, `booking.json`, `booking_history.json`, `users.json`).
* **Password Security:** Hashing admin/customer passwords with `hashlib` (SHA-256) instead of storing plain text.
* **Financial Logic:** Auto calculation of coupon discounts, GST, and itemized snack pricing.
* **Visual Representation:** Rendering a 2D matrix seating layout directly on the terminal.
* **File Handling:** Generating structured `.txt` receipts and exporting `.csv` sales reports.
* **Modules & Packages:** Multi-file project structure (`models.py`, `manager.py`, `UI.py`) imported via a `src` package.
* **Defensive Input Handling:** Strong input validation and exception catching across all CLI menus.

---

## Future Improvements

* Interactive Graphical User Interface (GUI using Tkinter)
* Integration with SQLite Database for larger datasets
* Monthly/Yearly Sales Statistics and Trend Reports
* Seat pricing tiers (e.g. Premium vs Standard seating)
* Email or SMS receipt delivery
* Admin ability to view/manage all customer accounts

---

## Learning Outcomes

This project helped me practice and solidify key software engineering concepts:

* **Object-Oriented Programming (OOP):** Applied OOP principles to structure the application cleanly into modular components (`Movie`, `Booking`, `User`, `MovieBookingSystem`, `UserInterface`) across separate files.
* **Persistent Data Management:** Learned to serialize and deserialize complex, related data structures across multiple JSON state files.
* **Visual Seating Matrix:** Implemented dynamic seat-grid rendering per showtime with real-time availability updates.
* **Financial Data Calculations:** Developed accurate financial workflows for coupon discounts, tiered snack pricing, and GST percentage calculations.
* **Formatted File I/O:** Built receipt generation and CSV export modules that output structured, aligned documents using Python string formatting.
* **Authentication Basics:** Implemented simple role-based login (Admin vs Customer) with hashed password storage.
* **Defensive Programming & Input Validation:** Implemented strict error handling (`try-except` blocks) to protect against runtime crashes from invalid user inputs.

---

## Author

**Muhammad Abdullah Farooq**

GitHub: [https://github.com/osaid400](https://github.com/osaid400)