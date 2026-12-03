class Car:
    def __init__(self, make, model, fuel_consumption, fuel_capacity):
        self.make = make
        self.model = model
        self.fuel_consumption = fuel_consumption
        self.fuel_capacity = fuel_capacity
        self.fuel_amount = 0

    @property
    def make(self):
        return self.__make

    @make.setter
    def make(self, new_value):
        if not new_value:
            raise Exception("Make cannot be null or empty!")
        self.__make = new_value

    @property
    def model(self):
        return self.__model

    @model.setter
    def model(self, new_value):
        if not new_value:
            raise Exception("Model cannot be null or empty!")
        self.__model = new_value

    @property
    def fuel_consumption(self):
        return self.__fuel_consumption

    @fuel_consumption.setter
    def fuel_consumption(self, new_value):
        if new_value <= 0:
            raise Exception("Fuel consumption cannot be zero or negative!")
        self.__fuel_consumption = new_value

    @property
    def fuel_capacity(self):
        return self.__fuel_capacity

    @fuel_capacity.setter
    def fuel_capacity(self, new_value):
        if new_value <= 0:
            raise Exception("Fuel capacity cannot be zero or negative!")
        self.__fuel_capacity = new_value

    @property
    def fuel_amount(self):
        return self.__fuel_amount

    @fuel_amount.setter
    def fuel_amount(self, new_value):
        if new_value < 0:
            raise Exception("Fuel amount cannot be negative!")
        self.__fuel_amount = new_value

    def refuel(self, fuel):
        if fuel <= 0:
            raise Exception("Fuel amount cannot be zero or negative!")
        self.__fuel_amount += fuel
        if self.__fuel_amount > self.__fuel_capacity:
            self.__fuel_amount = self.__fuel_capacity

    def drive(self, distance):
        needed = (distance / 100) * self.__fuel_consumption

        if needed > self.__fuel_amount:
            raise Exception("You don't have enough fuel to drive!")

        self.__fuel_amount -= needed


from unittest import TestCase, main

class TestCar(TestCase):
    def setUp(self) -> None:
        self.c = Car("Mercedes", "C200", 10, 50)

    def test_init(self):
        self.assertEqual('Mercedes',self.c.make)
        self.assertEqual("C200", self.c.model)
        self.assertEqual(10, self.c.fuel_consumption)
        self.assertEqual(50, self.c.fuel_capacity)
        self.assertIsInstance(self.c.make, str)
        self.assertIsInstance(self.c.model, str)
        self.assertIsInstance(self.c.fuel_consumption, int)
        self.assertIsInstance(self.c.fuel_capacity, int)
        self.assertEqual(0, self.c.fuel_amount)

    def test_make_empty(self):
        with self.assertRaises(Exception) as ex:
            self.c.make = ""
        self.assertEqual("Make cannot be null or empty!", str(ex.exception))

    def test_make_null(self):
        with self.assertRaises(Exception) as ex:
            self.c.make = None
        self.assertEqual("Make cannot be null or empty!", str(ex.exception))

    def test_model_empty(self):
        with self.assertRaises(Exception) as ex:
            self.c.model = ""
        self.assertEqual("Model cannot be null or empty!", str(ex.exception))

    def test_model_null(self):
        with self.assertRaises(Exception) as ex:
            self.c.model = None
        self.assertEqual("Model cannot be null or empty!", str(ex.exception))

    def test_fuel_consumption_equal_to_zero(self):
        with self.assertRaises(Exception) as ex:
            self.c.fuel_consumption = 0
        self.assertEqual("Fuel consumption cannot be zero or negative!", str(ex.exception))

    def test_fuel_consumption_negative(self):
        with self.assertRaises(Exception) as ex:
            self.c.fuel_consumption = -5
        self.assertEqual("Fuel consumption cannot be zero or negative!", str(ex.exception))

    def test_fuel_capacity_equal_to_zero(self):
        with self.assertRaises(Exception) as ex:
            self.c.fuel_capacity = 0
        self.assertEqual('Fuel capacity cannot be zero or negative!', str(ex.exception))

    def test_fuel_capacity_negative(self):
        with self.assertRaises(Exception) as ex:
            self.c.fuel_capacity = -5
        self.assertEqual('Fuel capacity cannot be zero or negative!', str(ex.exception))

    def test_fuel_amount_negative(self):
        with self.assertRaises(Exception) as ex:
            self.c.fuel_amount = -5
        self.assertEqual("Fuel amount cannot be negative!", str(ex.exception))

    def test_refuel_to_zero(self):
        with self.assertRaises(Exception) as ex:
            self.c.refuel(0)
        self.assertEqual("Fuel amount cannot be zero or negative!", str(ex.exception))

    def test_refuel_negative(self):
        with self.assertRaises(Exception) as ex:
            self.c.refuel(-5)
        self.assertEqual("Fuel amount cannot be zero or negative!", str(ex.exception))

    def test_refuel_positive(self):
        self.c.refuel(5)
        self.assertEqual(5, self.c.fuel_amount)

    def test_fuel_amount_capacity(self):
        self.c.refuel(100)
        self.assertEqual(50, self.c.fuel_amount)

    def test_drive_raises(self):
        with self.assertRaises(Exception) as ex:
            self.c.drive(500)
        self.assertEqual("You don't have enough fuel to drive!", str(ex.exception))

    def test_drive_success(self):
        self.c.fuel_amount = 20
        self.c.drive(100)
        self.assertEqual(10, self.c.fuel_amount)





if __name__ == '__main__':
    main()