#!/bin/bash
# Hosts the Movie Service (ws://localhost:5101/ws) and the Booking Service (ws://localhost:5103/ws)
# with Graftcode Gateway (gg), each in its own process, like the original ports 5001 and 5003.
# Needs gg (curl -fsSL grft.dev/get/gg | sh) and a Python 3 with Flask. If gg cannot find libpython,
# set HYPERTUBE_PYTHON_RUNTIME_PATH=/path/to/libpython3.x.so (and PYTHONPATH to your site-packages).
cd "$(dirname "$0")"
case "$1" in
  movies)   exec gg --runtime python --modules ./graft/movies/ --port 5101 --httpPort 5111 ;;
  bookings) exec gg --runtime python --modules ./graft/bookings/ --port 5103 --httpPort 5113 ;;
  *) echo "usage: $0 movies|bookings" >&2; exit 1 ;;
esac
