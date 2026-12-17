import unittest
from datetime import date, timedelta

from verificar_cupo import check


def request(**changes):
    return {"as_of": "2026-12-17", "due": "2027-03-20", "dress_capacity": 6,
            "skip_fridays": ["2026-12-25", "2027-01-01"], "coverage_complete": True,
            "occupied": [], **changes}


def occupy(finish, n):
    return [{"key": f"{finish}-{pos}", "finish": finish, "position": pos}
            for pos in range(1, n + 1)]


class CapacityTests(unittest.TestCase):
    def test_latest_friday_with_margin(self):
        result = check(request(occupied=occupy("2027-03-12", 5)))
        self.assertEqual(result["suggestion"], {"finish": "2027-03-12", "position": 6,
                                                "margin_days": 8, "occupied": 5})
        self.assertNotIn("2027-03-19", [w["finish"] for w in result["weeks"]])

    def test_full_window_and_later_free_slots(self):
        first = date(2027, 1, 8)
        occupied = [x for week in range(10)
                    for x in occupy((first + timedelta(weeks=week)).isoformat(), 6)]
        self.assertEqual(check(request(occupied=occupied))["status"], "sin_cupo_directo")
        self.assertEqual(check(request(occupied=occupied, dress_capacity=7))["suggestion"]["position"], 7)

    def test_earlier_position_when_latest_friday_is_full(self):
        result = check(request(occupied=occupy("2027-03-12", 6)))
        self.assertEqual(result["suggestion"]["finish"], "2027-03-05")

    def test_closed_friday_is_not_an_option(self):
        result = check(request(skip_fridays=["2027-03-12"]))
        self.assertEqual(result["suggestion"]["finish"], "2027-03-05")
        self.assertEqual(result["weeks"][-1]["free"], 0)

    def test_partial_read_or_conflicting_position_has_no_suggestion(self):
        duplicate_slot = occupy("2027-03-12", 1) + [
            {"key": "different", "finish": "2027-03-12", "position": 1},
        ]
        for config in (request(coverage_complete=False), request(occupied=duplicate_slot)):
            with self.subTest(config=config):
                self.assertEqual(check(config)["status"], "no_verificable")

    def test_optional_current_week_and_empty_window(self):
        config = request(as_of="2027-03-10", due="2027-03-20")
        self.assertEqual(check(config)["weeks"], [])
        self.assertEqual(check({**config, "include_current_week": True})["suggestion"]["finish"],
                         "2027-03-12")


if __name__ == "__main__":
    unittest.main()
