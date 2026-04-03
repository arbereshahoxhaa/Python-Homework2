import unittest
from gradebook.helpers import parse_grade
from gradebook.data import load_data, save_data

class TestGradebook(unittest.TestCase):

    def setUp(self):
        self.data = {
            "students": [],
            "courses": [{"code": "CS101", "title": "Intro to CS"}],
            "enrollments": [],
            "grades": []
        }

    # Test 1: add student
    def test_add_student(self):
        self.data["students"].append({"id": 1, "name": "TestUser"})
        self.assertEqual(self.data["students"][0]["name"], "TestUser")
        self.assertEqual(self.data["students"][0]["id"], 1)

    # Test 2: add grade
    def test_add_grade(self):
        # setup student and enrollment
        self.data["students"].append({"id": 1, "name": "TestUser"})
        self.data["enrollments"].append({"student_id": 1, "course_code": "CS101"})

        # happy path
        grade_value = parse_grade(90)
        self.data["grades"].append({"student_id": 1, "course_code": "CS101", "grade": grade_value})
        self.assertEqual(self.data["grades"][0]["grade"], 90.0)

        # edge case: invalid grade
        with self.assertRaises(ValueError):
            parse_grade(200)  # bigger than 100

    # Test 3: compute average
    def test_compute_average(self):
        self.data["students"].append({"id": 1, "name": "TestUser"})
        self.data["grades"].append({"student_id": 1, "course_code": "CS101", "grade": 80})
        self.data["grades"].append({"student_id": 1, "course_code": "CS101", "grade": 100})

        student_grades = [g["grade"] for g in self.data["grades"]
                          if g["student_id"] == 1 and g["course_code"] == "CS101"]
        avg = sum(student_grades) / len(student_grades)
        self.assertEqual(avg, 90.0)

        # edge case: no grades
        student_grades_empty = [g["grade"] for g in self.data["grades"]
                                if g["student_id"] == 2 and g["course_code"] == "CS101"]
        self.assertEqual(len(student_grades_empty), 0)

    # Test 4: check enrollment  //extra test
    def test_enrollment(self):
        self.data["students"].append({"id": 1, "name": "TestUser"})
        self.data["enrollments"].append({"student_id": 1, "course_code": "CS101"})

        # check student is enrolled
        enrolled = any(e["student_id"] == 1 and e["course_code"] == "CS101"
                       for e in self.data["enrollments"])
        self.assertTrue(enrolled)

        # check student not enrolled
        not_enrolled = any(e["student_id"] == 2 and e["course_code"] == "CS101"
                           for e in self.data["enrollments"])
        self.assertFalse(not_enrolled)

if __name__ == "__main__":
    unittest.main()