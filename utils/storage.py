
import json
import os

DATA_FILE = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "data",
    "data.json"
)


def load_data():
    if not os.path.exists(DATA_FILE):
        return {
            "users": [],
            "projects": [],
            "tasks": []
        }

    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return {
            "users": [],
            "projects": [],
            "tasks": []
        }


def save_data(data):
    try:
        with open(DATA_FILE, "w") as file:
            json.dump(data, file, indent=4)
        return True

    except OSError as error:
        print("Error saving data:", error)
        return False
