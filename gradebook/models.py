# gradebook/models.py

class Student:
    def __init__(self, student_id, name):
        # Validate student_id
        if not isinstance(student_id, int):
            raise ValueError("Student ID must be an integer.")

        # Validate name
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Name must be a non-empty string.")

        self.student_id = student_id
        self.name = name

    def __str__(self):
        return "Student(ID: {}, Name: {})".format(self.student_id, self.name)


class Course:
    def __init__(self, code, title):
        # Validate course code
        if not isinstance(code, str) or not code.strip():
            raise ValueError("Course code cannot be empty.")

        # Validate course title
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Course title cannot be empty.")

        self.code = code
        self.title = title

    def __str__(self):
        return "Course(Code: {}, Title: {})".format(self.code, self.title)


class Enrollment:
    def __init__(self, student_id, course_code, grades=None):
        # Validate student_id
        if not isinstance(student_id, int):
            raise ValueError("Student ID must be an integer.")

        # Validate course_code
        if not isinstance(course_code, str) or not course_code.strip():
            raise ValueError("Course code cannot be empty.")

        self.student_id = student_id
        self.course_code = course_code
        self.grades = grades if grades is not None else []

        # Validate initial grades
        for grade in self.grades:
            self._validate_grade(grade)

    def _validate_grade(self, grade):
        if not isinstance(grade, (int, float)) or grade < 0 or grade > 100:
            raise ValueError("Grade must be a number between 0 and 100.")

    def add_grade(self, grade):
        self._validate_grade(grade)
        self.grades.append(grade)

    def __str__(self):
        if self.grades:
            avg = sum(self.grades) / len(self.grades)
        else:
            avg = 0
        return "Enrollment(Student: {}, Course: {}, Avg: {:.2f})".format(
            self.student_id, self.course_code, avg
        )
    



