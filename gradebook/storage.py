import json
import os

def load_data():
    try:
        with open("data/gradebook.json", "r") as file:
            data = json.load(file)
            return data
    except FileNotFoundError:
        print("Data not found")
        return{"students": [], "courses": [], "enrollments": []}
    except json.JSONDecodeError:
        print("Error reading file")
        return {"students": [], "courses": [], "enrollments": []}
    
def save_data(data):
    try:
        os.makedirs("data", exist_ok=True)

        with open("data/gradebook.json", "w") as file:
            json.dump(data, file)
    except Exception as e:
        print("Error saving data: ", e)