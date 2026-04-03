# Check grade is 0-100
def parse_grade(grade):
    grade = float(grade)
    if grade < 0 or grade > 100:
        raise ValueError("Grade must be between 0 and 100")
    return grade

# check student ID is positive integer
def parse_student_id(student_id):
    student_id = int(student_id)
    if student_id <= 0:
        raise ValueError("Student ID must be positive")
    return student_id

# return student dict or None
def find_student(data, student_id):
    return next((s for s in data["students"] if s["id"] == student_id), None)

# return course dict or None
def find_course(data, course_code):
    return next((c for c in data["courses"] if c["code"] == course_code), None)

# check if student is enrolled in course
def is_enrolled(data, student_id, course_code):
    return any(e for e in data["enrollments"]
               if e["student_id"] == student_id and e["course_code"] == course_code)