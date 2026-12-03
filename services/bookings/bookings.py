from services import root_dir
from dataclasses import dataclass
import json


with open("{}/database/bookings.json".format(root_dir()), "r") as f:
    bookings = json.load(f)


@dataclass
class BookingDto:
    date: str = ""
    movies: list[str] = None  # class-level default: gg only sees dataclass fields that have one


class BookingService:
    @staticmethod
    def get_bookings(username: str) -> list[BookingDto]:
        """ Bookings of a user, one per date. Empty list if there are none. """
        return [BookingDto(date, movies)
                for date, movies in sorted(bookings.get(username, {}).items())]
