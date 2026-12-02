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

* Python 2.7
* Works on Linux, Windows, Mac OSX and (quite possibly) BSD.

Install
=======

The quick way is use the provided `make` file.

<code>
$ make install
</code>

Starting and Stopping Services
==============================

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

## Movie Service (port 5001)

This service is used to get information about a movie. It provides the movie title, rating on a 1-10 scale, 
director and other information.

To lookup all movies in the database, hit: `http://127.0.0.1:5001/movies`


    GET /movies
    Returns a list of all movies.
    
    {
        "267eedb8-0f5d-42d5-8f43-72426b9fb3e6": {
            "director": "Ryan Coogler", 
            "id": "267eedb8-0f5d-42d5-8f43-72426b9fb3e6", 
            "rating": 8.8, 
            "title": "Creed"
    }, 
    ...... output truncated ...... 

To lookup a movie by its `id`:

    GET /movies/7daf7208-be4d-4944-a3ae-c1c2f516f3e6
    Returns the specified movie.
    
    {
        "director": "Paul McGuigan", 
        "id": "7daf7208-be4d-4944-a3ae-c1c2f516f3e6", 
        "rating": 6.4, 
        "title": "Victor Frankenstein", 
        "uri": "/movies/7daf7208-be4d-4944-a3ae-c1c2f516f3e6"
    }
    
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

## Booking Service (port 5003)

Used to lookup booking information for users.

To get all bookings by all users in the system, hit: `http://127.0.0.1:5003/bookings`

    GET /bookings
    Returns a list of booking information for all bookings in the database.
    
    {
        "chris_rivers": {
            "20151201": [
                "267eedb8-0f5d-42d5-8f43-72426b9fb3e6"
            ]
        }, 
        ...... output truncated ...... 
        
To lookup booking information for a user:

    GET /bookings/dwight_schrute
    
        {
            "20151201": [
                "7daf7208-be4d-4944-a3ae-c1c2f516f3e6", 
                "267eedb8-0f5d-42d5-8f43-72426b9fb3e6"
            ], 
            "20151205": [
                "a8034f44-aee4-44cf-b32c-74cf452aaaae", 
                "276c79ec-a26a-40a6-b3d3-fb242a5947b6"
            ]
        }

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

This fork replaces the two REST calls made by the **User Service** (`requests.get("http://127.0.0.1:5003/bookings/...")` and `requests.get("http://127.0.0.1:5001/movies/...")`) with [Graftcode](https://www.graftcode.com).
The topology is unchanged: the User, Booking and Movie services are still separate processes on localhost, and the booking and movie data stay in `database/bookings.json` and `database/movies.json`, loaded by the unchanged `services/bookings.py` and `services/movies.py`.
The Booking and Movie services are now also hosted by **Graftcode Gateway (`gg`)**, each in its own process (`ws://127.0.0.1:5103/ws` and `ws://127.0.0.1:5101/ws`, next to the original REST ports 5003 and 5001).
`services/user.py` calls them through **grafts**, the PyPI packages `graft-pypi-cinema-bookings` and `graft-pypi-cinema-movies` that `gg` generated from the services' public methods. It no longer builds URLs or parses JSON; it makes typed method calls.

### What changed

| Side | File | Change |
| --- | --- | --- |
| Producer (Booking Service) | `graft/bookings/bookings_graft.py` (new) | Public `BookingService.get_bookings(username: str) -> list[BookingDto]` (`BookingDto`: `date`, `movies`). It reads the **unchanged** `services.bookings.bookings` data. An empty list means "no bookings", the case where REST returned 404. |
| Producer (Movie Service) | `graft/movies/movies_graft.py` (new) | Public `MovieService.get_movie(movieid: str) -> MovieDto` (`id`, `title`, `rating`, `director`, `uri`). It reads the **unchanged** `services.movies.movies` data and builds the same `uri` as `GET /movies/<id>`. |
| Producers | `graft/*/pyproject.toml`, `run-graft-servers.sh` (new) | Module definitions for `gg` and a start script: `./run-graft-servers.sh movies` / `./run-graft-servers.sh bookings`. |
| Consumer (User Service) | `services/user.py` | `user_bookings()` calls `BookingService.get_bookings(username)` and `MovieService.get_movie(movieid)` instead of `requests.get(...)` + `.json()`. Hosts are set with `GraftConfig.host` (env `BOOKINGS_GRAFT_HOST` / `MOVIES_GRAFT_HOST`), stateless mode. A connection failure (`WebSocketException`) still becomes `503 ServiceUnavailable`, as `requests.exceptions.ConnectionError` did. `iteritems()` became a loop over the returned list (the generated graft needs Python 3). |
| Repo | `.gitignore` | Ignores the `gg` runtime cache `.graftcode/`. |

Not changed: `services/movies.py`, `services/bookings.py`, `services/showtimes.py`, `services/__init__.py`, the JSON databases, `tests/`, `setup.py` and `makefile`. The REST APIs still work as before.

### Measured diff (vs upstream `c9d4770`, `git diff --numstat`)

| Scope | Files | Added | Removed |
| --- | --- | --- | --- |
| Consumer `services/user.py` (REST client glue → graft calls) | 1 | 21 | 13 |
| Producers `graft/bookings/bookings_graft.py` + `graft/movies/movies_graft.py` (new) | 2 | 53 | 0 |
| Code only (`.py`) | 3 | 74 | 13 |
| `pyproject.toml` ×2 + `run-graft-servers.sh` + `.gitignore` | 4 | 27 | 1 |
| Everything except this README section | 7 | 101 | 14 |
| Everything, incl. this README section | 8 | 181 | 14 |

In `user.py`, 11 of the added lines are the graft imports and host configuration; the rest replace the two `requests.get` calls and the JSON handling one for one.

### How to run it (tested with gg 1.5.1, CPython 3.12.16, Flask 3.1.3)

```bash
# Graftcode Gateway: curl -fsSL grft.dev/get/gg | sh
pip install flask

# 1) Movie Service and Booking Service hosted by gg, each in its own process
./run-graft-servers.sh movies      # ws://127.0.0.1:5101/ws
./run-graft-servers.sh bookings    # ws://127.0.0.1:5103/ws
#    If gg cannot find libpython, set HYPERTUBE_PYTHON_RUNTIME_PATH=/path/to/libpython3.12.so
#    and PYTHONPATH=<site-packages with Flask>.

# 2) Install the generated grafts. Copy the exact commands gg prints, e.g.
#    pip install --extra-index-url https://grft.dev/simple/<GUID>__free graft-pypi-cinema-movies==1.0.0
#    pip install --extra-index-url https://grft.dev/simple/<GUID>__free graft-pypi-cinema-bookings==1.0.0
#    (Without --projectKey the <GUID> changes on every gg start. An installed graft keeps working
#    across restarts as long as the public methods stay the same.)

# 3) User Service (port 5000), as before
PYTHONPATH=. python services/user.py

curl http://127.0.0.1:5000/users/dwight_schrute/bookings   # 200, bookings with movie titles and ratings
curl http://127.0.0.1:5000/users/michael_scott/bookings    # 404 No bookings were found for michael_scott
```

The original REST services (`make launch`, Python 2.7) still run unchanged. The User Service now needs Python 3, because the generated graft is a Python 3 package.

### Smoke test (2026-12-02, 09:12:17–09:13:34 WET, from a fresh clone)

| Run | Processes | Result |
| --- | --- | --- |
| A. Upstream `c9d4770` (Python 2.7.15, Flask 1.0, requests 2.20.0) | user :5000 pids 654468/654489, movies :5001 654460/654481, showtimes :5002, bookings :5003 654466/654479 (Flask debug reloader parent + child) | `dwight_schrute`, `garret_heaton`, `chris_rivers` → 200 with titles/ratings; `michael_scott` → 404 "No bookings were found"; `nobody` → 404 "User 'nobody' not found."; movies REST stopped → 503 "The Movie service is unavailable." Bookings REST log had 5 GETs, movies REST log 7. |
| B. This fork (Graftcode) | **movies gg pid 654629** :5101, **bookings gg pid 654704** :5103, **user pids 655126/655279** :5000; nothing listening on 5001/5003 | Grafts installed into a fresh venv from the commands printed by these `gg` runs. The same 5 requests returned the same status codes and the same JSON bodies as A (404 HTML pages compared by message text, because newer Werkzeug escapes `'` as `&#39;`). The only TCP client of both gg ports was user pid 655279. `user.py` contains no `requests` call or URL. |
| C. Backend down / restart | bookings gg 654704 killed, then restarted (pid 655394); movies gg 654629 killed, then restarted (pid 655510) | Bookings gg down → 503 "The Bookings service is unavailable."; after restart → 200. Movies gg down → 503 "The Movie service is unavailable."; after restart → 200. Same user process throughout; no silent fallback. |
| D. Upstream `tests/user.py` (unchanged, Python 2.7) against the fork's User Service | | `Ran 2 tests ... OK` |

### Links

- Graftcode: https://www.graftcode.com
- REST vs. Graftcode: https://www.graftcode.com/compare/rest
- Docs: https://docs.graftcode.com
- Expose a Python backend: https://github.com/grft-dev/graftcode-quick-start-guide/blob/main/2-expose-backend/python.md
- Connect Python microservices: https://github.com/grft-dev/graftcode-quick-start-guide/blob/main/3-connect-microservices/python.md
- AI-assistant rules used for this conversion: https://github.com/grft-dev/graftcode

Graftcode is free to use without an account. Only the Enterprise edition is paid.
