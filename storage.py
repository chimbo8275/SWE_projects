import json
from pathlib import Path

DATA_FILE = Path("data.json")

def get_items():
    if not DATA_FILE.exists():
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
        if isinstance(data, list):
            return data
        return []

    except json.JSONDecodeError:
        print("Error: Invalid JSON in data file.")
        return []

def save_items(items):
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(items, file, indent=4)
    except OSError:
        print("Error: Could not save data to   file.")

