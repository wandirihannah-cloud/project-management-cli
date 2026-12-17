
import json
import os

from utils.storage import load_data, save_data


def test_save_and_load_data():
    test_data = {
        "users": [{"user_id": 1, "name": "Alex"}],
        "projects": [],
        "tasks": []
    }

    original_data = load_data()

    assert save_data(test_data) is True
    assert load_data() == test_data

    save_data(original_data)


def test_save_data_creates_valid_json():
    data = {
        "users": [],
        "projects": [],
        "tasks": []
    }

    assert save_data(data) is True

    with open("data/data.json", "r") as file:
        loaded_data = json.load(file)

    assert loaded_data == data
