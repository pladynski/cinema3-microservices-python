import unittest
from graft_pypi_cinema_user import GraftConfig
from graft_pypi_cinema_user.user import UserService

GraftConfig.host = "ws://127.0.0.1:5100/ws"
GraftConfig.stateless = True


class TestUserService(unittest.TestCase):
    def test_user_records(self):
        for username, expected in GOOD_RESPONSES.items():
            user = UserService.get_user(username)
            actual_reply = {"id": user.id, "name": user.name, "last_active": user.last_active}
            self.assertEqual(actual_reply, expected,
                             "Got {} user record but expected {}".format(
                                 actual_reply, expected
                             ))

    def test_user_not_found(self):
        """ Test get_user for a non-existent user"""
        invalid_user = "jim_the_duck_guy"
        with self.assertRaises(Exception):
            UserService.get_user(invalid_user)

GOOD_RESPONSES = {
  "chris_rivers" : {
    "id": "chris_rivers",
    "name": "Chris Rivers",
    "last_active":1360031010
  },
  "peter_curley" : {
    "id": "peter_curley",
    "name": "Peter Curley",
    "last_active": 1360031222
  },
  "garret_heaton" : {
    "id": "garret_heaton",
    "name": "Garret Heaton",
    "last_active": 1360031425
  },
  "michael_scott" : {
    "id": "michael_scott",
    "name": "Michael Scott",
    "last_active": 1360031625
  },
  "jim_halpert" : {
    "id": "jim_halpert",
    "name": "Jim Halpert",
    "last_active": 1360031325
  },
  "pam_beesly" : {
    "id": "pam_beesly",
    "name": "Pam Beesly",
    "last_active": 1360031225
  },
  "dwight_schrute" : {
    "id": "dwight_schrute",
    "name": "Dwight Schrute",
    "last_active": 1360031202
  }
}

if __name__ == "__main__":
    unittest.main()
