from collections import deque
from unittest import TestCase, main

from project.railway_station import RailwayStation


class RailwayStationTest(TestCase):
    def setUp(self) -> None:
        self.r = RailwayStation("Test RailwayStation")
    def test_init(self):
        self.assertEqual("Test RailwayStation", self.r.name)
        self.assertEqual(deque(), self.r.arrival_trains)
        self.assertEqual(deque(), self.r.departure_trains)

    def test_len_name_equal(self):
        with self.assertRaises(ValueError) as ex:
            self.r.name = "aaa"
        self.assertEqual("Name should be more than 3 symbols!", str(ex.exception))

    def test_len_name_shorter(self):
        with self.assertRaises(ValueError) as ex:
            self.r.name = "a"
        self.assertEqual("Name should be more than 3 symbols!", str(ex.exception))

    def test_new_arrival_on_board(self):
        self.r.new_arrival_on_board("info")
        self.assertEqual(self.r.arrival_trains[0], "info")

    def test_train_has_arrived_other_trains_before(self):
        self.r.new_arrival_on_board("train1")
        self.r.new_arrival_on_board("train2")
        result = self.r.train_has_arrived("train2")
        self.assertEqual('There are other trains to arrive before train2.', result)

    def test_train_has_arrived_success(self):
        self.r.new_arrival_on_board("train1")
        result = self.r.train_has_arrived("train1")
        self.assertEqual("train1 is on the platform and will leave in 5 minutes.", result)

    def test_train_has_left_success(self):
        self.r.new_arrival_on_board("train1")
        self.r.train_has_arrived("train1")

        result = self.r.train_has_left("train1")

        self.assertTrue(result)
        self.assertEqual(deque(), self.r.departure_trains)

    def test_train_not_has_left(self):
        self.r.new_arrival_on_board("train1")
        self.r.train_has_arrived("train1")

        result = self.r.train_has_left("train2")

        self.assertFalse(result)
        self.assertEqual(deque(["train1"]), self.r.departure_trains)




if __name__ == '__main__':
    main()