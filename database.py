import json
import os

DB_FILE = "expenses.json"

def load_data():
    if not os.path.exists(DB_FILE):
        return []
    with open(DB_FILE, "r") as f:
        return json.load(f)
    
"""def load_data():
    try:
        with open(DB_FILE, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []"""

    
def save_data(data):
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=4)