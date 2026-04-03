import json
import os
import logging

os.makedirs("data", exist_ok=True)

def load_data():
    try:
        with open("data/gradebook.json", "r") as f:
            data = json.load(f)
        logging.info("Data loaded successfully")
        return data
    except (FileNotFoundError, json.JSONDecodeError):
        # empty structure if file missing or invalid
        data = {"students": [], "courses": [], "enrollments": [], "grades": []}
        logging.warning("Data file missing or invalid")
        return data

def save_data(data):
    with open("data/gradebook.json", "w") as f:
        json.dump(data, f, indent=4)
    logging.info("Data saved successfully")