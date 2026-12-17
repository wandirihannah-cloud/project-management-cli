
import json
import os

DATA_FILE = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "data",
    "data.json"
)


def load_data():
    default_data = {
        "users": [],
        "projects": [],
        "tasks": []
    }

    if not os.path.exists(DATA_FILE):
        return default_data

    try:
        with open(DATA_FILE, "r") as file:
            data = json.load(file)

        if not isinstance(data, dict):
            return default_data

        for key in default_data:
            if not isinstance(data.get(key), list):
                data[key] = []

        return data

    except (json.JSONDecodeError, OSError):
        print("Warning: Could not read saved data. Starting with empty data.")
        return default_data


def save_data(data):
    try:
        os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)

        with open(DATA_FILE, "w") as file:
            json.dump(data, file, indent=4)

        return True

    except (OSError, TypeError) as error:
        print("Error saving data:", error)
        return False
