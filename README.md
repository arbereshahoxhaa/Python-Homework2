# Python-Homework2

# Python Gradebook CLI

A simple command-line application built with Python for managing students, courses, enrollments, and grades.  
The project uses JSON for storing data and includes basic unit testing.

---

## Project Structure

- main.py – entry point for CLI  
- gradebook/ – main logic (helpers, data, CLI)  
- scripts/seed.py – creates sample data  
- tests/test_service.py – unit tests  
- data/gradebook.json – stores data  
- logs/app.log – logs actions and errors  

---

## Getting Started

### 1. Prerequisites  
Python 3.10 or higher  

### 2. Setup  

Create a virtual environment:

python -m venv venv

Activate it:

Windows:
venv\Scripts\activate

Mac/Linux:
source venv/bin/activate

---

### 3. Initialize Data  

Run the seed script:

python scripts/seed.py

This will create sample students, courses, enrollments, and grades.

---

## Usage & Commands  

### Manage Students & Courses  

Add Student:
python main.py add-student --name "Alice"

Add Course:
python main.py add-course --code CS101 --title "Intro to CS"

List Data:
python main.py list students
python main.py list courses
python main.py list enrollments

---

### Enrollment & Grading  

Enroll Student:
python main.py enroll --student-id 1 --course CS101

Add Grade:
python main.py add-grade --student-id 1 --course CS101 --grade 95

Note: If the student is not enrolled, the program will auto-enroll them.

---

### Analytics  

Course Average:
python main.py avg --student-id 1 --course CS101

Student GPA:
python main.py gpa --student-id 1

---

## Testing  

Run tests using:

python -m unittest tests/test_service.py

Tests include:
- Adding a student (happy path)  
- Adding a grade (happy path and edge case)  
- Computing average  
- Extra validation test  

---

## Design Decisions  

- Uses JSON (data/gradebook.json) for simple data storage  
- Keeps code modular using separate files (CLI, helpers, data)  
- Uses logging (logs/app.log) to track actions and errors  
- Input validation added (e.g. grades must be between 0 and 100)  
- Designed to be simple and beginner-friendly  