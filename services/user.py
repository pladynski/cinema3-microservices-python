from services import root_dir, nice_json
from flask import Flask
from werkzeug.exceptions import NotFound, ServiceUnavailable
import json
import os
from websockets.exceptions import WebSocketException
from graft_pypi_cinema_bookings import GraftConfig as BookingsGraftConfig
from graft_pypi_cinema_bookings.bookings_graft import BookingService
from graft_pypi_cinema_movies import GraftConfig as MoviesGraftConfig
from graft_pypi_cinema_movies.movies_graft import MovieService

BookingsGraftConfig.host = os.environ.get("BOOKINGS_GRAFT_HOST", "ws://127.0.0.1:5103/ws")
BookingsGraftConfig.stateless = True
MoviesGraftConfig.host = os.environ.get("MOVIES_GRAFT_HOST", "ws://127.0.0.1:5101/ws")
MoviesGraftConfig.stateless = True


app = Flask(__name__)

with open("{}/database/users.json".format(root_dir()), "r") as f:
    users = json.load(f)


@app.route("/", methods=['GET'])
def hello():
    return nice_json({
        "uri": "/",
        "subresource_uris": {
            "users": "/users",
            "user": "/users/<username>",
            "bookings": "/users/<username>/bookings",
            "suggested": "/users/<username>/suggested"
        }
    })


@app.route("/users", methods=['GET'])
def users_list():
    return nice_json(users)


@app.route("/users/<username>", methods=['GET'])
def user_record(username):
    if username not in users:
        raise NotFound

    return nice_json(users[username])


@app.route("/users/<username>/bookings", methods=['GET'])
def user_bookings(username):
    """
    Gets booking information from the 'Bookings Service' for the user, and
     movie ratings etc. from the 'Movie Service' and returns a list.
    :param username:
    :return: List of Users bookings
    """
    if username not in users:
        raise NotFound("User '{}' not found.".format(username))

    try:
        users_bookings = BookingService.get_bookings(username)
    except WebSocketException:
        raise ServiceUnavailable("The Bookings service is unavailable.")

    if not users_bookings:
        raise NotFound("No bookings were found for {}".format(username))

    # For each booking, get the rating and the movie title
    result = {}
    for booking in users_bookings:
        date, movies = booking.date, booking.movies
        result[date] = []
        for movieid in movies:
            try:
                movies_resp = MovieService.get_movie(movieid)
            except WebSocketException:
                raise ServiceUnavailable("The Movie service is unavailable.")
            result[date].append({
                "title": movies_resp.title,
                "rating": movies_resp.rating,
                "uri": movies_resp.uri
            })

    return nice_json(result)


@app.route("/users/<username>/suggested", methods=['GET'])
def user_suggested(username):
    """
    Returns movie suggestions. The algorithm returns a list of 3 top ranked
    movies that the user has not yet booked.
    :param username:
    :return: Suggested movies
    """
    raise NotImplementedError()


if __name__ == "__main__":
    app.run(port=5000, debug=True)
