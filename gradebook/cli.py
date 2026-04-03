import argparse
import logging
import sys
from .data import load_data, save_data
from .helpers import parse_grade, parse_student_id, find_student, find_course, is_enrolled

# setup logging
logging.basicConfig(filename="logs/app.log", level=logging.INFO, format="%(levelname)s:%(message)s")

def run_cli():
    data = load_data()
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
    parser_enroll.add_argument("--student-id", required=True)
    parser_enroll.add_argument("--course", required=True)

    # add grade
    parser_add_grade = subparsers.add_parser("add-grade")
    parser_add_grade.add_argument("--student-id", required=True)
    parser_add_grade.add_argument("--course", required=True)
    parser_add_grade.add_argument("--grade", required=True)

    # list
    parser_list = subparsers.add_parser("list")
    parser_list.add_argument("what", choices=["students", "courses", "enrollments"])
    
    # avg
    parser_avg = subparsers.add_parser("avg")
    parser_avg.add_argument("--student-id", required=True)
    parser_avg.add_argument("--course", required=True)

    # gpa
    parser_gpa = subparsers.add_parser("gpa")
    parser_gpa.add_argument("--student-id", required=True)

    args = parser.parse_args()

    try:
        if args.command == "add-student":
            student_id = len(data["students"]) + 1
            data["students"].append({"id": student_id, "name": args.name})
            save_data(data)
            print(f"Added student {args.name} with ID {student_id}")
            logging.info(f"Added student {args.name}")

        elif args.command == "add-course":
            data["courses"].append({"code": args.code, "title": args.title})
            save_data(data)
            print(f"Added course {args.code} - {args.title}")
            logging.info(f"Added course {args.code}")

        elif args.command == "enroll":
            student_id = parse_student_id(args.student_id)
            if not find_student(data, student_id):
                raise ValueError("Student not found")
            if not find_course(data, args.course):
                raise ValueError("Course not found")
            if not is_enrolled(data, student_id, args.course):
                data["enrollments"].append({"student_id": student_id, "course_code": args.course})
                save_data(data)
                print(f"Student {student_id} enrolled in {args.course}")
                logging.info(f"Enrollment: {student_id} -> {args.course}")
            else:
                print("Student already enrolled")

        elif args.command == "add-grade":
            student_id = parse_student_id(args.student_id)
            grade_value = parse_grade(args.grade)
            if not find_student(data, student_id):
                raise ValueError("Student not found")
            if not find_course(data, args.course):
                raise ValueError("Course not found")
            if not is_enrolled(data, student_id, args.course):
                raise ValueError("Student not enrolled in course")
            data["grades"].append({"student_id": student_id, "course_code": args.course, "grade": grade_value})
            save_data(data)
            print(f"Added grade {grade_value} for student {student_id} in {args.course}")
            logging.info(f"Grade added: {student_id} -> {args.course} = {grade_value}")

        elif args.command == "list":
            for item in data[args.what]:
                print(item)

        elif args.command == "avg":
            student_id = parse_student_id(args.student_id)
            student_grades = [g["grade"] for g in data["grades"]
                              if g["student_id"] == student_id and g["course_code"] == args.course]
            if student_grades:
                avg = sum(student_grades) / len(student_grades)
                print(f"Average for student {student_id} in {args.course}: {avg}")
            else:
                print("No grades found")

        elif args.command == "gpa":
            student_id = parse_student_id(args.student_id)
            student_grades = [g["grade"] for g in data["grades"] if g["student_id"] == student_id]
            if student_grades:
                gpa = sum(student_grades) / len(student_grades)
                print(f"GPA for student {student_id}: {gpa}")
            else:
                print("No grades found")

        else:
            parser.print_help()

    except ValueError as e:
        print("Error:", e)
        logging.error(e)