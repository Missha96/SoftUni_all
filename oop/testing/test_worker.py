import unittest


class Worker:

    def __init__(self, name, salary, energy):
        self.name = name
        self.salary = salary
        self.energy = energy
        self.money = 0

    def work(self):
        if self.energy <= 0:
            raise Exception('Not enough energy.')

        self.money += self.salary
        self.energy -= 1

    def rest(self):
        self.energy += 1

    def get_info(self):
        return f'{self.name} has saved {self.money} money.'


from unittest import TestCase, main
class WorkerTest(TestCase):
    def setUp(self) -> None:
        self.worker = Worker("Maria", 1000, 100)

    def test_init(self):
        self.assertEqual(self.worker.name, "Maria")
        self.assertEqual(self.worker.salary, 1000)
        self.assertEqual(self.worker.energy, 100)
        self.assertEqual(self.worker.money, 0)
        self.assertIsInstance(self.worker.name, str)
        self.assertIsInstance(self.worker.salary, int)
        self.assertIsInstance(self.worker.energy, int)
        self.assertIsInstance(self.worker.money, int)

    def test_work_energy_0(self):
        self.worker.energy = 0
        with self.assertRaises(Exception) as ex:
            self.worker.work()
        self.assertEqual("Not enough energy.", str(ex.exception))

    def test_work_energy_negative(self):
        self.worker.energy = -1
        with self.assertRaises(Exception) as ex:
            self.worker.work()
        self.assertEqual("Not enough energy.", str(ex.exception))

    def test_work_positive(self):
        self.worker.work()
        self.assertEqual(self.worker.energy, 99)
        self.assertEqual(self.worker.money, 1000)

    def test_rest(self):
        self.worker.rest()
        self.assertEqual(self.worker.energy, 101)

    def test_get_info(self):
        self.worker.get_info()
        self.assertEqual(self.worker.get_info(), "Maria has saved 0 money.")



if __name__ == '__main__':
    main()
