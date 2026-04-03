import json
import os

os.makedirs("data", exist_ok=True)

# sample data
gradebook = {
    "students": [
        {"id": 1, "name": "Rona"},
        {"id": 2, "name": "Elsa"},
        {"id": 3, "name": "Vesa"}
    ],
    "courses": [
        {"code": "CS101", "title": "Intro to CS"},
        {"code": "MATH201", "title": "Calculus I"}
    ],
    "enrollments": [
        {"student_id": 1, "course_code": "CS101"},
        {"student_id": 2, "course_code": "CS101"},
        {"student_id": 3, "course_code": "MATH201"},
        {"student_id": 1, "course_code": "MATH201"}
    ],
    "grades": [
        {"student_id": 1, "course_code": "CS101", "grade": 95},
        {"student_id": 2, "course_code": "CS101", "grade": 88},
        {"student_id": 3, "course_code": "MATH201", "grade": 76},
        {"student_id": 1, "course_code": "MATH201", "grade": 84}
    ]
}

with open("data/gradebook.json", "w") as f:
    json.dump(gradebook, f, indent=4)

print("Sample data seeded successfully")