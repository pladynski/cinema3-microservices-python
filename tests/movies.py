import unittest
from graft_pypi_cinema_movies import GraftConfig
from graft_pypi_cinema_movies.movies import MovieService

GraftConfig.host = "ws://127.0.0.1:5101/ws"
GraftConfig.stateless = True


class TestMoviesService(unittest.TestCase):
    def test_all_movie_records(self):
        """ Test /movies/<movieid> for all known movies"""
        for movieid, expected in GOOD_RESPONSES.items():
            expected['uri'] = "/movies/{}".format(movieid)
            movie = MovieService.get_movie(movieid)
            actual_reply = {"id": movie.id, "title": movie.title, "rating": movie.rating,
                            "director": movie.director, "uri": movie.uri}
            self.assertEqual(set(actual_reply.items()), set(expected.items()))

    def test_not_found(self):
        invalid_movie_id = "b18f"
        with self.assertRaises(Exception):
            MovieService.get_movie(invalid_movie_id)


GOOD_RESPONSES = {
  "720d006c-3a57-4b6a-b18f-9b713b073f3c": {
    "title": "The Good Dinosaur",
    "rating": 7.4,
    "director": "Peter Sohn",
    "id": "720d006c-3a57-4b6a-b18f-9b713b073f3c"
  },
  "a8034f44-aee4-44cf-b32c-74cf452aaaae": {
    "title": "The Martian",
    "rating": 8.2,
    "director": "Ridley Scott",
    "id": "a8034f44-aee4-44cf-b32c-74cf452aaaae"
  },
  "96798c08-d19b-4986-a05d-7da856efb697": {
    "title": "The Night Before",
    "rating": 7.4,
    "director": "Jonathan Levine",
    "id": "96798c08-d19b-4986-a05d-7da856efb697"
  },
  "267eedb8-0f5d-42d5-8f43-72426b9fb3e6": {
    "title": "Creed",
    "rating": 8.8,
    "director": "Ryan Coogler",
    "id": "267eedb8-0f5d-42d5-8f43-72426b9fb3e6"
  },
  "7daf7208-be4d-4944-a3ae-c1c2f516f3e6": {
    "title": "Victor Frankenstein",
    "rating": 6.4,
    "director": "Paul McGuigan",
    "id": "7daf7208-be4d-4944-a3ae-c1c2f516f3e6"
  },
  "276c79ec-a26a-40a6-b3d3-fb242a5947b6": {
    "title": "The Danish Girl",
    "rating": 5.3,
    "director": "Tom Hooper",
    "id": "276c79ec-a26a-40a6-b3d3-fb242a5947b6"
  },
  "39ab85e5-5e8e-4dc5-afea-65dc368bd7ab": {
    "title": "Spectre",
    "rating": 7.1,
    "director": "Sam Mendes",
    "id": "39ab85e5-5e8e-4dc5-afea-65dc368bd7ab"
  }
}

if __name__ == "__main__":
    unittest.main()
