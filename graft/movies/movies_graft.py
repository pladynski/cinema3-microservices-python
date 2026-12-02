"""Graftcode contract of the Movie Service, hosted by Graftcode Gateway (gg) in its own process.

Same lookup as GET /movies/<movieid>, on the unchanged services/movies.py data (database/movies.json).
"""
from dataclasses import dataclass as _dataclass

# gg runs from the repo root (run-graft-servers.sh), so the existing services package is importable.
from services import movies as _movies  # existing Movie Service module and its JSON database


class _MovieNotFound(Exception):
    pass


@_dataclass
class MovieDto:
    id: str = ""
    title: str = ""
    rating: float = 0.0
    director: str = ""
    uri: str = ""


class MovieService:
    @staticmethod
    def get_movie(movieid: str) -> MovieDto:
        if movieid not in _movies.movies:
            raise _MovieNotFound("Movie '{}' not found.".format(movieid))
        movie = _movies.movies[movieid]
        return MovieDto(movie["id"], movie["title"], float(movie["rating"]), movie["director"],
                        "/movies/{}".format(movieid))
