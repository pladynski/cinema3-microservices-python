# Cinema 3 - (Extremely Simplified) Example of Microservices in Python


Overview
========

Cinema 3 is an example project which demonstrates the use of microservices for a fictional movie theater. 
The Cinema 3 backend is powered by 4 microservices, all of which happen to be written in Python and
hosted by [Graftcode](https://www.graftcode.com) Gateway (`gg`). The original write-up of this sample
(REST + Flask) is here: https://codeahoy.com/2016/07/10/writing-microservices-in-python-using-flask/

 * Movie Service: Provides information like movie ratings, title, etc.
 * Show Times Service: Provides show times information.
 * Booking Service: Provides booking information. 
 * Users Service: Provides movie suggestions for users by communicating with other services.

Requirements
===========

* Python 3 + [Graftcode Gateway](https://www.graftcode.com) (`gg`)
* Works on Linux, Windows, Mac OSX and (quite possibly) BSD.

Install
=======

The quick way is use the provided `make` file.

<code>
$ make install
</code>

Starting and Stopping Services
==============================

Install Graftcode Gateway with `curl -fsSL grft.dev/get/gg | sh`.
`make launch` starts all four services with `gg`, each in its own process (movies :5101, showtimes :5102,
bookings :5103, user :5100). Start them a few seconds apart so they do not race on `.graftcode/Binaries.zip`.
If gg cannot find libpython, set `HYPERTUBE_PYTHON_RUNTIME_PATH` to your `libpython3.x.so`.
Install the generated grafts with the `pip install ...` commands that each `gg` prints
(`graft-pypi-cinema-movies`, `graft-pypi-cinema-showtimes`, `graft-pypi-cinema-bookings`, `graft-pypi-cinema-user`).
The User Service calls Movie and Booking through those grafts (`MOVIES_GRAFT_HOST` / `BOOKINGS_GRAFT_HOST`).
Install the movie and booking grafts *before* starting the User `gg`, so the User module can import them.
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

## Showtimes Service (gg port 5102)

Hosted by Graftcode Gateway (`services/showtimes/showtimes.py`). Public method (no REST routes any more):

    ShowtimesService.get_showtimes(date: str) -> ShowtimesDto   # date, movies
    raises an error for an unknown date

## Booking Service (gg port 5103)

Hosted by Graftcode Gateway (`services/bookings/bookings.py`). Public method (no REST routes any more):

    BookingService.get_bookings(username: str) -> list[BookingDto]   # date, movies; [] if none

## User Service (gg port 5100)

Hosted by Graftcode Gateway (`services/user/user.py`). Public methods (no REST routes any more).
Looks up users in `database/users.json` and calls the Movie and Booking services through generated grafts:

    UserService.get_user(username: str) -> UserDto   # id, name, last_active
    UserService.get_user_bookings(username: str) -> list[UserBookingDto]
        # date + list of {title, rating, uri}; raises if the user is unknown or has no bookings
        # raises ConnectionError if the Booking or Movie service is down

Graftcode version
=================

There is no Flask and no REST left: each of the four services is a set of public methods hosted by `gg`
in its own process (user :5100, movies :5101, showtimes :5102, bookings :5103). Each service directory has
its own `pyproject.toml`, because `gg` 1.5.1 can only take the package name from a canonical pyproject
in the module directory (two services cannot share one folder with two toml files).
More: https://www.graftcode.com · https://docs.graftcode.com
Graftcode is free to use without an account. Only the Enterprise edition is paid.
