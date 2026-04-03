# bussines logic

from gradebook.storage import load_data, save_data

def add_student(name):
    data = load_data()

    student_id = len(data["students"]) + 1
    student = {
        "id": student_id,
        "name": name
    }

    data["students"].append(student)
    save_data

    return student_id

def add_course(code, title):
    data = load_data()

    course = {
        "code": code,
        "title": title
    }

    data["courses"].append(course)
    save_data(data)

def enroll(student_id, course_code):
    data = load_data()

    enrollment = {
        "student_id": student_id,
        "course_code": course_code,
        "grades": []
    }
    
    data["enrollments"].append(enrollment)
    save_data(data)

def add_grade(student_id, course_code, grade):
    data = load_data()

    for e in data["enrollments"]:
        if e["student_id"] == student_id and e["course_code"] == course_code:
            e["grades"].append(grade)
            save_data(data)
            return
    print("Enrollment not found")

def list_students():
    data = load_data()
    return sorted(data["students"], key = lambda s: s["name"])

def list_courses():
    data = load_data()
    return sorted(data["courses"], key = lambda c: c["code"])

def list_enrollments():
    data = load_data()
    return data["enrollments"]

def compute_average(student_id, course_code):
    data = load_data()

    for e in data["enrollments"]:
        if e["student_id"] == student_id and e["course_code"] == course_code:
            if not e["grades"]:
                return 0
            return sum(e["grades"]) / len(e["grades"])

    print("enrollment not found.")
    return 0

def compute_gpa(student_id):
    data = load_data()

    averages = []

    for e in data["enrollments"]:
        if e["student_id"] == student_id:
            if e["grades"]:
                avg = sum(e["grades"]) / len(e["grades"])
                averages.append(avg)

    if not averages:
        return 0

    return sum(averages) / len(averages)