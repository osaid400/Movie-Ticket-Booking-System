# ============================================
# Movie Booking Models Module
# Author: Muhammad Abdullah Farooq
# ============================================

import hashlib

class Movie:

    def __init__(self, movie_id, name, genre, showtimes=None, ticket_price=0.0, reviews=None):
        self.movie_id = movie_id
        self.name = name
        self.genre = genre
        self.ticket_price = float(ticket_price)
        
        if showtimes:
            if isinstance(showtimes, list):
                # Convert legacy list of showtimes into dict with full seats
                self.showtimes = {st: self._generate_seats() for st in showtimes}
            elif isinstance(showtimes, dict):
                self.showtimes = showtimes
        else:
            self.showtimes = {"06:00 PM": self._generate_seats()}

        self.reviews = reviews if reviews else [] # List of dicts: {"username": ..., "rating": ..., "comment": ...}

    def _generate_seats(self):
        seats = []
        rows = ['A', 'B', 'C', 'D', 'E']
        cols = 6
        for row in rows:
            for col in range(1, cols + 1):
                seats.append(f"{row}{col}")
        return seats

    def display_seat_grid(self, showtime):
        if showtime not in self.showtimes:
            print("Invalid showtime!")
            return
        
        available = self.showtimes[showtime]
        rows = ['A', 'B', 'C', 'D', 'E']
        cols = 6

        print(f"\n=================== SEAT LAYOUT [{showtime}] ===================")
        print("                 [=== SCREEN THIS WAY ===]                  ")
        print("-" * 55)
        print("      " + "  ".join([f"{c}" for c in range(1, cols + 1)]))
        print("-" * 55)

        for row in rows:
            row_display = f" {row} |  "
            for col in range(1, cols + 1):
                seat_code = f"{row}{col}"
                if seat_code in available:
                    row_display += f"[{seat_code}] "
                else:
                    r_str = f"X{col}" if col>9 else f" X{col}"
                    row_display +="[ XX ] "
            print(row_display)
        print("-" * 55)
        print("[[XX]] = Booked Seat  |  [A1] = Available Seat")
        print("=========================================================")

    def to_dict(self):
        return {
            "movie_id": self.movie_id,
            "name": self.name,
            "genre": self.genre,
            "ticket_price": self.ticket_price,
            "showtimes": self.showtimes,
            "reviews": self.reviews
        }

    @classmethod
    def from_dict(cls, data):
        if not isinstance(data, dict):
            return None
        return cls(
            movie_id=data.get("movie_id"),
            name=data.get("name"),
            genre=data.get("genre"),
            showtimes=data.get("showtimes"),
            ticket_price=data.get("ticket_price"),
            reviews=data.get("reviews", [])
        )


class Booking:
    def __init__(self, username, movie_id, movie_name, movie_genre, showtime, ticket_price, seat_numbers, snacks=None):
        self.username = username
        self.movie_id = movie_id
        self.movie_name = movie_name
        self.movie_genre = movie_genre
        self.showtime = showtime
        self.ticket_price = float(ticket_price)
        self.seat_numbers = seat_numbers if seat_numbers else []
        self.snacks = snacks if snacks else [] 

    def seats_booked_count(self):
        return len(self.seat_numbers)

    def tickets_subtotal(self):
        return self.seats_booked_count() * self.ticket_price

    def snacks_subtotal(self):
        return sum(s.get("price", 0) * s.get("qty", 1) for s in self.snacks)

    def subtotal(self):
        return self.tickets_subtotal() + self.snacks_subtotal()

    def to_dict(self):
        return {
            "username": self.username,
            "movie_id": self.movie_id,
            "movie_name": self.movie_name,
            "movie_genre": self.movie_genre,
            "showtime": self.showtime,
            "ticket_price": self.ticket_price,
            "seat_numbers": self.seat_numbers,
            "snacks": self.snacks
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            username=data.get("username"),
            movie_id=data.get("movie_id"),
            movie_name=data.get("movie_name"),
            movie_genre=data.get("movie_genre"),
            showtime=data.get("showtime"),
            ticket_price=data.get("ticket_price"),
            seat_numbers=data.get("seat_numbers"),
            snacks=data.get("snacks", [])
        )


class User:
    def __init__(self, username, password_hash, role="Customer"):
        self.username = username
        self.password_hash = password_hash
        self.role = role

    @staticmethod
    def hash_password(password):
        return hashlib.sha256(password.encode()).hexdigest()

    def to_dict(self):
        return {
            "username": self.username,
            "password_hash": self.password_hash,
            "role": self.role
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            username=data.get("username"),
            password_hash=data.get("password_hash"),
            role=data.get("role", "Customer")
        )

