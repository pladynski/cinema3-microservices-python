# Cinema 3 - (Extremely Simplified) Example of Microservices in Python


Overview
========

Cinema 3 is an example project which demonstrates the use of microservices for a fictional movie theater. 
The Cinema 3 backend is powered by 4 microservices, all of which happen to be written in Python using 
Flask. For more information, you can refer to the blog post here: https://codeahoy.com/2016/07/10/writing-microservices-in-python-using-flask/

 * Movie Service: Provides information like movie ratings, title, etc.
 * Show Times Service: Provides show times information.
 * Booking Service: Provides booking information. 
 * Users Service: Provides movie suggestions for users by communicating with other services.

Requirements
===========

* Python 2.7 (Showtimes Service), Python 3 + [gg](https://www.graftcode.com) (Movie, Booking and User Services)
* Works on Linux, Windows, Mac OSX and (quite possibly) BSD.

Install
=======

The quick way is use the provided `make` file.

<code>
$ make install
</code>

Starting and Stopping Services
==============================

Graftcode Gateway is needed for the Movie and Booking services: `curl -fsSL grft.dev/get/gg | sh`.
`make launch` starts each of them with `gg` in its own process. Install the generated grafts
(`graft-pypi-cinema-movies`, `graft-pypi-cinema-bookings`) with the `pip install ...` commands that `gg` prints,
and run the User Service with Python 3 (`PYTHONPATH=. python services/user.py`).
To launch the services:

<code>
$ make launch
</code>

To stop the services: 

<code>
$ make shutdown
</code>


APIs and Documentation
======================

## Movie Service (gg port 5101)

Hosted by Graftcode Gateway (`services/movies/movies.py`). Public method (no REST routes any more):

    MovieService.get_movie(movieid: str) -> MovieDto   # id, title, rating, director, uri
    raises an error for an unknown movie id

## Showtimes Service (port 5002)

This service is used get a list of movies playing on a certain date.

To lookup all showtimes, hit: `http://127.0.0.1:5002/showtimes`


    GET /showtimes
    Returns a list of all showtimes by date.
    
    {
    "20151130": [
        "720d006c-3a57-4b6a-b18f-9b713b073f3c", 
        "a8034f44-aee4-44cf-b32c-74cf452aaaae", 
        "39ab85e5-5e8e-4dc5-afea-65dc368bd7ab"
    ], 
    ...... output truncated ...... 

To get movies playing on a certain date:

    GET /showtimes/20151201
    Returns all movies playing on the date.

    [
        "267eedb8-0f5d-42d5-8f43-72426b9fb3e6", 
        "7daf7208-be4d-4944-a3ae-c1c2f516f3e6", 
        "39ab85e5-5e8e-4dc5-afea-65dc368bd7ab", 
        "a8034f44-aee4-44cf-b32c-74cf452aaaae"
    ]

## Booking Service (gg port 5103)

Hosted by Graftcode Gateway (`services/bookings/bookings.py`). Public method (no REST routes any more):

    BookingService.get_bookings(username: str) -> list[BookingDto]   # date, movies; [] if none

## User Service (port 5000)

This service returns information about the users of Cinema 3 and also provides movie suggestions to the 
users. It communicates with other services to retrieve booking or movie information.

To get a list of all the users in the system, hit: `http://127.0.0.1:5000/users`

    GET /users
    Returns a list of all users in the database.
    
    {
        "chris_rivers": {
            "id": "chris_rivers", 
            "last_active": 1360031010, 
            "name": "Chris Rivers"
        }, 
        ...... output truncated ...... 

To lookup information about a user:

    GET /users/michael_scott
    {
        "id": "michael_scott", 
        "last_active": 1360031625, 
        "name": "Michael Scott"
    }
    
To get suggested movies for a user:

    GET /users/michael_scott/suggested

Graftcode version
=================

The Movie and Booking services no longer have Flask routes: their handlers are public methods that `gg` hosts
(ports 5101 and 5103, separate processes). The User Service calls them through the generated grafts
(`GraftConfig.host`, env `MOVIES_GRAFT_HOST` / `BOOKINGS_GRAFT_HOST`) instead of `requests`, and still serves REST on 5000.
Each service has a `pyproject.toml` next to its code because `gg` needs it to name the graft.
More: https://www.graftcode.com · https://docs.graftcode.com
Graftcode is free to use without an account. Only the Enterprise edition is paid.
