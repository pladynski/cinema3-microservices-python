from services import root_dir
from dataclasses import dataclass
import json


with open("{}/database/showtimes.json".format(root_dir()), "r") as f:
    showtimes = json.load(f)


@dataclass
class ShowtimesDto:
    date: str = ""
    movies: list[str] = None  # class-level default: gg only sees dataclass fields that have one


class ShowtimesService:
    @staticmethod
    def get_showtimes(date: str) -> ShowtimesDto:
        """ Movies playing on a date. Raises KeyError if the date is unknown. """
        if date not in showtimes:
            raise KeyError("No showtimes were found for {}".format(date))
        return ShowtimesDto(date, list(showtimes[date]))
