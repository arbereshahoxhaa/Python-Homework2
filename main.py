import argparse
import json
import os
import sys

# make sure the data folder exists
os.makedirs("data", exist_ok=True)

# load data
if os.path.exists("data/gradebook.json"):
    try:
        with open("data/gradebook.json", "r") as f:
            data = json.load(f)
    except json.JSONDecodeError:
        data = {"students": [], "courses": [], "enrollments": [], "grades": []}
else:
    data = {"students": [], "courses": [], "enrollments": [], "grades": []}

def save_data():
    with open("data/gradebook.json", "w") as f:
        json.dump(data, f, indent=2)

def find_student(student_id):
    for s in data["students"]:
        if s["id"] == student_id:
            return s
    return None

def find_course(course_code):
    for c in data["courses"]:
        if c["code"] == course_code:
            return c
    return None

def is_enrolled(student_id, course_code):
    for e in data["enrollments"]:
        if e["student_id"] == student_id and e["course_code"] == course_code:
            return True
    return False

# CLI setup
parser = argparse.ArgumentParser(description="Gradebook CLI")
subparsers = parser.add_subparsers(dest="command")

# add student
parser_add_student = subparsers.add_parser("add-student")
parser_add_student.add_argument("--name", required=True)

# add course
parser_add_course = subparsers.add_parser("add-course")
parser_add_course.add_argument("--code", required=True)
parser_add_course.add_argument("--title", required=True)

# enroll
parser_enroll = subparsers.add_parser("enroll")
parser_enroll.add_argument("--student-id", type=int, required=True)
parser_enroll.add_argument("--course", required=True)

# add grade
parser_add_grade = subparsers.add_parser("add-grade")
parser_add_grade.add_argument("--student-id", type=int, required=True)
parser_add_grade.add_argument("--course", required=True)
parser_add_grade.add_argument("--grade", type=float, required=True)

# list
parser_list = subparsers.add_parser("list")
parser_list.add_argument("what", choices=["students", "courses", "enrollments"])
parser_list.add_argument("-sort", choices=["name", "code"], default=None)

# avg
parser_avg = subparsers.add_parser("avg")
parser_avg.add_argument("--student-id", type=int, required=True)
parser_avg.add_argument("--course", required=True)

# GPA
parser_gpa = subparsers.add_parser("gpa")
parser_gpa.add_argument("--student-id", type=int, required=True)

# parse args
args = parser.parse_args()

try:
    if args.command == "add-student":
        student_id = len(data["students"]) + 1
        data["students"].append({"id": student_id, "name": args.name})
        save_data()
        print(f"Added student {args.name} with ID {student_id}")

    elif args.command == "add-course":
        if find_course(args.code):
            print(f"Course {args.code} already exists")
        else:
            data["courses"].append({"code": args.code, "title": args.title})
            save_data()
            print(f"Added course {args.title} ({args.code})")

    elif args.command == "enroll":
        student = find_student(args.student_id)
        course = find_course(args.course)
        if not student:
            print("Student id not found")
        elif not course:
            print("Course not found")
        elif is_enrolled(args.student_id, args.course):
            print(f"{student['name']} is already enrolled in {course['code']}")
        else:
            data["enrollments"].append({"student_id": args.student_id, "course_code": args.course})
            save_data()
            print(f"{student['name']} enrolled in {course['code']}")

    elif args.command == "add-grade":
        student = find_student(args.student_id)
        course = find_course(args.course)
        if not student:
            print("Student id not found")
        elif not course:
            print("Course not found")
        elif not is_enrolled(args.student_id, args.course):
            print(f"{student['name']} is not enrolled in {course['code']}")
        else:
            data["grades"].append({"student_id": args.student_id, "course_code": args.course, "grade": args.grade})
            save_data()
            print(f"Added grade {args.grade} for {student['name']} in {course['code']}")

    elif args.command == "list":
        if args.what == "students":
            students = sorted(data["students"], key=lambda x: x["name"]) if args.sort == "name" else data["students"]
            for s in students:
                print(f"{s['id']}: {s['name']}")
        elif args.what == "courses":
            courses = sorted(data["courses"], key=lambda x: x["code"]) if args.sort == "code" else data["courses"]
            for c in courses:
                print(f"{c['code']}: {c['title']}")
        elif args.what == "enrollments":
            for e in data["enrollments"]:
                student = find_student(e["student_id"])
                print(f"{student['name']} -> {e['course_code']}")

    elif args.command == "avg":
        student = find_student(args.student_id)
        if not student:
            print("Student ID not found")
        else:
            grades = [g["grade"] for g in data["grades"] if g["student_id"] == args.student_id and g["course_code"] == args.course]
            if grades:
                print(f"Average for {student['name']} in {args.course}: {sum(grades)/len(grades):.2f}")
            else:
                print("No grades found for this student/course")

    elif args.command == "gpa":
        student = find_student(args.student_id)
        if not student:
            print("Student id not found")
        else:
            grades = [g["grade"] for g in data["grades"] if g["student_id"] == args.student_id]
            if grades:
                print(f"GPA for {student['name']}: {sum(grades)/len(grades):.2f}")
            else:
                print("No grades found for this student")

    else:
        parser.print_help()

except Exception as e:
    print("Error:", e)
    sys.exit(1)