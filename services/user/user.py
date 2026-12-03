from services import root_dir
from dataclasses import dataclass
import json
import os
from websockets.exceptions import WebSocketException
from graft_pypi_cinema_bookings import GraftConfig as BookingsGraftConfig
from graft_pypi_cinema_bookings.bookings import BookingService
from graft_pypi_cinema_movies import GraftConfig as MoviesGraftConfig
from graft_pypi_cinema_movies.movies import MovieService

BookingsGraftConfig.host = os.environ.get("BOOKINGS_GRAFT_HOST", "ws://127.0.0.1:5103/ws")
BookingsGraftConfig.stateless = True
MoviesGraftConfig.host = os.environ.get("MOVIES_GRAFT_HOST", "ws://127.0.0.1:5101/ws")
MoviesGraftConfig.stateless = True


with open("{}/database/users.json".format(root_dir()), "r") as f:
    users = json.load(f)


@dataclass
class UserDto:
    id: str = ""
    name: str = ""
    last_active: int = 0


@dataclass
class BookedMovieDto:
    title: str = ""
    rating: float = 0.0
    uri: str = ""


@dataclass
class UserBookingDto:
    date: str = ""
    movies: list[BookedMovieDto] = None


class UserService:
    @staticmethod
    def get_user(username: str) -> UserDto:
        if username not in users:
            raise KeyError("User '{}' not found.".format(username))
        record = users[username]
        return UserDto(record["id"], record["name"], int(record["last_active"]))

    @staticmethod
    def get_user_bookings(username: str) -> list[UserBookingDto]:
        """ Bookings of a user, with title/rating/uri from the Movie Service. """
        if username not in users:
            raise KeyError("User '{}' not found.".format(username))

        try:
            users_bookings = BookingService.get_bookings(username)
        except WebSocketException as exc:
            raise ConnectionError("The Bookings service is unavailable.") from exc

        if not users_bookings:
            raise KeyError("No bookings were found for {}".format(username))

        result = []
        for booking in users_bookings:
            items = []
            for movieid in booking.movies:
                try:
                    movie = MovieService.get_movie(movieid)
                except WebSocketException as exc:
                    raise ConnectionError("The Movie service is unavailable.") from exc
                items.append(BookedMovieDto(movie.title, movie.rating, movie.uri))
            result.append(UserBookingDto(booking.date, items))
        return result
