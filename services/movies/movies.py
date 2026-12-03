from services import root_dir
from dataclasses import dataclass
import json


with open("{}/database/movies.json".format(root_dir()), "r") as f:
    movies = json.load(f)


@dataclass
class MovieDto:
    id: str = ""
    title: str = ""
    rating: float = 0.0
    director: str = ""
    uri: str = ""


class MovieService:
    @staticmethod
    def get_movie(movieid: str) -> MovieDto:
        if movieid not in movies:
            raise KeyError("Movie '{}' not found.".format(movieid))

        result = movies[movieid]
        return MovieDto(result["id"], result["title"], float(result["rating"]),
                        result["director"], "/movies/{}".format(movieid))
