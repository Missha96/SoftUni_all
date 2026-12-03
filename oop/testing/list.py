class IntegerList:
    def __init__(self, *args):
        self.__data = []
        for x in args:
            if type(x) == int:
                self.__data.append(x)

    def get_data(self):
        return self.__data

    def add(self, element):
        if not type(element) == int:
            raise ValueError("Element is not Integer")
        self.get_data().append(element)
        return self.get_data()

    def remove_index(self, index):
        if index >= len(self.get_data()):
            raise IndexError("Index is out of range")
        a = self.get_data()[index]
        del self.get_data()[index]
        return a

    def get(self, index):
        if index >= len(self.get_data()):
            raise IndexError("Index is out of range")
        return self.get_data()[index]

    def insert(self, index, el):
        if index >= len(self.get_data()):
            raise IndexError("Index is out of range")
        elif not type(el) == int:
            raise ValueError("Element is not Integer")

        self.get_data().insert(index, el)

    def get_biggest(self):
        a = sorted(self.get_data(), reverse=True)
        return a[0]

    def get_index(self, el):
        return self.get_data().index(el)

from unittest import TestCase, main

class TestIntegerList(TestCase):
    def setUp(self) -> None:
        self.integer_list = IntegerList(1,2)

    def test_init(self):
        self.assertEqual([1, 2], self.integer_list.get_data())

    def test_get_data(self):
        self.assertEqual([1,2], self.integer_list.get_data())

    def test_add_not_int_raises(self):
        with self.assertRaises(ValueError) as ex:
            self.integer_list.add("aaa")
        self.assertEqual("Element is not Integer", str(ex.exception))

    def test_add_int(self):
        self.integer_list.add(5)
        self.assertEqual([1,2,5], self.integer_list.get_data())

    def test_remove_not_existing_index(self):
        with self.assertRaises(IndexError) as ex:
            self.integer_list.remove_index(5)
        self.assertEqual("Index is out of range", str(ex.exception))

    def test_remove_equal_index_to_len(self):
        with self.assertRaises(IndexError) as ex:
            self.integer_list.remove_index(2)
        self.assertEqual("Index is out of range", str(ex.exception))

    def test_remove_index_success(self):
        result = self.integer_list.remove_index(0)
        self.assertEqual(1, result)
        self.assertEqual([2], self.integer_list.get_data())

    def test_get_index_valid(self):
        result = self.integer_list.get(0)
        self.assertEqual(1, result)
        self.assertEqual([1,2], self.integer_list.get_data())

    def test_get_bigger_index_raises(self):
        with self.assertRaises(IndexError) as ex:
            self.integer_list.get(30)
        self.assertEqual("Index is out of range", str(ex.exception))


    def test_get_index_equal_raises(self):
        with self.assertRaises(IndexError) as ex:
            self.integer_list.get(2)
        self.assertEqual("Index is out of range", str(ex.exception))



    def test_insert_index_success(self):
        self.integer_list.insert(1, 10)
        self.assertEqual([1,10,2], self.integer_list.get_data())

    def test_insert_equal_index(self):
        with self.assertRaises(IndexError) as ex:
            self.integer_list.insert(2, 5)
        self.assertEqual("Index is out of range", str(ex.exception))

    def test_insert_bigger_index(self):
        with self.assertRaises(IndexError) as ex:
            self.integer_list.insert(5, 5)
        self.assertEqual("Index is out of range", str(ex.exception))

    def test_type(self):
        with self.assertRaises(ValueError) as ex:
            self.integer_list.insert(1, "a")
        self.assertEqual("Element is not Integer", str(ex.exception))

    def test_get_biggest(self):
        result = self.integer_list.get_biggest()
        self.assertEqual(2, result)

    def test_get_index(self):
        result = self.integer_list.get_index(2)

        self.assertEqual(1, result)



if __name__ == "__main__":
    main()