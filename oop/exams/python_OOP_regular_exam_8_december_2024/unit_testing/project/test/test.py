from project.senior_student import SeniorStudent
from unittest import TestCase, main


class TestSeniorStudent(TestCase):
    def setUp(self) -> None:
        self.s = SeniorStudent("11111", "Alex", 5.5)

    def test_init(self):
        self.assertEqual("11111", self.s.student_id)
        self.assertEqual('Alex', self.s.name)
        self.assertEqual(5.5, self.s.student_gpa)
        self.assertEqual(set(), self.s.colleges)

    def test_student_id_len_raises(self):
        with self.assertRaises(ValueError) as ex:
            self.s.student_id = "11"
        self.assertEqual("Student ID must be at least 4 digits long!", str(ex.exception))

        with self.assertRaises(ValueError) as ex:
            SeniorStudent("  12  ", "Ivan", 5.5)
        self.assertEqual("Student ID must be at least 4 digits long!", str(ex.exception))

    def test_student_id_success(self):
        self.s.student_id = "55555"
        self.assertEqual("55555", self.s.student_id)
        self.s.student_id = "  55555  "
        self.assertEqual("55555", self.s.student_id)


    def test_name_raises(self):
        with self.assertRaises(ValueError) as ex:
            self.s.name = ""
        self.assertEqual("Student name cannot be null or empty!", str(ex.exception))

        with self.assertRaises(ValueError) as ex:
            self.s.name = "  "
        self.assertEqual("Student name cannot be null or empty!", str(ex.exception))

    def test_name_success(self):
        self.s.name = "Maria"
        self.assertEqual("Maria", self.s.name)

    def test_student_gpa_equal_raises(self):
        with self.assertRaises(ValueError) as ex:
            self.s.student_gpa = 1.0
        self.assertEqual("Student GPA must be more than 1.0!", str(ex.exception))

    def test_student_gpa_less_raises(self):
        with self.assertRaises(ValueError) as ex:
            self.s.student_gpa = 0.5
        self.assertEqual("Student GPA must be more than 1.0!", str(ex.exception))

    def test_student_gpa_success(self):
        self.s.student_gpa = 5.0
        self.assertEqual(5.0, self.s.student_gpa)

    def test_apply_to_college_fail(self):
        result = self.s.apply_to_college(10.0, "unss")
        self.assertEqual('Application failed!', result)

    def test_apply_to_college_success(self):
        result = self.s.apply_to_college(5, "unss")
        self.assertEqual('Alex successfully applied to unss.', result)
        self.assertEqual({"UNSS"}, self.s.colleges)

    def test_update_gpa_less(self):
        result = self.s.update_gpa(0.5)
        self.assertEqual('The GPA has not been changed!', result)
        self.assertEqual(5.5, self.s.student_gpa)

    def test_update_gpa_equal(self):
        result = self.s.update_gpa(1.0)
        self.assertEqual('The GPA has not been changed!', result)
        self.assertEqual(5.5, self.s.student_gpa)

    def test_update_gpa_success(self):
        result = self.s.update_gpa(10.0)
        self.assertEqual('Student GPA was successfully updated.', result)
        self.assertEqual(10.0, self.s.student_gpa)

    def test_eq(self):
        self.other = SeniorStudent("66666", "Maria", 5.5)
        self.assertTrue(self.s == self.other)

    def test_eq_returns_false_when_gpa_is_different(self):
        self.s.student_gpa = 10.0
        self.other = SeniorStudent(student_id="66666", name="Maria", student_gpa=7.0)
        self.assertFalse(self.s == self.other)