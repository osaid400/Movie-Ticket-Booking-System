# ============================================
# Models Module (Movie, Booking, User)
# Author: Muhammad Abdullah Farooq
# ============================================

import hashlib


class Movie:

    def __init__(self, movie_id, name, genre, show_time, ticket_price, available_seats=None):
        self.movie_id = movie_id
        self.name = name
        self.genre = genre
        self.show_time = show_time
        self.ticket_price = ticket_price
        self.all_seats = ["A1", "A2", "A3", "A4", "B1", "B2", "B3", "B4", "C1", "C2", "C3", "C4"]
        self.available_seats = available_seats if available_seats is not None else list(self.all_seats)

    def display_seat_grid(self):
        print("\n" + " " * 15 + "=====================================")
        print(" " * 15 + "         SCREEN THIS WAY             ")
        print(" " * 15 + "=====================================")
        
        rows = {}
        for seat in self.all_seats:
            row_letter = seat[0]
            if row_letter not in rows:
                rows[row_letter] = []
            
            if seat in self.available_seats:
                rows[row_letter].append(f"[{seat}]")
            else:
                rows[row_letter].append("[XX]")  # XX represents Booked Seat

        print()
        for row_letter, seats in rows.items():
            seats_str = "   ".join(seats)
            print(f"  ROW {row_letter} :    {seats_str}")
        print("\n  Legend: [A1] = Available  |  [XX] = Already Booked\n")

    def to_dict(self):
        return {
            "Movie ID": self.movie_id, 
            "Movie Name": self.name, 
            "Genre": self.genre,
            "Show Time": self.show_time, 
            "Ticket Price": self.ticket_price,
            "Available Seats": self.available_seats
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            movie_id=data.get("Movie ID"), 
            name=data.get("Movie Name"), 
            genre=data.get("Genre"), 
            show_time=data.get("Show Time"), 
            ticket_price=data.get("Ticket Price"), 
            available_seats=data.get("Available Seats")
        )


class Booking:

    def __init__(self, username, movie_id, movie_name, movie_genre, ticket_price, seat_numbers):
        self.username = username
        self.movie_id = movie_id
        self.movie_name = movie_name
        self.movie_genre = movie_genre
        self.ticket_price = ticket_price
        self.seat_numbers = seat_numbers

    def seats_booked_count(self):
        return len(self.seat_numbers)

    def subtotal(self):
        return self.ticket_price * self.seats_booked_count()

    def to_dict(self):
        return {
            "Username": self.username,
            "Movie ID": self.movie_id,
            "Movie Name": self.movie_name,
            "Movie Genre": self.movie_genre,
            "Ticket Price": self.ticket_price,
            "Seats Booked": self.seats_booked_count(),
            "Seat Numbers": self.seat_numbers
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            username=data.get("Username", "guest"),
            movie_id=data.get("Movie ID"),
            movie_name=data.get("Movie Name"),
            movie_genre=data.get("Movie Genre"),
            ticket_price=data.get("Ticket Price", 0.0),
            seat_numbers=data.get("Seat Numbers", [])
        )


class User:

    def __init__(self, username, password_hash, role):
        self.username = username
        self.password_hash = password_hash
        self.role = role

    def to_dict(self):
        return {
            "Username": self.username,
            "Password": self.password_hash,
            "Role": self.role
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            username=data.get("Username"),
            password_hash=data.get("Password"),
            role=data.get("Role", "Customer")
        )

    @staticmethod
    def hash_password(password):
        return hashlib.sha256(password.encode()).hexdigest()

