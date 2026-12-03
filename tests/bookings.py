import unittest
from graft_pypi_cinema_bookings import GraftConfig
from graft_pypi_cinema_bookings.bookings import BookingService

GraftConfig.host = "ws://127.0.0.1:5103/ws"
GraftConfig.stateless = True


class TestBookingService(unittest.TestCase):
    def test_booking_records(self):
        """ Test /bookings/<username> for all known bookings"""
        for date, expected in GOOD_RESPONSES.items():
            actual_reply = {b.date: b.movies for b in BookingService.get_bookings(date)}

            self.assertEqual(len(actual_reply), len(expected),
                             "Got {} booking but expected {}".format(
                                 len(actual_reply), len(expected)
                             ))

            # Use set because the order doesn't matter
            self.assertEqual(set(actual_reply), set(expected),
                             "Got {} but expected {}".format(
                                 actual_reply, expected))

    def test_not_found(self):
        """ Test /showtimes/<date> for non-existent users"""
        invalid_user = "jim_the_duck_guy"
        actual_reply = BookingService.get_bookings(invalid_user)
        self.assertEqual(actual_reply, [],
                         "Got {} but expected no bookings".format(actual_reply))

GOOD_RESPONSES = {
  "chris_rivers": {
    "20151201": [
      "267eedb8-0f5d-42d5-8f43-72426b9fb3e6"
    ]
  },
  "garret_heaton": {
    "20151201": [
      "267eedb8-0f5d-42d5-8f43-72426b9fb3e6"
    ],
    "20151202": [
      "276c79ec-a26a-40a6-b3d3-fb242a5947b6"
    ]
  },
  "dwight_schrute": {
    "20151201": [
      "7daf7208-be4d-4944-a3ae-c1c2f516f3e6",
      "267eedb8-0f5d-42d5-8f43-72426b9fb3e6"
    ],
    "20151205": [
      "a8034f44-aee4-44cf-b32c-74cf452aaaae",
      "276c79ec-a26a-40a6-b3d3-fb242a5947b6"
    ]
  }
}

if __name__ == "__main__":
    unittest.main()
