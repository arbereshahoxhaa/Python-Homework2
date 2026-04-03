# from gradebook.storage import load_data, save_data

# data = load_data()

# print("Before:", data)
# data["students"].append({"id": 1, "name": "Arberesha"})
# data["students"].append({"id": 2, "name": "Elsa"})

# save_data(data)

# print("After saving!")

from gradebook.service import *

id1 = add_student("Arberesha")
add_course("CS101", "Intro to CS")
enroll(id1, "CS101")
add_grade(id1, "CS101", 90)
add_grade(id1, "CS101", 80)

print(list_students())
print(compute_average(id1, "CS101"))
print(compute_gpa(id1))