"""Graftcode contract of the Booking Service, hosted by Graftcode Gateway (gg) in its own process.

Same lookup as GET /bookings/<username>, on the unchanged services/bookings.py data (database/bookings.json).
"""
from dataclasses import dataclass as _dataclass

# gg runs from the repo root (run-graft-servers.sh), so the existing services package is importable.
from services import bookings as _bookings  # existing Booking Service module and its JSON database


@_dataclass
class BookingDto:
    date: str = ""
    movies: list[str] = None  # set per booking; a class-level default lets gg see the field


class BookingService:
    @staticmethod
    def get_bookings(username: str) -> list[BookingDto]:
        """Bookings of a user, one entry per date. Empty list = no bookings (REST returned 404)."""
        return [BookingDto(date, list(movies))
                for date, movies in sorted(_bookings.bookings.get(username, {}).items())]
